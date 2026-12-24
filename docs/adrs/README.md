# ADRs do Horalis

Porta de entrada das 15 decisões de arquitetura do Horalis, um sistema de agenda para clínicas com painel, API para o app do paciente e lembretes de consulta. Os detalhes e as provas estão em cada ADR; as linhas que as resumem abaixo têm a própria ADR como fonte.

## 1. Como ler

- **Accepted:** a decisão está em vigor.
- **Superseded:** a decisão foi substituída e **não vale para o sistema de hoje**. Leia só como histórico, e siga a ADR que a substituiu.
- **Alterada em parte:** uma ADR com `amended by` nos metadados continua Accepted, mas deve ser lida junto com a que a alterou.
- **Needs Input:** pergunta que as fontes do projeto não respondem. Alguém do time precisa responder; não deduza a resposta pelo código.

## 2. Linha do tempo

| Nº | Data | Título | Status | O que foi decidido |
|---|---|---|---|---|
| 001 | 2019-04-01 | [PostgreSQL como banco de dados](ADR-001-postgresql-como-banco-de-dados.md) | Accepted | Usar PostgreSQL como banco do sistema. |
| 002 | 2019-04-02 | [Monólito Laravel com telas em Blade](ADR-002-monolito-laravel-com-blade.md) | Accepted | Ter um só projeto em PHP com Laravel, sem front-end separado. |
| 003 | 2019-04-02 | [Um schema do banco por clínica](ADR-003-um-schema-por-clinica.md) | Superseded | Dar a cada clínica um schema próprio, com as mesmas tabelas. |
| 004 | 2020-02-12 | [Fila de lembretes no Redis com worker dedicado](ADR-004-fila-de-lembretes-no-redis.md) | Accepted | Tirar o envio do comando agendado e despachar um job por lembrete. |
| 005 | 2020-03-10 | [Interface CanalLembrete entre o job e os canais de envio](ADR-005-interface-canal-de-lembrete.md) | Accepted | Fazer o job depender de uma interface, e não do fornecedor. |
| 006 | 2020-03-10 | [Lembretes por SMS, com o Twilio como provedor](ADR-006-sms-pelo-twilio.md) | Accepted | Enviar os lembretes por SMS, usando o Twilio. |
| 007 | 2021-02-17 | [API REST do app do paciente com versão na URL](ADR-007-api-rest-com-versao-na-url.md) | Accepted | Criar a API no mesmo monólito, em REST, sob `/api/v1`. |
| 008 | 2021-02-17 | [Autenticação da API com tokens do Sanctum](ADR-008-autenticacao-da-api-com-sanctum.md) | Accepted | Autenticar o paciente com tokens guardados no banco, em vez de JWT. |
| 009 | 2021-06-07 | [Produção na AWS, com banco e Redis gerenciados](ADR-009-producao-na-aws.md) | Accepted | Levar a produção da VPS para a AWS, com RDS e ElastiCache. |
| 010 | 2021-08-10 | [Anexos no S3, com download por URL temporária](ADR-010-anexos-no-s3.md) | Accepted | Tirar os anexos do disco do servidor e nunca deixá-los públicos. |
| 011 | 2021-08-10 | [Sessões do painel no Redis](ADR-011-sessoes-no-redis.md) | Accepted | Guardar a sessão no Redis, para valer em qualquer instância. |
| 012 | 2022-05-04 | [Criptografia de CPF e notas clínicas, com hash para a busca por CPF](ADR-012-criptografia-de-cpf-e-notas-clinicas.md) | Accepted | Criptografar os dois campos na aplicação e buscar o CPF por um hash com chave. |
| 013 | 2022-05-20 | [Schema único com `tenant_id` e escopo global na aplicação](ADR-013-schema-unico-com-tenant-id.md) | Accepted | Guardar todas as clínicas nas mesmas tabelas, filtradas pela aplicação. |
| 014 | 2022-10-04 | [Evento interno para a mudança de status do agendamento](ADR-014-evento-de-mudanca-de-status.md) | Accepted | Mudar o status por um só método, que dispara um evento. |
| 015 | 2023-09-12 | [Lembretes por WhatsApp, com SMS como fallback](ADR-015-whatsapp-com-fallback-para-sms.md) | Accepted | Enviar pela Cloud API da Meta e usar o SMS sem aceite ou em caso de falha. |

## 3. Relações

Leia cada seta da origem para o destino: "ADR-013 supersedes ADR-003". Em `relates to`, que vale nos dois sentidos, a seta sai da ADR de número menor. A ADR-003, tracejada, é a única Superseded. A ADR-014 não tem relação com nenhuma outra.

```mermaid
flowchart TB
    A001["ADR-001: PostgreSQL"]
    A002["ADR-002: Monólito Laravel"]
    A003["ADR-003: Schema por clínica (Superseded)"]
    A004["ADR-004: Fila no Redis"]
    A005["ADR-005: Interface CanalLembrete"]
    A006["ADR-006: SMS pelo Twilio"]
    A007["ADR-007: API REST"]
    A008["ADR-008: Sanctum"]
    A009["ADR-009: Produção na AWS"]
    A010["ADR-010: Anexos no S3"]
    A011["ADR-011: Sessões no Redis"]
    A012["ADR-012: Criptografia de CPF e notas"]
    A013["ADR-013: Schema único com tenant_id"]
    A014["ADR-014: Evento de status"]
    A015["ADR-015: WhatsApp com fallback"]

    A003 -->|depends on| A001
    A013 -->|supersedes| A003
    A013 -->|depends on| A012
    A007 -->|depends on| A002
    A007 -->|relates to| A008
    A004 -->|relates to| A005
    A004 -->|relates to| A009
    A004 -->|relates to| A011
    A006 -->|depends on| A005
    A015 -->|amends, depends on| A005
    A015 -->|amends| A006
    A011 -->|depends on| A009
    A010 -->|relates to| A011

    classDef superseded fill:#f8d7da,stroke:#b02a37,color:#58151c,stroke-dasharray:5 5
    class A003 superseded
```

## 4. O que vale hoje

**Dados**
- [ADR-001](ADR-001-postgresql-como-banco-de-dados.md): PostgreSQL.
- [ADR-012](ADR-012-criptografia-de-cpf-e-notas-clinicas.md): CPF e notas clínicas criptografados.
- [ADR-013](ADR-013-schema-unico-com-tenant-id.md): clínicas nas mesmas tabelas, separadas por `tenant_id`.

**API**
- [ADR-007](ADR-007-api-rest-com-versao-na-url.md): REST sob `/api/v1`.
- [ADR-008](ADR-008-autenticacao-da-api-com-sanctum.md): tokens do Sanctum.

**Notificações**
- [ADR-004](ADR-004-fila-de-lembretes-no-redis.md): fila no Redis com worker.
- [ADR-005](ADR-005-interface-canal-de-lembrete.md): interface dos canais, com o contrato ampliado pela ADR-015.
- [ADR-006](ADR-006-sms-pelo-twilio.md): SMS pelo Twilio, hoje como segundo canal, por causa da ADR-015.
- [ADR-015](ADR-015-whatsapp-com-fallback-para-sms.md): WhatsApp primeiro, SMS depois.

**Infraestrutura**
- [ADR-009](ADR-009-producao-na-aws.md): produção na AWS. A prova está nos registros do time, não no repositório.
- [ADR-010](ADR-010-anexos-no-s3.md): anexos no S3.
- [ADR-011](ADR-011-sessoes-no-redis.md): sessões no Redis.

**Estrutura da aplicação**
- [ADR-002](ADR-002-monolito-laravel-com-blade.md): monólito Laravel com Blade.
- [ADR-014](ADR-014-evento-de-mudanca-de-status.md): evento de mudança de status.

> **Fora da lista:** a [ADR-003](ADR-003-um-schema-por-clinica.md) (um schema por clínica) não vale mais. Ela foi substituída pela [ADR-013](ADR-013-schema-unico-com-tenant-id.md).

## 5. Candidatos que não viraram ADR

Uma decisão vira ADR quando passa nos três Es: **Estrutural** (afeta como o sistema é construído ou integrado), **Evidente** (outros desenvolvedores precisarão entender o porquê) e **Estável** (tende a durar meses ou anos). Os códigos C são do [inventário](mapeamento/inventario.md).

| Candidato | Evidência | E que falhou | Por quê, neste caso |
|---|---|---|---|
| Busca com Scout e Meilisearch (C65) | `a08461f` e `0494bd3` (2023-05-16), `8629f57` (2023-05-18); reverts `a9de541`, `307e564` e `c99efbb` (2023-06-06); `contexto/slack/geral.md` (2023-05-09 e 2023-06-06) | Estável | Entrou como teste de duas semanas e saiu da `main` 21 dias depois do primeiro commit. A busca voltou para o banco. |
| Troca do php-cs-fixer pelo Pint (C63) | `d179407` e `97ab0bf` (2023-01-10); `contexto/slack/geral.md` (2023-01-10) | Estrutural | A troca mexeu na ferramenta de desenvolvimento. O commit de 120 arquivos que veio depois foi anunciado como "só de formatação". |
| Lembrete 3 horas adiantado (C62) | `81c9949` (2022-11-08); `contexto/slack/geral.md` (2022-11-08) | Estrutural | É a correção de um defeito. Em `app/Console/Commands/EnfileirarLembretes.php`, o "agora" passou a ser calculado no fuso da clínica, e a seleção, a ser feita clínica a clínica, com filtro por `tenant_id`. Fila, job e canais ficaram iguais. |
| Timeout, tentativas e espera dos jobs (C77) | `83763e2` (2024-03-12); `contexto/slack/arquitetura.md` (2024-03-12) | Estrutural | Mudaram valores no job e no comando do worker. A fila e o worker da ADR-004 são os mesmos, e o problema já está nas consequências dela. |
| Upgrades de Laravel e PHP (C16, C28, C60, C67) | `5f57d55` (2019-12-10), `2069974` (2021-01-12), `9cae2ef` (2022-09-13), `40d1dc9` (2023-07-11) | Estrutural | Depois dos quatro, o sistema segue o mesmo monólito Laravel com Blade da ADR-002. O último também mudou a imagem, tratada abaixo como C68. |
| Remoção do canal de e-mail (C74) | `5b4aca3` (2023-12-05); `16d93d2` (2023-09-12) | Estrutural | O commit só apagou `app/Lembretes/Canais/EmailCanal.php`, que nada mais usava: o e-mail já estava fora da cadeia desde `16d93d2`, mudança coberta pela ADR-015. |
| Sentry (C14) | `2bc64ae` (2019-09-10), `4e03756` (2024-09-24); `docs/postmortems/2022-04-12-deploy-travado.md` (2022-04-14) | Estrutural (limítrofe) | Ele só captura erros não tratados (`app/Exceptions/Handler.php`), e o rastreamento vem desligado (`SENTRY_TRACES_SAMPLE_RATE=0` no `.env.example`). Nenhum fluxo, dado ou contrato depende dele. |
| Fuso horário por clínica (C07, C10) | `9657955` (2019-04-03), `3b304c1` (2019-05-06); `contexto/slack/geral.md` (2022-11-08) | Estrutural (limítrofe) | É um requisito não funcional, não uma escolha entre desenhos. Entrou como uma linha em `config/app.php` e uma coluna com valor padrão em `tenants`, sem componente ou integração nova. |
| Código dentro da imagem do contêiner (C68) | `40d1dc9` (2023-07-11); `docker/Dockerfile` e `docker-compose.yml` | Estrutural (limítrofe) | O único uso que o repositório mostra é o compose local, com a imagem `horalis-app:dev`. Nada prova que ela roda em produção. |
| Regras da agenda em um serviço único (C34, C79) | `7be0a67` (2021-04-06), `e3b2252` (2025-01-21), `8cd4f7d` (2025-02-18) | Estrutural (limítrofe) | As regras foram reunidas em uma classe do mesmo monólito, `app/Agenda/Disponibilidade.php`, sem tabela, dependência ou serviço externo novo. |

### Casos limítrofes

O inventário marcou "sim" nos três Es para C07, C10, C34, C68, C74 e C79. Este README discorda no Estrutural, pelos fatos da tabela. Nos quatro casos abaixo há um argumento real a favor, e ele não bastou.

- **Sentry.** A favor: o curso inclui observabilidade entre os temas de ADR, e o Sentry detectou o incidente de 2022 "em dois minutos" (postmortem de 2022-04-14). Não bastou porque ele observa o sistema sem mudar como o sistema funciona: sem o Sentry, os fluxos, os dados e os contratos seriam os mesmos.
- **Fuso por clínica.** A favor: o horário é gravado sem fuso, a API o devolve assim (`app/Http/Resources/AgendamentoResource.php`), e ignorar a regra causou o erro de 2022-11-08. Não bastou porque se trata de um requisito não funcional: o sistema precisa gravar e comparar horários no fuso de cada clínica. Qualquer desenho teria de cumprir essa condição; por isso ela falha no Estrutural. No código, ela fica em um método, `Tenant::agora()` (`app/Models/Tenant.php`). Essa classificação é deste README, não de uma fonte da Horalis. A regra fica descrita no HLD (`docs/HLD.md`, ainda por escrever).
- **Código na imagem.** A favor: aplicação, worker e agendador usam a mesma imagem no compose, que antes montava a pasta do projeto. Não bastou porque o repositório só comprova o uso no ambiente local: nenhuma fonte mostra que essa é a imagem da produção.
- **Serviço da agenda.** A favor: painel e API dependem dele, e a API mudou para o app, com resposta 409 em conflito (`7be0a67`) e 422 fora da agenda (`8cd4f7d`). Não bastou porque a classe é interna ao monólito, e as respostas novas ficaram na mesma API da ADR-007.
