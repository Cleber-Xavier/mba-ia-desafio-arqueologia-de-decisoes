# High-Level Design da Horalis

Este documento descreve o sistema como está no HEAD do repositório. O código é a fonte principal; o motivo das escolhas está nas [ADRs](adrs/README.md). O repositório não define a infraestrutura de produção: o que se sabe dela vem de registros do time e aparece aqui com fonte e data. O que nenhuma fonte responde está marcado como **Não documentado**.

## 1. Objetivo técnico

A Horalis é um sistema de agenda para clínicas. Uma única aplicação atende várias clínicas, chamadas de *tenants* no código, e entrega três coisas:

- **Painel web** para a equipe da clínica: agenda do dia, agendamentos, pacientes, anexos, profissionais e lista de espera.
- **API REST** para o app do paciente: login, horários livres, marcação, reagendamento, consulta e cancelamento.
- **Lembretes automáticos** de consulta, por WhatsApp e, em segundo lugar, por SMS.

O código do app do paciente não está neste repositório. Três restrições orientam quase toda mudança: uma clínica não pode ver dados de outra; CPF e notas clínicas não ficam legíveis no banco; e os horários são gravados e comparados no fuso da clínica.

## 2. Arquitetura geral

O sistema é um monólito Laravel com telas renderizadas no servidor em Blade ([ADR-002](adrs/ADR-002-monolito-laravel-com-blade.md)). O mesmo código roda em três processos: a aplicação web, o worker da fila e o agendador. O painel não tem build de JavaScript.

```mermaid
flowchart LR
    equipe["Equipe da clínica (navegador)"] --> nginx
    app_pac["App do paciente"] -->|"/api/v1"| nginx
    nginx --> app["app: Laravel em PHP-FPM"]
    app --> pg[("PostgreSQL")]
    app --> redis[("Redis: sessão, cache e fila")]
    app -->|"grava anexo e assina URL"| s3[("S3: anexos")]
    equipe -.->|"baixa por URL temporária"| s3
    sched["scheduler"] -->|"busca agendamentos"| pg
    sched -->|"enfileira lembretes"| redis
    redis --> worker["worker"] --> pg
    worker -->|"1º canal"| wa["WhatsApp Cloud API"]
    worker -->|"2º canal"| sms["Twilio (SMS)"]
    app & worker & sched -->|"erros não tratados"| sentry["Sentry"]
```

O desenho mostra a ligação lógica. No compose, `s3` é um simulador, e os canais de envio vêm configurados para gravar no log.

### Tecnologias e versões
| Tecnologia | Versão | Onde está definida |
|---|---|---|
| PHP | `^8.2`; imagem `php:8.2.34-fpm-bookworm` | `composer.json`, `docker/Dockerfile` |
| Laravel | `^10.10`; travada em 10.50.3 | `composer.json`, `composer.lock` |
| Sanctum (tokens da API) | `^3.3`; travada em 3.3.3 | `composer.json`, `composer.lock` |
| Predis (cliente Redis) | `^2.2`; travada em 2.4.1 | `composer.json`, `composer.lock` |
| Flysystem S3 | `^3.0`; travada em 3.35.3 | `composer.json`, `composer.lock` |
| Sentry para Laravel | `^4.1`; travada em 4.29.0 | `composer.json`, `composer.lock` |

### Desenvolvimento: o que o `docker-compose.yml` mostra
| Container | Tecnologia | Papel |
|---|---|---|
| `nginx` | `nginx:1.27.5-alpine` | Recebe o HTTP na porta 8080, serve `public/` e repassa o PHP para `app:9000`. |
| `app` | `horalis-app:dev`, construída por `docker/Dockerfile` | Painel e API em PHP-FPM. Ao subir, espera o banco e roda migrations e seed (`docker/entrypoint.sh`). |
| `worker` | mesma imagem | Consome as filas `notificacoes` e `default`, com 3 tentativas e limite de 60 s. |
| `scheduler` | mesma imagem | Mantém o agendador do Laravel em execução (`schedule:work`). |
| `postgres` | `postgres:16.15-alpine` | Banco da aplicação ([ADR-001](adrs/ADR-001-postgresql-como-banco-de-dados.md)): `horalis` e banco de testes `horalis_test`, com volume persistente. |
| `redis` | `redis:7.2.16-alpine` | Fila, cache e sessão, sem volume. |
| `s3` | `adobe/s3mock:4.7.0` | Simula o S3 na porta 9090, com o bucket `horalis-anexos`. |

### Produção: o que as fontes contam
A produção fica na AWS ([ADR-009](adrs/ADR-009-producao-na-aws.md)). Cada linha vale para a data indicada; nenhuma fonte confirma o estado de hoje.

| Fato | Fonte e data |
|---|---|
| PostgreSQL gerenciado (RDS), uma instância, com criptografia de disco | `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14; a criptografia, em `contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03; o RDS volta a ser citado em `contexto/slack/arquitetura.md`, 2024-02-07 |
| Redis gerenciado (ElastiCache) para fila e sessões | `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14 |
| Duas instâncias da aplicação atrás de um balanceador e um contêiner de worker | mesmo postmortem, 2022-04-14 |
| Bucket S3 com bloqueio de acesso público e criptografia; role da aplicação só com put e get | `contexto/slack/arquitetura.md`, combinado em 2021-08-10 e dado como pronto em 2021-08-12 |
| Pipeline de deploy: troca o código nas instâncias, roda as migrations e reinicia o worker | `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14 |
| Worker configurado com 3 tentativas e limite de 60 s | `contexto/slack/arquitetura.md`, 2024-03-12 e 2024-03-13 |
| Existe um ambiente de staging | `contexto/slack/arquitetura.md`, 2023-07-05 |

**Não documentado:** em quais serviços da AWS a aplicação e o worker rodam; onde e como o agendador roda; se a imagem do `docker/Dockerfile` é a de produção; as versões de PostgreSQL e Redis; a definição da pipeline; backup e restauração; persistência do Redis; valores das variáveis de ambiente.

## 3. Componentes

| Parte | Responsabilidade | Caminho |
|---|---|---|
| Painel | Autentica a equipe, valida formulários e monta as telas. | `app/Http/Controllers/`, `resources/views/` |
| API v1 | Atende o app do paciente e devolve JSON. | `app/Http/Controllers/Api/V1/`, `app/Http/Resources/AgendamentoResource.php` |
| Isolamento por clínica | Descobre a clínica do usuário, guarda-a na requisição e filtra os models. | `app/Tenancy/`, `app/Http/Middleware/IdentificarTenant.php` |
| Regras da agenda | Calcula horários livres, conflitos e dias bloqueados. É usada pelo painel e pela API. | `app/Agenda/Disponibilidade.php`, `config/feriados.php` |
| Lembretes | Define o contrato dos canais, monta a cadeia e chama os fornecedores. | `app/Lembretes/`, `config/lembretes.php` |
| Mudança de status | `alterarStatus`, no model, grava o status e dispara um evento ([ADR-014](adrs/ADR-014-evento-de-mudanca-de-status.md)). | `app/Models/Agendamento.php`, `app/Events/AgendamentoStatusAlterado.php`, `app/Listeners/` |
| Anexos | Grava no S3 e gera a URL temporária. | `app/Anexos/ArmazenamentoAnexos.php` |
| Criptografia | Gera o hash do CPF; a cifra dos campos é feita pelos casts dos models. | `app/Criptografia/HashCpf.php`, `app/Models/` |
| Tratamento de erros | Envia exceções não tratadas ao Sentry. | `app/Exceptions/Handler.php` |

**Fora da requisição** rodam dois processos:

- **Agendador:** executa só `lembretes:enfileirar`, a cada 10 minutos, sem sobrepor execuções (`app/Console/Kernel.php`, `app/Console/Commands/EnfileirarLembretes.php`).
- **Worker:** executa só o job `EnviarLembreteAgendamento`, da fila `notificacoes` (`app/Jobs/EnviarLembreteAgendamento.php`). Nada no código usa a fila `default`.

### Comportamentos que o nome não revela
- **`AvisarListaEspera` não avisa o paciente.** Quando um agendamento é cancelado, o listener preenche `avisado_em` em todas as entradas compatíveis e escreve no log. Nenhuma mensagem sai.
- **O painel aceita horário fora da disponibilidade do profissional, até no passado.** Ele só recusa dia bloqueado e conflito. A API exige um dos horários livres calculados.
- **Vários cadastros são só leitura.** Não há rota nem comando para criar clínicas, usuários, profissionais, serviços, disponibilidades, bloqueios ou entradas da lista de espera, nem para editar um paciente. Como isso é feito em produção: **Não documentado**.

## 4. Fluxo de requisição

### (a) Uma tela do painel: `GET /agenda`
1. O Nginx repassa a requisição ao PHP-FPM, que entra por `public/index.php`.
2. O grupo `web` decifra os cookies, abre a sessão no Redis ([ADR-011](adrs/ADR-011-sessoes-no-redis.md)) e confere o token CSRF nos métodos de escrita.
3. O middleware `auth` exige um usuário logado; sem ele, redireciona para `/login`. Em seguida, o middleware `tenant` busca a clínica pelo `tenant_id` do usuário e a guarda no `TenantContext`. Clínica inexistente gera 403.
4. `AgendaController` valida os filtros. Sem data informada, usa o dia de hoje no fuso da clínica.
5. A consulta traz os agendamentos do dia com paciente, profissional, serviço e anexos. O escopo global acrescenta o filtro por `tenant_id`.
6. A view `resources/views/agenda/index.blade.php` monta o HTML.

Ao trocar o status nessa tela, `PATCH /agendamentos/{id}/status` chama `alterarStatus`. O evento aciona dois listeners, que rodam na própria requisição e não no worker: um registra a mudança no log; o outro trata a lista de espera se houve cancelamento.

### (b) Uma chamada da API: `POST /api/v1/agendamentos`
1. Antes, o app obtém um token em `POST /api/v1/auth/token`, com e-mail, senha e slug da clínica.
2. O app envia o token no cabeçalho `Authorization`. `auth:sanctum` localiza o paciente dono dele, e o middleware `tenant` define a clínica pelo `tenant_id` desse paciente. O limite de 60 requisições por minuto também se aplica.
3. O controller valida os dados. Em um reagendamento, `reagendar_de` precisa ser um agendamento ativo do próprio paciente.
4. Uma transação trava a linha do profissional, para que duas marcações pela API não disputem o mesmo horário.
5. Se houver conflito, a resposta é 409. Se o horário não estiver entre os livres, é 422. Os livres seguem a disponibilidade, os bloqueios, os feriados, a duração do serviço e o "agora" da clínica.
6. O agendamento é criado. Em um reagendamento, o anterior é cancelado na mesma transação. A resposta é 201, com o agendamento em JSON. As notas clínicas não fazem parte dela.

### (c) Um lembrete, do agendador ao envio
1. A cada 10 minutos, o agendador executa `lembretes:enfileirar`.
2. O comando percorre as clínicas. Para cada uma, calcula o "agora" no fuso dela e busca agendamentos com status `agendado` ou `confirmado`, sem lembrete enviado, que começam nas próximas 24 horas.
3. Para cada agendamento, tenta criar uma trava de 1 hora no cache. Só despacha o job se a trava ainda não existia.
4. O worker dedicado tira o job da fila no Redis ([ADR-004](adrs/ADR-004-fila-de-lembretes-no-redis.md)) e o executa. O job recebe apenas o id do agendamento. Ele termina sem enviar se o agendamento não existe, não está ativo ou já teve lembrete.
5. O job monta a mensagem com o primeiro nome do paciente, a clínica, a data, a hora, o profissional e, se houver, o link da teleconsulta.
6. A cadeia de canais tenta o WhatsApp e depois o SMS ([ADR-015](adrs/ADR-015-whatsapp-com-fallback-para-sms.md)). O WhatsApp é pulado se o paciente não o aceitou ou não tem telefone. Se a chamada ao WhatsApp falhar, a falha vai para o log e o SMS é tentado na mesma execução.
7. No primeiro envio sem erro, o job grava `lembrete_enviado_em`.
8. Se nenhum canal funcionar, o job falha. São 3 tentativas, com esperas de 30 e 120 segundos; o terceiro valor configurado, 300, não chega a ser usado. Depois, o job vai para `failed_jobs`.
9. Passada a trava de 1 hora, o comando enfileira de novo o que continuar sem lembrete e dentro da janela.

O fallback reage a **erro na chamada**. Uma mensagem aceita pela Meta e não entregue ao paciente não aciona o SMS, porque o sistema não recebe retorno de entrega.

## 5. Modelo de dados

Todas as clínicas usam as mesmas tabelas, separadas pela coluna `tenant_id` ([ADR-013](adrs/ADR-013-schema-unico-com-tenant-id.md)). As definições estão em `database/migrations/`.

| Tabela | Conteúdo | Relações e regras |
|---|---|---|
| `tenants` | Clínica: nome, slug e fuso | `slug` único; fuso padrão `America/Sao_Paulo` |
| `users` | Equipe da clínica, com login do painel | `tenant_id` obrigatório, sem chave estrangeira; e-mail único em todo o sistema |
| `pacientes` | Cadastro, senha do app e aceite de WhatsApp | e-mail único por clínica; `cpf_hash` com índice, sem unicidade |
| `profissionais` | Nome, especialidade, registro e situação | tem disponibilidades, bloqueios e agendamentos |
| `servicos` | Nome e duração em minutos | usado para calcular o fim do agendamento |
| `disponibilidades` | Dia da semana e faixa de horas | pertence a um profissional |
| `bloqueios` | Período sem atendimento | de um profissional ou, sem profissional, da clínica inteira |
| `agendamentos` | Início, fim, status, convênio, link, notas e envio do lembrete | pertence a paciente, profissional e serviço; índice por profissional e início |
| `anexos` | Caminho no S3, nome, tipo e tamanho | pertence a um agendamento |
| `lista_espera` | Data desejada, observação e `avisado_em` | pertence a um paciente; profissional e serviço são opcionais |
| `personal_access_tokens` | Hash do token e nome do dispositivo | aponta para o paciente; não tem `tenant_id` |
| `failed_jobs` | Jobs que esgotaram as tentativas | não tem `tenant_id` |
| `password_resets` | Tabela do esqueleto do Laravel | não é usada pela aplicação |

Status possíveis do agendamento: `agendado`, `confirmado`, `cancelado`, `faltou` e `realizado`. O código não define uma ordem entre eles.

### O papel do `tenant_id`
- Nove models usam a trait `BelongsToTenant`: os de `users`, `pacientes`, `profissionais`, `servicos`, `disponibilidades`, `bloqueios`, `agendamentos`, `anexos` e `lista_espera`.
- A trait filtra toda consulta feita pelo model e preenche o `tenant_id` na criação, **se houver uma clínica no contexto**.
- Só o middleware `tenant` e o login da API definem esse contexto. Em comandos e jobs ele fica vazio, e o filtro automático não age. Por isso, os comandos de lembrete e de relatório filtram por `tenant_id` de forma explícita.
- `tenant_id` aceita nulo em sete tabelas: todas as de cadastro e agenda, menos `users` e `lista_espera`. As chaves estrangeiras não conferem se os dois registros são da mesma clínica. Essa garantia é da aplicação.

### Campos criptografados
CPF e notas clínicas são cifrados pela aplicação, com a chave `APP_KEY` ([ADR-012](adrs/ADR-012-criptografia-de-cpf-e-notas-clinicas.md)). Para buscar por CPF, o sistema compara `cpf_hash`, um HMAC-SHA256 dos dígitos calculado com `CPF_HASH_KEY`. O model recalcula o hash quando o CPF muda. Senhas são gravadas com bcrypt. Os demais campos, como telefone, e-mail, nascimento, convênio e observação, ficam em texto claro no banco.

### Como os horários são gravados
`inicio` e `fim` usam um tipo de data e hora **sem fuso**. O valor é a hora de parede da clínica: 09:00 é 09:00 no relógio dela. As faixas de disponibilidade guardam só a hora; os bloqueios, só a data.

`lembrete_enviado_em`, `avisado_em`, `created_at` e `updated_at` usam o relógio da aplicação, fixo em `America/Sao_Paulo` (`config/app.php`), e não o da clínica.

## 6. Interfaces públicas

### Saúde
`GET /health`, sem autenticação, responde um JSON fixo de sucesso. Não testa banco nem fila (`routes/web.php`).

### Painel (`routes/web.php`)
"Sessão" significa usuário logado e clínica identificada. As rotas de escrita também exigem o token CSRF.

| Método | Caminho | Autenticação | O que faz |
|---|---|---|---|
| GET | `/login` | visitante | Formulário de entrada |
| POST | `/login` | visitante | Autentica por e-mail e senha |
| POST | `/logout` | usuário logado | Encerra a sessão |
| qualquer | `/` | sessão | Redireciona para `/agenda` |
| GET | `/agenda` | sessão | Agenda do dia, com filtro por profissional |
| GET | `/agendamentos/novo` | sessão | Formulário de agendamento |
| POST | `/agendamentos` | sessão | Cria um agendamento |
| PATCH | `/agendamentos/{id}/status` | sessão | Muda o status |
| POST | `/agendamentos/{id}/anexos` | sessão | Envia PDF, JPG, PNG ou TXT de até 10 MB |
| GET | `/anexos/{id}` | sessão | Redireciona para a URL temporária do arquivo |
| GET | `/pacientes` | sessão | Lista e busca por nome |
| GET | `/pacientes/busca` | sessão | Busca por CPF |
| GET | `/pacientes/{id}` | sessão | Ficha e histórico, com notas clínicas |
| POST | `/pacientes` | sessão | Cadastra um paciente |
| GET | `/profissionais` | sessão | Lista profissionais e disponibilidades |
| GET | `/lista-espera` | sessão | Lista as entradas da espera |

### API v1 (`routes/api.php`)
A API é REST, com a versão na URL ([ADR-007](adrs/ADR-007-api-rest-com-versao-na-url.md)), e usa tokens do Sanctum ([ADR-008](adrs/ADR-008-autenticacao-da-api-com-sanctum.md)).

| Método | Caminho | Autenticação | O que faz |
|---|---|---|---|
| POST | `/api/v1/auth/token` | e-mail, senha e slug da clínica | Emite um token para o paciente |
| GET | `/api/v1/horarios` | token | Horários livres por profissional, serviço e data |
| GET | `/api/v1/agendamentos` | token | Agendamentos do paciente, em páginas de 20 |
| POST | `/api/v1/agendamentos` | token | Marca ou reagenda |
| DELETE | `/api/v1/agendamentos/{id}` | token | Muda o status para `cancelado`; não apaga o registro |

A API não tem rota para listar profissionais ou serviços, embora exija os ids deles. Como o app os obtém: **Não documentado**.

### Comandos do console
| Comando | O que faz |
|---|---|
| `lembretes:enfileirar` | Enfileira os lembretes das próximas 24 horas. É o único comando agendado. |
| `relatorios:faltas {clinica} {--mes=}` | Mostra no terminal a taxa de faltas por profissional. Sem mês, usa o anterior. |
| `pacientes:criptografar` | Cifra CPF e notas gravados em texto claro. Percorre todas as clínicas. |
| `inspire` | Exemplo do esqueleto do Laravel, sem uso no sistema. |

### Integrações de saída
| Destino | Uso | Autenticação e limite |
|---|---|---|
| WhatsApp Cloud API, da Meta | Lembrete por template; versão padrão `v18.0` | token de portador; 10 s por chamada |
| Twilio ([ADR-006](adrs/ADR-006-sms-pelo-twilio.md)) | Lembrete por SMS | SID e token; 10 s por chamada |
| S3 ([ADR-010](adrs/ADR-010-anexos-no-s3.md)) | Gravação de anexos e URLs assinadas | chave ou credencial do ambiente |
| Sentry | Exceções não tratadas | DSN; vazio no `.env.example` |

O job depende da interface `CanalLembrete`, não dos fornecedores ([ADR-005](adrs/ADR-005-interface-canal-de-lembrete.md)). Cada canal tem uma variável de driver. Com o valor `log`, que é o padrão, nada é enviado: a mensagem vai para o log e o lembrete é marcado como enviado.

## 7. Escalabilidade

**O que permite crescer.** Sessões ([ADR-011](adrs/ADR-011-sessoes-no-redis.md)) e anexos ([ADR-010](adrs/ADR-010-anexos-no-s3.md)) ficam fora da instância web, e a produção já operava com duas instâncias (`docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14). A fila aceita mais de um worker, embora as fontes só registrem um (mesmo postmortem). Uma migration roda uma vez para todas as clínicas ([ADR-013](adrs/ADR-013-schema-unico-com-tenant-id.md)).

**O que cresce com o uso:**

- `lembretes:enfileirar` faz uma consulta por clínica, em sequência. O time citou 900 clínicas ativas (`contexto/slack/geral.md`, 2025-02-03).
- A agenda filtra por clínica e pelo dia de `inicio`, mas não há índice que combine os dois. A busca de paciente por nome procura o trecho em qualquer posição, também sem índice próprio.
- O formulário de agendamento carrega todos os pacientes da clínica em um campo de seleção. A maior clínica tinha "uns 30 mil pacientes" (`contexto/slack/geral.md`, 2023-06-06).
- Banco e Redis são compartilhados por todas as clínicas.

Testes de carga, limites de capacidade e escala automática: **Não documentado**.

## 8. Segurança

| Tema | Como é hoje |
|---|---|
| Login do painel | E-mail e senha, com sessão no Redis de 120 minutos por padrão e opção de manter conectado. A sessão é regenerada na entrada. |
| Login da API | Token opaco do Sanctum, guardado como hash ([ADR-008](adrs/ADR-008-autenticacao-da-api-com-sanctum.md)). Cada login cria outro token. Não há validade nem rota de revogação. |
| Autorização | O acesso é separado por clínica e, na API, por paciente. Dentro da clínica, todo usuário acessa todas as telas: o campo `papel` (`admin`, `recepcao` ou `profissional`) só é exibido no topo do painel. |
| Isolamento | Escopo global por `tenant_id`, com testes em `tests/Feature/Tenancy/` para painel, anexos e API ([ADR-013](adrs/ADR-013-schema-unico-com-tenant-id.md)). |
| Dados sensíveis | CPF e notas cifrados na aplicação ([ADR-012](adrs/ADR-012-criptografia-de-cpf-e-notas-clinicas.md)). |
| Anexos | Download por URL válida por 10 minutos ([ADR-010](adrs/ADR-010-anexos-no-s3.md)). O sistema confere a clínica antes de gerá-la; depois, quem tiver a URL baixa o arquivo até ela vencer. |
| Limite de requisições | 60 por minuto na API, por usuário ou, sem login, por IP. O login do painel não tem limite. |
| CSRF e CORS | CSRF ativo no painel. A API aceita qualquer origem, sem envio de credenciais do navegador (`config/cors.php`). |
| Segredos | Lidos de variáveis de ambiente. O `.env.example` traz chaves fixas para desenvolvimento. |

**Não documentado:** rotação de chaves, política de retenção e exclusão de dados de pacientes, quem acessa o banco de produção e se esse acesso é registrado. A DPO recomendou o registro em 2022-05-03 (`contexto/emails/2022-05-03-dpo-criptografia.md`).

## 9. Observabilidade

- **Erros:** exceções não tratadas vão para o Sentry (`app/Exceptions/Handler.php`) quando há um DSN configurado. O Sentry era usado em produção (`docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14).
- **Logs da aplicação:** mudança de status, atualização da lista de espera e falha de um canal de lembrete. Um envio real que dá certo não gera log; fica só o horário em `lembrete_enviado_em`, sem o canal usado. Na mudança de status, o campo `usuario_id` pode ser um usuário do painel ou um paciente da API, sem distinção. O `.env.example` manda os logs para a saída de erro do processo; o destino em produção é **Não documentado**.
- **Jobs e saúde:** as falhas finais ficam em `failed_jobs`, sem painel de filas. `/health` só mostra que a aplicação responde. Como a rota abre sessão, ela também passa pelo Redis.
- **Métricas e tracing:** o código da aplicação não emite métricas. O tracing vem desligado no `.env.example` (`SENTRY_TRACES_SAMPLE_RATE=0`) e sem taxa padrão em `config/sentry.php`. O valor da taxa em produção é **Não documentado**.
- **Alertas:** o repositório não define nenhum. O postmortem de 2022-04-14 pediu um alerta de volume de erros no Sentry; nenhuma fonte confirma que foi criado.

## 10. Requisitos não funcionais

| Requisito | Como o sistema cumpre | Sustentação |
|---|---|---|
| Uma clínica não acessa dados de outra | Filtro por `tenant_id` nos models e clínica obtida do usuário autenticado | [ADR-013](adrs/ADR-013-schema-unico-com-tenant-id.md), `app/Tenancy/` |
| CPF e notas ilegíveis no banco, com busca por CPF | Cifra na aplicação e hash com chave | [ADR-012](adrs/ADR-012-criptografia-de-cpf-e-notas-clinicas.md), `app/Models/` |
| Horários no fuso de cada clínica | Ver a regra abaixo | `app/Models/Tenant.php`, `contexto/slack/geral.md` (2022-11-08) |
| Anexos sem acesso público | URL assinada, válida por 10 minutos | [ADR-010](adrs/ADR-010-anexos-no-s3.md), `app/Anexos/ArmazenamentoAnexos.php` |
| Qualquer instância atende qualquer requisição | Sessão no Redis e anexos no S3 | [ADR-011](adrs/ADR-011-sessoes-no-redis.md), [ADR-010](adrs/ADR-010-anexos-no-s3.md) |
| Versões antigas do app continuam funcionando | Rotas sob `/api/v1`; uma mudança grande pede outra versão. A regra já foi quebrada: a ADR registra uma mudança de formato na própria v1 | [ADR-007](adrs/ADR-007-api-rest-com-versao-na-url.md), `routes/api.php` |
| O mesmo lembrete não é enfileirado de novo enquanto aguarda na fila | Execução sem sobreposição, marca de envio e trava, que só vale por 1 hora | [ADR-004](adrs/ADR-004-fila-de-lembretes-no-redis.md), `app/Console/Commands/EnfileirarLembretes.php` |
| O job termina antes de a fila o devolver | Limites de 30 s no job, 60 s no worker e 90 s para a fila devolver o job | `app/Jobs/EnviarLembreteAgendamento.php`, `docker-compose.yml`, `config/queue.php` |

### Regra do fuso da clínica
**O sistema deve gravar e comparar horários no fuso de cada clínica. Os horários ficam gravados sem fuso.**

- **Gravação:** a hora digitada no painel ou enviada pelo app é gravada como veio, sem conversão.
- **Comparação:** `Tenant::agora()` calcula a hora atual no fuso da clínica (`app/Models/Tenant.php`). Agenda, horários livres, marcação pela API, lembretes e relatório usam esse método. O valor é convertido em texto de data e hora, sem fuso, antes de ser comparado com `inicio`.
- **Saída:** a API devolve `inicio` e `fim` sem fuso e não informa o fuso da clínica.

Ao mexer nesse código, não compare `inicio` com a hora do banco nem com o relógio global da aplicação. Ao ler `inicio`, o Laravel o trata como horário de São Paulo, seja qual for a clínica; compare o texto sem fuso, como o código já faz. Usar a hora do banco adiantou lembretes em 3 horas (`contexto/slack/geral.md`, 2022-11-08).

Metas de disponibilidade, tempo de resposta, volume e recuperação de desastres: **Não documentado**.

## 11. Riscos

Todos os riscos têm prova no código ou em uma fonte. Quando o efeito depende da produção, a linha diz. Os grupos vão do mais grave ao menos grave, pelo pior efeito possível: exposição de dados de saúde ou acesso indevido; lembrete ou agenda errados; operação e manutenção.

### Grupo 1: exposição de dados de saúde ou acesso indevido
| Risco | Evidência | Impacto | O que reduziria |
|---|---|---|---|
| **Isolamento:** sem clínica no contexto, como em jobs e comandos, o filtro não age e a consulta traz todas as clínicas; o banco também não garante a clínica dos registros | `app/Tenancy/TenantScope.php`; o teste `tests/Feature/Tenancy/IdentificarTenantTest.php` confirma o comportamento. A ata `contexto/atas/2022-05-20-reuniao-tenancy.md` prometeu `tenant_id` nos jobs e testes para eles; `app/Jobs/EnviarLembreteAgendamento.php` só leva o id, e `tests/Feature/Tenancy/` não cobre jobs. Em `database/migrations/2022_06_09_162000_add_tenant_id_to_tabelas_da_clinica.php`, a coluna aceita nulo e as chaves não incluem a clínica | Um comando, job ou rota nova pode expor dados de outra clínica sem erro, ou gravar registro sem clínica ou ligado a outra | Falhar quando não houver contexto, levar a clínica no job e testar jobs e comandos; no banco, tornar a coluna obrigatória e usar chaves compostas com `tenant_id` |
| **Login do painel sem limite de tentativas** | `routes/web.php`, `app/Http/Controllers/Auth/LoginController.php` | Permite tentar senhas em massa em contas que leem dados de saúde | Limitar por e-mail e IP |
| **Tokens:** não vencem, acumulam-se e não há como revogá-los pelo sistema | `config/sanctum.php`, `app/Http/Controllers/Api/V1/AuthController.php`, `routes/api.php` | Celular perdido mantém o acesso do paciente | Definir validade, trocar o token do mesmo dispositivo e criar a revogação |
| **Autorização:** o papel do usuário não é verificado | `app/Models/User.php`, `app/Providers/AuthServiceProvider.php`, `routes/web.php` | A recepção lê notas clínicas e anexos de todos os pacientes da clínica | Definir permissões por papel |
| **Conversão dos dados antigos sem confirmação:** não se sabe se todo CPF e toda nota anteriores à criptografia foram cifrados | `contexto/atas/2022-05-20-reuniao-tenancy.md` deixa a confirmação pendente, com prazo em 2022-05-27; nenhuma fonte posterior a dá como concluída | Se algum registro ficou de fora, CPF ou nota clínica está em texto claro no banco, e o paciente pode não aparecer na busca por CPF | Conferir no banco de produção se há valores não cifrados e registrar o resultado |
| **CPF, senha e notas fora dos campos cifrados:** na URL da busca e na sessão | `GET /pacientes/busca` em `routes/web.php`, com o CPF como parâmetro; `app/Exceptions/Handler.php` não exclui `senha`, `cpf` nem `notas_clinicas`; `config/session.php` não cifra a sessão | O CPF fica em texto claro no histórico do navegador e pode ir para logs de acesso; um formulário com erro deixa os três valores em texto claro no Redis | Fazer a busca por POST, excluir os campos do reenvio e cifrar a sessão |
| **Padrões de desenvolvimento podem valer em produção:** driver que só escreve no log e seed na partida da imagem | `config/lembretes.php`, `app/Lembretes/Canais/LogCanal.php`, `docker/entrypoint.sh`, `database/seeders/` | Sem a variável do driver, os lembretes são marcados como enviados e não saem, e telefone e mensagem vão para o log. Se a imagem subir em um banco vazio, cria clínicas de exemplo com senha conhecida; não há prova de que ela é usada em produção | Recusar o driver `log` e o seed em produção, mascarar os dados no log e separar as migrations da partida |
| **Contato do paciente sem validação nem edição:** telefone sem DDD recebe o 11, e o aceite de WhatsApp só é definido no cadastro | `app/Lembretes/Telefone.php`; o cadastro não valida o formato; `routes/web.php` e `routes/api.php` não têm edição de paciente; a opção no app foi prometida em `contexto/slack/geral.md`, 2023-09-12 | O lembrete, com nome e consulta, pode ir para outra pessoa; o paciente não consegue mudar o aceite, nem para retirá-lo, pelas interfaces daqui | Exigir e validar o telefone com DDD e criar a edição no painel e na API |

### Grupo 2: lembrete ou agenda errados
| Risco | Evidência | Impacto | O que reduziria |
|---|---|---|---|
| **Agenda sem todas as conferências:** o painel confere e grava sem trava, no agendamento e no CPF, e o status não tem regra de transição | `app/Http/Controllers/AgendamentoController.php` (inclusive `updateStatus`), `app/Http/Controllers/PacienteController.php` e `destroy` em `app/Http/Controllers/Api/V1/AgendamentoController.php`; o banco não impede sobreposição nem repetição de `cpf_hash` | Dois agendamentos no mesmo horário, inclusive entre painel e app, ou paciente em duplicidade; reativar um cancelado pode ocupar horário já dado a outro; o paciente pode cancelar uma falta e tirá-la do relatório | Travar o profissional como a API já faz, criar as duas restrições no banco, definir as transições válidas e conferir conflito ao reativar |
| **Envio sem confirmação do fornecedor:** o lembrete pode se repetir ou não chegar | `app/Jobs/EnviarLembreteAgendamento.php` envia antes de gravar; `app/Lembretes/CanalComFallback.php`; repetição relatada em `contexto/slack/arquitetura.md`, 2024-03-12. A regra anunciada foi "se a mensagem falhar, sai SMS" (`contexto/slack/geral.md`, 2023-09-12), mas não há rota de retorno em `routes/` | Se o fornecedor aceita e a resposta se perde, o paciente recebe de novo ou por dois canais; se o WhatsApp aceita e não entrega, o lembrete consta como enviado e o SMS não sai | Registrar cada tentativa e o id da mensagem, receber o status de entrega da Meta e acionar o SMS |
| **Agendador, fila ou Redis parados:** a trava do agendador usa o prazo padrão do Laravel, 24 horas; o job não confere se a consulta já começou; e um só Redis atende fila, sessão, cache e limites | `app/Console/Kernel.php`, `app/Jobs/EnviarLembreteAgendamento.php`, `config/queue.php`, `config/session.php`, `config/cache.php` | Se o comando morrer no meio, os lembretes podem parar até a trava vencer; se a fila atrasar, podem sair depois da consulta; uma queda do Redis derruba painel, API e lembretes ao mesmo tempo | Definir um prazo curto, alertar quando o comando não rodar, conferir o início antes de enviar, documentar a redundância do ElastiCache e separar os usos |
| **Lista de espera:** a tela diz "Avisado", mas ninguém recebe mensagem | `app/Listeners/AvisarListaEspera.php`, `resources/views/lista-espera/index.blade.php` | A equipe pode achar que o paciente foi avisado e perder a vaga | Enviar o aviso ou trocar o nome do campo e da coluna |
| **Feriados desatualizados** | `config/feriados.php`: os móveis param em 2020 | O app oferece horários em feriados móveis se a clínica não criar um bloqueio | Atualizar a lista e tornar os feriados configuráveis por clínica |
| **Fuso não informado ao app e sem teste fora de São Paulo** | `app/Http/Resources/AgendamentoResource.php`, `tests/CriaClinica.php` | O app pode mostrar a hora errada para clínica em outro fuso, e uma regressão passaria nos testes | Devolver o fuso na API e testar com outro |

### Grupo 3: operação e manutenção
| Risco | Evidência | Impacto | O que reduziria |
|---|---|---|---|
| **Chaves de criptografia:** não há suporte a troca | `config/app.php` só tem uma chave; `pacientes:criptografar` trata como texto claro o que não consegue decifrar; `app/Criptografia/HashCpf.php` aceita chave vazia | Trocar `APP_KEY` torna os campos ilegíveis, e rodar o comando depois disso os cifra duas vezes. Sem `CPF_HASH_KEY`, o hash perde a proteção do segredo, sem aviso | Procedimento de rotação, conferência das chaves na partida e trava no comando |
| **Proxy não confiável:** o balanceador não está configurado como proxy de confiança | `app/Http/Middleware/TrustProxies.php`, com `$proxies` vazio. O commit `69b2887` (2021-05-11) definiu `$proxies = '*'`, e `40d1dc9` (2023-07-11) voltou a deixar sem valor | Se só o balanceador informar o IP original, pacientes dividem o limite de 60 logins por minuto. O efeito em produção não foi verificado | Configurar os proxies de confiança e testar atrás do balanceador |
| **Consultas que crescem com a clínica** | `app/Http/Controllers/AgendamentoController.php`, método `create`; índices em `database/migrations/` | O formulário fica pesado nas clínicas grandes; não há medição | Buscar pacientes sob demanda, medir e criar índice por clínica e início |

## 12. ADRs relacionadas

O [índice das ADRs](adrs/README.md) traz a linha do tempo e as relações entre elas. Não há ADR sobre o fuso por clínica: o índice o trata como requisito não funcional, descrito na seção 10.

| Assunto | ADR vigente |
|---|---|
| Banco de dados | [ADR-001](adrs/ADR-001-postgresql-como-banco-de-dados.md) |
| Estilo da aplicação e telas | [ADR-002](adrs/ADR-002-monolito-laravel-com-blade.md) |
| Fila e worker | [ADR-004](adrs/ADR-004-fila-de-lembretes-no-redis.md) |
| Contrato dos canais de lembrete | [ADR-005](adrs/ADR-005-interface-canal-de-lembrete.md), alterada em parte pela ADR-015 |
| SMS | [ADR-006](adrs/ADR-006-sms-pelo-twilio.md), alterada em parte pela ADR-015 |
| Estilo e versão da API | [ADR-007](adrs/ADR-007-api-rest-com-versao-na-url.md) |
| Autenticação da API | [ADR-008](adrs/ADR-008-autenticacao-da-api-com-sanctum.md) |
| Infraestrutura de produção | [ADR-009](adrs/ADR-009-producao-na-aws.md) |
| Anexos | [ADR-010](adrs/ADR-010-anexos-no-s3.md) |
| Sessões do painel | [ADR-011](adrs/ADR-011-sessoes-no-redis.md) |
| Criptografia e busca por CPF | [ADR-012](adrs/ADR-012-criptografia-de-cpf-e-notas-clinicas.md) |
| Separação entre clínicas | [ADR-013](adrs/ADR-013-schema-unico-com-tenant-id.md) |
| Mudança de status | [ADR-014](adrs/ADR-014-evento-de-mudanca-de-status.md) |
| WhatsApp e ordem dos canais | [ADR-015](adrs/ADR-015-whatsapp-com-fallback-para-sms.md) |
