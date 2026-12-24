# Inventário de mudanças técnicas do Horalis (2019 a 2025)

Este inventário lista 83 candidatos: 39 ADR, 5 LIMÍTROFE e 39 NÃO ADR. As fontes são `contexto/`, `docs/ARQUITETURA.md`, `docs/postmortems/`, o histórico da `main` e o código no HEAD (`683762f`). O `README.md` da raiz não foi usado como fonte.

## Como ler

- **Data:** é a data escrita na fonte que registra a decisão; senão, a do primeiro commit. Quando a fonte só diz "ontem" ou "na sexta", vale a data da mensagem, com a explicação ao lado.
- **Id:** foi mantido da primeira versão do inventário, para não quebrar referências. Por isso, C72 e C73, com data corrigida, aparecem antes de C70 e C71.
- **Commit:** prova o que mudou e quando, não o motivo. Se a fonte descreve a regra sem dizer o porquê, o campo Motivo traz "Needs Input".
- **HEAD ou histórico:** indica se o arquivo existe hoje ou só em commits antigos.
- **Estrutural:** afeta como o sistema é construído ou integrado.
- **Evidente:** outros desenvolvedores precisarão entender o porquê no futuro. Falta de registro do motivo não conta contra; vira Needs Input.
- **Estável:** tende a durar meses ou anos, não semanas.
- **Classificação:** ADR quando os três são "sim". LIMÍTROFE quando é estrutural e falta um dos outros dois. NÃO ADR quando não é estrutural ou quando é prova de conceito, hotfix, formatador, upgrade de manutenção ou ajuste operacional.
- **Separação:** itens decididos juntos aparecem separados quando podem ser desfeitos um sem o outro. Cada upgrade de Laravel e PHP é um candidato só, porque os dois mudam no mesmo commit.

## Índice

| Id | Data | Candidato | Situação | Classificação |
|---|---|---|---|---|
| C01 | 2019-04-02 | Aplicação única (monólito) | vigente | ADR |
| C02 | 2019-04-02 | PHP com Laravel como stack de back-end | vigente | ADR |
| C03 | 2019-04-02 | Telas renderizadas no servidor com Blade, sem front-end separado | vigente | ADR |
| C04 | 2019-04-02 | PostgreSQL como banco de dados | vigente | ADR |
| C05 | 2019-04-02 | Hospedagem de produção em uma VPS única | substituída | LIMÍTROFE |
| C06 | 2019-04-02 | Isolamento de clínicas por um schema do banco para cada clínica | substituída | ADR |
| C07 | 2019-04-03 | Horários gravados no fuso local da aplicação (America/Sao_Paulo) | vigente | ADR |
| C08 | 2019-04-08 | Login do painel por e-mail e senha com sessão, só para a equipe | vigente | LIMÍTROFE |
| C09 | 2019-04-25 | Formatação com php-cs-fixer | substituída | NÃO ADR |
| C10 | 2019-05-06 | Fuso configurado por clínica | vigente | ADR |
| C11 | 2019-06-03 | Lembrete por e-mail enviado de forma síncrona por comando no cron | substituída | LIMÍTROFE |
| C12 | 2019-06-07 | Anexos no disco local do servidor | substituída | LIMÍTROFE |
| C13 | 2019-06-25 | Deploy por script SSH na VPS | removida | NÃO ADR |
| C14 | 2019-09-10 | Sentry para captura de erros | vigente | NÃO ADR |
| C15 | 2019-10-16 | Feriados em arquivo de configuração | vigente | NÃO ADR |
| C16 | 2019-12-10 | Upgrade para Laravel 6 e PHP 7.4 | substituída | NÃO ADR |
| C17 | 2020-02-12 | Envio de lembretes por fila, com worker dedicado | vigente | ADR |
| C18 | 2020-02-12 | Redis como driver da fila | vigente | ADR |
| C19 | 2020-02-12 | Trava contra lembrete duplicado na fila | vigente | NÃO ADR |
| C20 | 2020-02-13 | Cliente Redis predis | vigente | NÃO ADR |
| C21 | 2020-03-10 | SMS como canal de lembrete | alterada | ADR |
| C22 | 2020-03-10 | Twilio como provedor de SMS | vigente | ADR |
| C23 | 2020-03-10 | Interface CanalLembrete para os canais de envio | vigente | ADR |
| C24 | 2020-03-10 | Canal de lembrete único para todas as clínicas | alterada | NÃO ADR |
| C25 | 2020-03-24 | Teleconsulta como link externo no agendamento | vigente | NÃO ADR |
| C26 | 2020-07-08 | Envio de lembretes para o log em desenvolvimento | vigente | NÃO ADR |
| C27 | 2020-12-02 | tenants:migrate continua quando um schema falha | removida | NÃO ADR |
| C28 | 2021-01-12 | Upgrade para Laravel 8 e PHP 8.0 | substituída | NÃO ADR |
| C29 | 2021-02-17 | API do app do paciente no mesmo projeto | vigente | ADR |
| C30 | 2021-02-17 | Estilo REST para a API do paciente | vigente | ADR |
| C31 | 2021-02-17 | Versão da API na URL (/api/v1) | vigente | ADR |
| C32 | 2021-02-17 | Autenticação da API com tokens opacos do Sanctum | vigente | ADR |
| C33 | 2021-02-18 | Clínica informada pelo app no login e no header X-Clinica | substituída | ADR |
| C34 | 2021-04-06 | Trava de concorrência ao marcar pelo app, com resposta 409 | vigente | ADR |
| C35 | 2021-05-11 | Proxies confiáveis para uso atrás do balanceador | removida | NÃO ADR |
| C36 | 2021-05-11 | Log da aplicação em stderr | vigente | NÃO ADR |
| C37 | 2021-06-07 | Produção migrada da VPS para a AWS | vigente | ADR |
| C38 | 2021-06-07 | Postgres gerenciado (RDS) | vigente | ADR |
| C39 | 2021-06-07 | Redis gerenciado (ElastiCache) | vigente | ADR |
| C40 | 2021-06-15 | Agendador em contêiner próprio | vigente | LIMÍTROFE |
| C41 | 2021-06-22 | Rota de verificação de saúde | vigente | NÃO ADR |
| C42 | 2021-08-10 | Duas instâncias da aplicação atrás de um balanceador | vigente | ADR |
| C43 | 2021-08-10 | Anexos em armazenamento de objetos (S3) | vigente | ADR |
| C44 | 2021-08-10 | Download de anexo por URL temporária assinada | vigente | ADR |
| C45 | 2021-08-10 | Sessão do painel no Redis | vigente | ADR |
| C46 | 2021-08-10 | Emulador de S3 no ambiente de desenvolvimento | alterada | NÃO ADR |
| C47 | 2021-08-17 | Cache da aplicação no Redis | vigente | ADR |
| C48 | 2021-10-05 | Mudança no formato do agendamento na v1 | vigente | ADR |
| C49 | 2022-01-18 | Versão do Postgres no ambiente de desenvolvimento | vigente | NÃO ADR |
| C50 | 2022-02-15 | Validação dos dígitos do CPF no cadastro | vigente | NÃO ADR |
| C51 | 2022-04-11 | Convênio como texto livre no agendamento | vigente | NÃO ADR |
| C52 | 2022-04-14 | Deploy fora do horário comercial | não verificável | NÃO ADR |
| C53 | 2022-05-04 | Criptografia de CPF e notas clínicas em nível de campo | vigente | ADR |
| C54 | 2022-05-04 | Busca por CPF com hash com chave (HMAC-SHA256) | vigente | ADR |
| C55 | 2022-05-20 | Schema único com tenant_id e escopo global na aplicação | vigente | ADR |
| C56 | 2022-05-20 | Unificação dos dados em uma única janela | removida | NÃO ADR |
| C57 | 2022-06-28 | CPF obrigatório no cadastro de paciente | vigente | NÃO ADR |
| C58 | 2022-06-28 | CPF único por clínica | vigente | NÃO ADR |
| C59 | 2022-07-12 | Clínica da API identificada pelo dono do token | vigente | ADR |
| C60 | 2022-09-13 | Upgrade para Laravel 9 e PHP 8.1 | substituída | NÃO ADR |
| C61 | 2022-10-04 | Evento interno para mudança de status do agendamento | vigente | ADR |
| C62 | 2022-11-08 | Janela de lembretes calculada em PHP no fuso da clínica | vigente | NÃO ADR |
| C63 | 2023-01-10 | Laravel Pint como formatador | vigente | NÃO ADR |
| C64 | 2023-04-11 | Redis 7 no ambiente de desenvolvimento | vigente | NÃO ADR |
| C65 | 2023-05-09 | Teste de busca de pacientes com Scout e Meilisearch | removida | NÃO ADR |
| C66 | 2023-07-05 | composer.lock versionado | vigente | NÃO ADR |
| C67 | 2023-07-11 | Upgrade para Laravel 10 e PHP 8.2 | vigente | NÃO ADR |
| C68 | 2023-07-11 | Código incluído na imagem do contêiner | vigente | ADR |
| C69 | 2023-08-08 | Lista de espera por clínica | vigente | NÃO ADR |
| C72 | 2023-09-05 | Integração direta com a Cloud API da Meta | vigente | ADR |
| C73 | 2023-09-06 | Aceite do paciente para receber WhatsApp | vigente | ADR |
| C70 | 2023-09-12 | WhatsApp como canal principal de lembretes | vigente | ADR |
| C71 | 2023-09-12 | SMS como fallback do WhatsApp | vigente | ADR |
| C74 | 2023-12-05 | Remoção do canal de e-mail dos lembretes | vigente | ADR |
| C75 | 2024-01-16 | Reagendamento pelo app na mesma rota de criação | vigente | NÃO ADR |
| C76 | 2024-02-06 | Relatório de faltas por comando | vigente | NÃO ADR |
| C77 | 2024-03-12 | Limites de tempo e tentativas dos jobs de lembrete | vigente | NÃO ADR |
| C78 | 2024-06-11 | Remoção do MailHog do ambiente local | vigente | NÃO ADR |
| C79 | 2025-01-21 | Regras de disponibilidade em um serviço único | vigente | ADR |
| C80 | 2025-03-11 | Migrations e seed executados na subida do contêiner | vigente | NÃO ADR |
| C81 | 2025-04-15 | Lembrete também para agendamento confirmado | vigente | NÃO ADR |
| C82 | 2025-10-14 | Banco separado para testes no contêiner local | vigente | NÃO ADR |
| C83 | 2025-11-18 | Imagens de contêiner com versão fixa | vigente | NÃO ADR |

## A. Candidatos

### C01. Aplicação única (monólito)

- **Data:** 2019-04-02. Fonte: ata do kickoff.
- **Commits:**
  - `c5c258b` (2019-04-01): cria um único projeto Laravel, com um serviço de aplicação no compose.
- **Arquivos:** `composer.json` (HEAD); `docker-compose.yml` (HEAD); `routes/web.php` (HEAD); `routes/api.php` (HEAD).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: seção 2: "um monólito em PHP com Laravel".
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: "É um monólito Laravel (5.8)"; próximos passos: separar a agenda em microsserviço em 2020.
  - `contexto/slack/arquitetura.md`, 2021-02-17 10:03, Rafael Lima: "a api mora no mesmo monolito, em routes/api.php".
- **Motivo:** Prazo de três meses, sem espaço "para manter dois projetos (API + front)" (ata).
- **Alternativas:** Back-end em Node com SPA em React, descartada por falta de experiência do time e pelo prazo (ata). Separar a agenda em microsserviço aparece como plano futuro em `docs/ARQUITETURA.md`, não como alternativa avaliada.
- **Consequências registradas:** A API do paciente (2021) foi colocada no mesmo projeto.
- **Situação no HEAD:** vigente. `routes/web.php` e `routes/api.php` estão no mesmo projeto; não há outro serviço de aplicação em `docker-compose.yml` (app, worker e scheduler usam a mesma imagem).
- **3 Es:**
  - Estrutural: sim. Define a forma de implantação e a divisão do sistema.
  - Evidente: sim. Define onde qualquer código novo entra; quem quiser separar serviços precisa saber por que é um só.
  - Estável: sim. Continua no HEAD desde 2019.
- **Classificação:** ADR

### C02. PHP com Laravel como stack de back-end

- **Data:** 2019-04-02. Fonte: ata do kickoff (o primeiro commit é de 2019-04-01; ver divergência X01).
- **Commits:**
  - `c5c258b` (2019-04-01): esqueleto do Laravel 5.8 e PHP ^7.1.3 no composer; imagem PHP 7.3.
- **Arquivos:** `composer.json` (HEAD); `docker/Dockerfile` (HEAD).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: seção 2.
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: visão geral.
- **Motivo:** O time (Rafael e Juliana) domina PHP e Laravel e já entregou projetos assim; prazo de três meses não comporta stack nova (ata).
- **Alternativas:** Node com React, descartada: "ninguém do time tem experiência real com essa combinação e o prazo do MVP não comporta a curva de aprendizado" (ata).
- **Consequências registradas:** Rafael registrou que poderia fazer sentido rever se houvesse app ou front mais rico (ata).
- **Situação no HEAD:** vigente, com versões alteradas. `composer.json`: PHP ^8.2 e laravel/framework ^10.10; `composer.lock`: v10.50.3.
- **3 Es:**
  - Estrutural: sim. Todo o back-end depende do framework.
  - Evidente: sim. Quem mantiver ou quiser trocar a stack precisa do motivo e da alternativa descartada.
  - Estável: sim. Mesma stack até o HEAD.
- **Classificação:** ADR

### C03. Telas renderizadas no servidor com Blade, sem front-end separado

- **Data:** 2019-04-02. Fonte: ata do kickoff (o commit que remove o front é de 2019-04-01; ver X01).
- **Commits:**
  - `92b00f0` (2019-04-01): remove package.json, webpack.mix.js, Vue, Sass e JS do esqueleto (9 arquivos).
  - `5a498bb` (2019-04-04): cria o layout Blade e o CSS do painel.
- **Arquivos:** `resources/views/layouts/painel.blade.php` (HEAD); `public/css/painel.css` (HEAD); `package.json` (só no histórico; removido em `92b00f0`); `webpack.mix.js` (só no histórico; removido em `92b00f0`).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: seção 2: "Sem front-end separado".
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: "Não existe front-end separado nem build de JavaScript".
  - `contexto/slack/arquitetura.md`, 2021-02-17 10:02–10:03, Beatriz Nogueira e Rafael Lima: "tudo blade".
- **Motivo:** As telas do MVP são formulários e listagens, "sem necessidade de interface muito dinâmica"; prazo e time (ata).
- **Alternativas:** SPA em React, descartada pelos motivos de C02 (ata).
- **Consequências registradas:** Em 2021 a API precisou ser criada para o app, porque "hoje tudo é Blade" (Slack 2021-02-17 10:02).
- **Situação no HEAD:** vigente. As telas estão em `resources/views/` e não há `package.json` no HEAD.
- **3 Es:**
  - Estrutural: sim. Define como a interface é construída e entregue.
  - Evidente: sim. A ausência de front-end separado gera a pergunta, ainda mais depois da API de 2021.
  - Estável: sim. Vigente desde 2019.
- **Classificação:** ADR

### C04. PostgreSQL como banco de dados

- **Data:** 2019-04-02. Fonte: ata do kickoff (já configurado em 2019-04-01).
- **Commits:**
  - `c5c258b` (2019-04-01): DB_CONNECTION=pgsql no .env.example, default pgsql e serviço postgres:11 no compose.
- **Arquivos:** `config/database.php` (HEAD); `.env.example` (HEAD); `docker-compose.yml` (HEAD).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: "Banco: Postgres (o Rafael já deixou configurado)".
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: "O banco é PostgreSQL".
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: Postgres gerenciado (RDS).
- **Motivo:** Needs Input: por que Postgres foi escolhido; a ata só diz que já estava configurado.
- **Alternativas:** Needs Input: se outro banco foi considerado; nenhuma fonte cita.
- **Consequências registradas:** O banco "já fica apertado na VPS de tarde" (Slack 2020-02-12 10:15). O isolamento por schema (C06) e a discussão de RLS (C55) usam recursos dele.
- **Situação no HEAD:** vigente. `config/database.php` tem default pgsql; `docker-compose.yml` usa postgres:16.15-alpine.
- **3 Es:**
  - Estrutural: sim. É a persistência de todo o sistema.
  - Evidente: sim. Todo o modelo de dados depende dele; falta o motivo, que fica como Needs Input.
  - Estável: sim. Mesmo banco até o HEAD.
- **Classificação:** ADR

### C05. Hospedagem de produção em uma VPS única

- **Data:** 2019-04-02. Fonte: ata do kickoff.
- **Commits:**
  - `48fa4b5` (2019-06-25): cria script de deploy por SSH e crontab apontando para a VPS.
  - `cad4e26` (2021-06-08): remove scripts/ (deploy, crontab e supervisor).
- **Arquivos:** `scripts/deploy.sh` (só no histórico; removido em `cad4e26`); `scripts/crontab` (só no histórico; removido em `cad4e26`).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: "uma VPS contratada pelo Rafael".
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: "Produção roda numa única VPS".
  - `contexto/slack/arquitetura.md`, 2020-05-06 14:20, Marcos Teixeira: disco da VPS em 85%.
  - `contexto/slack/arquitetura.md`, 2021-06-07 09:35, Rafael Lima: "a VPS desliga dia 30".
- **Motivo:** Needs Input: por que VPS e não outro tipo de hospedagem.
- **Alternativas:** Needs Input: se outras hospedagens foram consideradas em 2019.
- **Consequências registradas:** SMTP da VPS lento de tarde (Slack 2020-02-11 09:22); Postgres apertado de tarde (2020-02-12 10:15); disco em 85% (2020-05-06).
- **Situação no HEAD:** substituída por C37. Os arquivos em `scripts/` foram removidos em `cad4e26`; não existem no HEAD.
- **3 Es:**
  - Estrutural: sim. Determina a topologia de produção.
  - Evidente: não. Não rege mais nada; o que ainda importa dela é contexto de C37.
  - Estável: sim. Vigorou de 2019 a junho de 2021.
- **Classificação:** LIMÍTROFE

### C06. Isolamento de clínicas por um schema do banco para cada clínica

- **Data:** 2019-04-02. Fonte: ata do kickoff.
- **Commits:**
  - `3b304c1` (2019-05-06): cria a tabela tenants, tenant_id em users e GerenciadorSchemas com CREATE SCHEMA.
  - `7a4da6a` (2019-05-08): middleware DefinirSchemaTenant troca o search_path; migrations da clínica vão para uma pasta própria.
  - `797ec44` (2019-05-10): comando tenants:migrate, um schema por vez.
  - `a9fcba1` (2019-05-14): validações exists nas tabelas da clínica.
  - `47031f4` (2019-05-17): comando tenants:criar.
  - `6d40f5d` (2019-11-05): barra de progresso no tenants:migrate.
  - `827b1b7` (2022-06-28): remove todo o mecanismo.
- **Arquivos:** `app/Tenancy/GerenciadorSchemas.php` (só no histórico; removido em `827b1b7`); `app/Http/Middleware/DefinirSchemaTenant.php` (só no histórico; removido em `827b1b7`); `app/Console/Commands/TenantsMigrate.php` (só no histórico; removido em `827b1b7`); `app/Console/Commands/CriarTenant.php` (só no histórico; removido em `827b1b7`); `app/Models/Tenant.php` (HEAD).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: seção 3.
  - `contexto/slack/arquitetura.md`, 2019-05-14 10:07–10:09, Juliana Prado e Rafael Lima: search_path e tenants:migrate funcionando.
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: seção "Banco de dados e clínicas".
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: causa raiz.
- **Motivo:** O advogado recomendou isolar os dados de cada clínica "da forma mais forte que for viável", por serem dados sensíveis na LGPD; com schemas, "uma consulta esquecida não enxerga outra clínica" (ata).
- **Alternativas:** Banco único com coluna `clinica_id`, descartada "pelo risco de vazamento de dados entre clínicas" (ata).
- **Consequências registradas:** Exigiu um jeito de migrar todos os schemas (ata). Em 2022-04-12, 380 schemas levaram cerca de 5h30 para migrar e houve erro 500 em clínicas ainda não migradas (postmortem).
- **Situação no HEAD:** substituída por C55. `827b1b7` apaga GerenciadorSchemas, o middleware e os comandos; `config/database.php` fixa search_path public.
- **3 Es:**
  - Estrutural: sim. Define a organização dos dados e do deploy.
  - Evidente: sim. Explica a origem do isolamento por LGPD e por que foi trocado em C55.
  - Estável: sim. Vigorou de maio de 2019 a junho de 2022.
- **Classificação:** ADR

### C07. Horários gravados no fuso local da aplicação (America/Sao_Paulo)

- **Data:** 2019-04-03. Fonte: commit `9657955`.
- **Commits:**
  - `9657955` (2019-04-03): timezone de UTC para America/Sao_Paulo e locale pt_BR.
  - `fb963ec` (2019-04-18): agendamentos.inicio e fim criados como dateTime.
- **Arquivos:** `config/app.php` (HEAD); `database/migrations/2019_04_18_171000_create_agendamentos_table.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2022-11-08 21:53, Juliana Prado: "o horário do agendamento tá gravado no horário de Brasília".
- **Motivo:** Needs Input: por que gravar horário local em vez de UTC.
- **Alternativas:** Needs Input: se UTC foi considerado para os agendamentos.
- **Consequências registradas:** A comparação com o now() do Postgres em UTC enfileirou lembretes 3 horas adiantados (Slack #geral 2022-11-08); ver C62.
- **Situação no HEAD:** vigente. `config/app.php` linha 77.
- **3 Es:**
  - Estrutural: sim. Afeta a semântica de todos os horários gravados.
  - Evidente: sim. Sem saber que o horário é local, o erro de 2022 pode se repetir.
  - Estável: sim. Vigente desde 2019.
- **Classificação:** ADR

### C08. Login do painel por e-mail e senha com sessão, só para a equipe

- **Data:** 2019-04-08. Fonte: commit `4cef92a`.
- **Commits:**
  - `4cef92a` (2019-04-08): LoginController próprio com Auth::attempt; remove cadastro, recuperação de senha e verificação de e-mail; adiciona a coluna papel.
- **Arquivos:** `app/Http/Controllers/Auth/LoginController.php` (HEAD); `app/Models/User.php` (HEAD); `config/auth.php` (HEAD).
- **Rastros:**
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: seção "Autenticação": sessão em arquivo; papéis admin, recepção e profissional.
- **Motivo:** Needs Input: por que remover recuperação de senha e autocadastro.
- **Alternativas:** Needs Input: alternativas de autenticação consideradas.
- **Consequências registradas:** Nenhuma fonte registra consequências do login em si; a sessão em arquivo gerou C45.
- **Situação no HEAD:** vigente, com o armazenamento da sessão alterado em C45. `routes/web.php` linhas 14–19.
- **3 Es:**
  - Estrutural: sim. Define o acesso ao painel.
  - Evidente: não. O documento de arquitetura descreve a sessão como "a padrão do Laravel"; não há escolha a explicar além dela.
  - Estável: sim. Mesmo mecanismo no HEAD.
- **Classificação:** LIMÍTROFE

### C09. Formatação com php-cs-fixer

- **Data:** 2019-04-25. Fonte: commit `d747518`.
- **Commits:**
  - `d747518` (2019-04-25): adiciona .php_cs.dist com regras PSR-2 e a dependência.
- **Arquivos:** `.php_cs.dist` (só no histórico; removido em `d179407`).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-01-10 10:00, Marcos Teixeira: "troquei o php-cs-fixer pelo Pint".
- **Motivo:** Needs Input: motivo da adoção.
- **Alternativas:** Needs Input: outras ferramentas avaliadas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** substituída por C63. `.php_cs.dist` removido em `d179407`.
- **3 Es:**
  - Estrutural: não. Só afeta a formatação do código.
  - Evidente: não. Ferramenta de estilo; o código não depende do motivo.
  - Estável: sim. Durou de 2019 a 2023.
- **Classificação:** NÃO ADR (formatador)

### C10. Fuso configurado por clínica

- **Data:** 2019-05-06. Fonte: commit `3b304c1`.
- **Commits:**
  - `3b304c1` (2019-05-06): coluna timezone em tenants, padrão America/Sao_Paulo.
  - `a00525b` (2022-03-15): a API compara horários livres com o "agora" no fuso da clínica.
  - `827b1b7` (2022-06-28): o painel usa now() no fuso da clínica.
  - `e3b2252` (2025-01-21): cria Tenant::agora().
- **Arquivos:** `app/Models/Tenant.php` (HEAD); `database/migrations/2019_05_06_140000_create_tenants_table.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2022-11-08 23:41, Juliana Prado: "no fuso de cada clínica".
- **Motivo:** Needs Input: se havia clínicas em outros fusos em 2019.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** O hotfix de lembretes passou a depender desse campo (C62).
- **Situação no HEAD:** vigente. `app/Models/Tenant.php` linhas 25–28.
- **3 Es:**
  - Estrutural: sim. É um atributo do tenant usado na agenda, na API e nos lembretes.
  - Evidente: sim. Quem comparar horários precisa saber por que o "agora" vem da clínica e não do servidor.
  - Estável: sim. Vigente desde 2019.
- **Classificação:** ADR

### C11. Lembrete por e-mail enviado de forma síncrona por comando no cron

- **Data:** 2019-06-03. Fonte: Slack #arquitetura (15:40); commit em 2019-06-04; previsto na ata de 2019-04-02.
- **Commits:**
  - `2187466` (2019-06-04): comando lembretes:enviar com Mail::send dentro do laço, a cada 10 minutos.
  - `4115d91` (2019-07-05): só envia para status agendado.
  - `d79772d` (2020-02-17): apaga o comando.
- **Arquivos:** `app/Console/Commands/EnviarLembretes.php` (só no histórico; removido em `d79772d`); `app/Mail/LembreteConsulta.php` (só no histórico; removido em `850b301`); `app/Console/Kernel.php` (HEAD).
- **Rastros:**
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: escopo e "comando agendado no cron".
  - `contexto/slack/arquitetura.md`, 2019-06-03 15:40–15:42, Juliana Prado e Rafael Lima: "por enquanto síncrono mesmo, são 3 clínicas".
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: seção "Lembretes".
- **Motivo:** Envio síncrono: "por enquanto síncrono mesmo, são 3 clínicas" (Slack 2019-06-03 15:42). E-mail como canal: Needs Input: a ata lista o canal no escopo, sem justificar.
- **Alternativas:** Needs Input: se outro modelo foi avaliado em 2019.
- **Consequências registradas:** Mensagem de 2020-02-11 09:15: na véspera ("ontem às 18h") o comando levou 14 minutos e se sobrepôs à execução seguinte, com lembretes em duplicidade (Slack 09:14–09:16).
- **Situação no HEAD:** substituída por C17 no envio e por C21 no canal. O comando não existe no HEAD.
- **3 Es:**
  - Estrutural: sim. Define o fluxo de envio de lembretes.
  - Evidente: não. Ponto de partida declarado provisório; o que importa dele é contexto de C17.
  - Estável: sim. Durou oito meses, apesar do "por enquanto".
- **Classificação:** LIMÍTROFE

### C12. Anexos no disco local do servidor

- **Data:** 2019-06-07. Fonte: commit `33e9bfb`.
- **Commits:**
  - `33e9bfb` (2019-06-07): disco anexos em storage/app/anexos, upload e download pelo Laravel.
  - `1eec607` (2021-08-11): passa o upload e o download para o S3.
  - `d7a7363` (2022-08-09): remove o disco anexos da configuração.
- **Arquivos:** `config/filesystems.php` (HEAD); `app/Http/Controllers/AnexoController.php` (HEAD).
- **Rastros:**
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: seção "Anexos".
  - `contexto/slack/arquitetura.md`, 2021-08-10 10:45, Juliana Prado: "anexo vai pra storage/app/anexos, disco local do servidor".
- **Motivo:** Needs Input: por que essa opção foi escolhida.
- **Alternativas:** Needs Input: alternativas consideradas em 2019.
- **Consequências registradas:** Com duas instâncias, o upload caiu em uma e o download na outra, com 404 (Slack 2021-08-10 10:40–10:45).
- **Situação no HEAD:** substituída por C43. Não há disco anexos em `config/filesystems.php` no HEAD.
- **3 Es:**
  - Estrutural: sim. Prende o armazenamento a um servidor.
  - Evidente: não. Não rege mais nada; o que importa dele é contexto de C43.
  - Estável: sim. Vigorou de 2019 a agosto de 2021.
- **Classificação:** LIMÍTROFE

### C13. Deploy por script SSH na VPS

- **Data:** 2019-06-25. Fonte: commit `48fa4b5`.
- **Commits:**
  - `48fa4b5` (2019-06-25): git pull, composer install, migrate e tenants:migrate via SSH.
  - `e4cf1d5` (2020-02-12): acrescenta queue:restart.
  - `cad4e26` (2021-06-08): remove o script.
- **Arquivos:** `scripts/deploy.sh` (só no histórico; removido em `cad4e26`).
- **Rastros:**
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: "O deploy é feito com scripts/deploy.sh".
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: em 2022, "o deploy é feito pela pipeline".
- **Motivo:** Needs Input: motivo do formato.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** removida em `cad4e26`. O postmortem descreve uma pipeline, mas ela não está no repositório.
- **3 Es:**
  - Estrutural: não. Procedimento operacional, fora da construção do sistema.
  - Evidente: não. O script não existe mais e nada depende dele.
  - Estável: sim. Vigorou de 2019 a 2021.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C14. Sentry para captura de erros

- **Data:** 2019-09-10. Fonte: commit `2bc64ae`.
- **Commits:**
  - `2bc64ae` (2019-09-10): dependência sentry-laravel ^1.1, config e captura no Handler.
  - `4e03756` (2024-09-24): sobe para ^4.1 e atualiza a config.
- **Arquivos:** `config/sentry.php` (HEAD); `app/Exceptions/Handler.php` (HEAD); `composer.json` (HEAD).
- **Rastros:**
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: "O Sentry detectou o problema em dois minutos".
  - `contexto/slack/arquitetura.md`, 2022-04-12 10:18, Thiago Fonseca: erros "column convenio does not exist" no Sentry.
- **Motivo:** Needs Input: motivo da adoção.
- **Alternativas:** Needs Input: outras ferramentas avaliadas.
- **Consequências registradas:** Alerta às 10h14 no incidente de 2022-04-12 e erros agrupados por mensagem (postmortem).
- **Situação no HEAD:** vigente, versão alterada. `app/Exceptions/Handler.php` chama Integration::captureUnhandledException.
- **3 Es:**
  - Estrutural: não. Ferramenta de observação ligada em um só ponto; o sistema não depende dela para funcionar.
  - Evidente: sim. Alguém pode perguntar por que este serviço; o motivo é Needs Input.
  - Estável: sim. Vigente desde 2019.
- **Classificação:** NÃO ADR (detalhe interno, configuração ou ferramenta)

### C15. Feriados em arquivo de configuração

- **Data:** 2019-10-16. Fonte: commit `20ed8e7`.
- **Commits:**
  - `20ed8e7` (2019-10-16): cria config/feriados.php e bloqueia agendamento nesses dias.
  - `9a30a65` (2020-01-15): acrescenta os feriados móveis de 2020.
- **Arquivos:** `config/feriados.php` (HEAD).
- **Rastros:**
  - `git log`, 2019-10-16 e 2020-01-15, Juliana Prado: só os commits.
- **Motivo:** Needs Input: por que arquivo e não tabela.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. Os feriados móveis do arquivo vão só até 2020-06-11.
- **3 Es:**
  - Estrutural: não. Regra de negócio com dados fixos.
  - Evidente: sim. Quem mantiver a agenda vai perguntar por que as datas ficam em arquivo.
  - Estável: sim. Mesmo arquivo desde 2019.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C16. Upgrade para Laravel 6 e PHP 7.4

- **Data:** 2019-12-10. Fonte: commit `5f57d55`.
- **Commits:**
  - `5f57d55` (2019-12-10): framework ^6.2 e imagem php:7.4-fpm no mesmo commit.
  - `607f9c8` (2019-12-12): troca helpers globais por Str e Arr.
- **Arquivos:** `composer.json` (HEAD); `docker/Dockerfile` (HEAD).
- **Rastros:**
  - `git log`, 2019-12-10 10:15, Rafael Lima; 2019-12-12 15:30, Juliana Prado: só os commits.
- **Motivo:** Needs Input: motivo e momento do upgrade.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** substituída por C28.
- **3 Es:**
  - Estrutural: não. Mantém a stack; troca a versão.
  - Evidente: não. Atualização de versão, sem escolha de desenho a explicar.
  - Estável: sim. Durou até 2021-01-12.
- **Classificação:** NÃO ADR (upgrade de manutenção)

### C17. Envio de lembretes por fila, com worker dedicado

- **Data:** 2020-02-12. Fonte: Slack #arquitetura (10:25).
- **Commits:**
  - `e4cf1d5` (2020-02-12): serviço worker no compose e supervisor na VPS, 5 tentativas.
  - `2fb26b9` (2020-02-13): job EnviarLembreteAgendamento na fila notificacoes.
  - `d79772d` (2020-02-17): lembretes:enviar vira lembretes:enfileirar, que só despacha jobs.
  - `6252025` (2020-02-19): tabela failed_jobs.
- **Arquivos:** `app/Jobs/EnviarLembreteAgendamento.php` (HEAD); `app/Console/Commands/EnfileirarLembretes.php` (HEAD); `scripts/supervisor/horalis-worker.conf` (só no histórico; removido em `cad4e26`); `database/migrations/2019_08_19_000000_create_failed_jobs_table.php` (HEAD); `docker-compose.yml` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-02-11 09:14–09:36, Marcos Teixeira, Juliana Prado e Rafael Lima: problema e proposta.
  - `contexto/slack/arquitetura.md`, 2020-02-12 10:10–10:27, Marcos Teixeira e Rafael Lima: "redis + worker dedicado".
  - `contexto/slack/arquitetura.md`, 2020-02-17 09:40–2020-02-18 09:05, Marcos Teixeira e Juliana Prado: em produção.
- **Motivo:** O comando síncrono passou do intervalo do cron e gerou lembretes duplicados; withoutOverlapping sozinho não resolveria o tempo (Slack 2020-02-11 09:15–09:33).
- **Alternativas:** withoutOverlapping sozinho, tratado como paliativo: "resolve a duplicação, não o tempo" (Slack 2020-02-11 09:30–09:31).
- **Consequências registradas:** Enfileirar passou a levar 3 segundos e não houve queixa de duplicado no dia seguinte (Slack 2020-02-17 11:20 e 2020-02-18 09:05). Os jobs puderam ser reprocessados no incidente de 2022 (postmortem).
- **Situação no HEAD:** vigente. `docker-compose.yml` linhas 40–42 e o construtor do job usam a fila notificacoes.
- **3 Es:**
  - Estrutural: sim. Cria processamento assíncrono e um processo novo.
  - Evidente: sim. Explica por que o envio não acontece dentro do comando.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** ADR

### C18. Redis como driver da fila

- **Data:** 2020-02-12. Fonte: Slack #arquitetura (10:25).
- **Commits:**
  - `e4cf1d5` (2020-02-12): serviço redis:5-alpine no compose.
  - `2fb26b9` (2020-02-13): QUEUE_CONNECTION=redis e default redis.
- **Arquivos:** `config/queue.php` (HEAD); `.env.example` (HEAD); `docker-compose.yml` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-02-12 10:10–10:25, Marcos Teixeira, Rafael Lima e Juliana Prado: comparação das opções.
- **Motivo:** Driver database faria polling e lock no Postgres, que já ficava apertado, e havia dúvida sobre o schema da tabela; Redis é leve (Slack 2020-02-12 10:15–10:23).
- **Alternativas:** Driver database (carga no Postgres e dúvida de schema); SQS (não estavam na AWS, "não vou abrir conta na aws só pra ter fila") (Slack 2020-02-12 10:12–10:19).
- **Consequências registradas:** Rafael deixou aberta a revisão se fossem para a AWS (10:19). O Redis foi reaproveitado para sessão em 2021 (C45).
- **Situação no HEAD:** vigente. `config/queue.php` linha 16 e worker com queue:work redis.
- **3 Es:**
  - Estrutural: sim. Acrescenta um componente de infraestrutura.
  - Evidente: sim. Explica por que Redis e não a tabela jobs ou o SQS.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** ADR

### C19. Trava contra lembrete duplicado na fila

- **Data:** 2020-02-12. Fonte: Slack #arquitetura (10:28); commit da trava em 2020-02-27.
- **Commits:**
  - `d79772d` (2020-02-17): withoutOverlapping no agendamento do comando.
  - `8142e75` (2020-02-27): Cache::add por agendamento, com validade de uma hora.
- **Arquivos:** `app/Console/Commands/EnfileirarLembretes.php` (HEAD); `app/Console/Kernel.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-02-11 09:33, Rafael Lima: "o withoutOverlapping entra junto".
  - `contexto/slack/arquitetura.md`, 2020-02-12 10:28–10:29, Juliana Prado e Marcos Teixeira: "um lock no cache por agendamento".
- **Motivo:** Não despachar o mesmo lembrete duas vezes se o worker atrasar (Slack 2020-02-12 10:28).
- **Alternativas:** Needs Input: outras formas de trava avaliadas.
- **Consequências registradas:** Em 2024 ainda apareceram lembretes repetidos, por outra causa (C77).
- **Situação no HEAD:** vigente. `app/Console/Commands/EnfileirarLembretes.php` linha 33 e `app/Console/Kernel.php` linha 15.
- **3 Es:**
  - Estrutural: não. Detalhe interno do comando de lembretes.
  - Evidente: sim. Quem alterar o comando precisa saber o que a trava evita.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** NÃO ADR (detalhe interno, configuração ou ferramenta)

### C20. Cliente Redis predis

- **Data:** 2020-02-13. Fonte: commit `2fb26b9`.
- **Commits:**
  - `2fb26b9` (2020-02-13): adiciona predis ^1.1 e muda o cliente padrão de phpredis para predis.
- **Arquivos:** `config/database.php` (HEAD); `composer.json` (HEAD).
- **Rastros:**
  - `git log`, 2020-02-13 10:45, Marcos Teixeira: só o commit.
- **Motivo:** Needs Input: por que predis e não a extensão phpredis.
- **Alternativas:** Needs Input: se phpredis foi testado.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente, versão alterada (^2.2 em `composer.json`).
- **3 Es:**
  - Estrutural: não. Troca de biblioteca cliente.
  - Evidente: não. Biblioteca trocável por configuração.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** NÃO ADR (gestão de dependências)

### C21. SMS como canal de lembrete

- **Data:** 2020-03-10. Fonte: Slack #arquitetura (10:15).
- **Commits:**
  - `8aad430` (2020-03-12): classe SmsTwilio e config/lembretes.php.
  - `ecca671` (2020-03-16): canal padrão muda de email para sms.
  - `13eb367` (2020-09-09): normaliza telefone para E.164, com DDD 11 quando falta.
- **Arquivos:** `app/Lembretes/Canais/SmsTwilio.php` (HEAD); `config/lembretes.php` (HEAD); `app/Lembretes/Telefone.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-03-10 10:02–10:15, Helena Duarte, Juliana Prado, Marcos Teixeira e Rafael Lima: pedido e decisão.
  - `contexto/slack/arquitetura.md`, 2020-03-16 11:45, Marcos Teixeira: em produção nas 3 parceiras.
- **Motivo:** Paciente não lê e-mail; faltas em 22% em fevereiro na Odonto Vila Mariana; as clínicas pedem SMS (Slack 2020-03-10 10:02–10:15).
- **Alternativas:** Ficar só no e-mail e melhorar texto e horário (rejeitada: "não é questão de horário"); WhatsApp oficial (na época "bem burocrático") (Slack 2020-03-10 10:10–10:14).
- **Consequências registradas:** Custo por mensagem ("uns centavos", 2020-03-11). Em 2023: 18% de faltas no piloto, "é caro por mensagem" (Slack #geral 2023-09-12 10:18).
- **Situação no HEAD:** alterada: em 2023 deixou de ser o canal principal e virou fallback (C70, C71). `config/lembretes.php` linha 7.
- **3 Es:**
  - Estrutural: sim. Muda o canal externo de comunicação.
  - Evidente: sim. Explica por que os lembretes saíram do e-mail.
  - Estável: sim. Continua em uso no HEAD.
- **Classificação:** ADR

### C22. Twilio como provedor de SMS

- **Data:** 2020-03-10. Fonte: Slack #arquitetura (10:18).
- **Commits:**
  - `8aad430` (2020-03-12): chamada HTTP direta à API do Twilio com Guzzle, sem SDK.
  - `9e96e89` (2023-07-13): passa a usar o cliente HTTP do Laravel.
- **Arquivos:** `app/Lembretes/Canais/SmsTwilio.php` (HEAD); `config/lembretes.php` (HEAD); `.env.example` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-03-10 10:18, Rafael Lima: "API simples e tem número brasileiro".
  - `contexto/slack/arquitetura.md`, 2020-03-11 14:10, Marcos Teixeira: conta criada.
  - `contexto/slack/arquitetura.md`, 2024-03-12 09:50, Thiago Fonseca: instabilidade.
- **Motivo:** Provedor externo, API simples e número brasileiro (Slack 2020-03-10 10:18).
- **Alternativas:** Needs Input: outros provedores olhados; nenhum é citado.
- **Consequências registradas:** Instabilidade com timeouts, relatada em 2024-03-12 como "ontem à tarde", com jobs presos e lembretes repetidos (C77).
- **Situação no HEAD:** vigente. `app/Lembretes/Canais/SmsTwilio.php` chama api.twilio.com.
- **3 Es:**
  - Estrutural: sim. Dependência de fornecedor externo.
  - Evidente: sim. Explica a dependência do fornecedor.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** ADR

### C23. Interface CanalLembrete para os canais de envio

- **Data:** 2020-03-10. Fonte: Slack #arquitetura (10:24).
- **Commits:**
  - `850b301` (2020-03-10): cria a interface, EmailCanal e a ligação no provider; o job passa a depender da interface.
  - `16d93d2` (2023-09-12): acrescenta o método aceita.
- **Arquivos:** `app/Lembretes/CanalLembrete.php` (HEAD); `app/Lembretes/Canais/EmailCanal.php` (só no histórico; removido em `5b4aca3`); `app/Providers/AppServiceProvider.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-03-10 10:22–10:30, Helena Duarte, Rafael Lima e Juliana Prado: "cria uma interface CanalLembrete".
  - `contexto/slack/geral.md`, 2023-09-12 10:05–10:06, Marcos Teixeira e Juliana Prado: "a interface de 2020 se pagou".
- **Motivo:** Deixar preparado para WhatsApp: "quando vier whatsapp é só mais uma" (Slack 2020-03-10 10:22–10:24).
- **Alternativas:** O job chamar o Twilio direto (rejeitada, Slack 2020-03-10 10:24).
- **Consequências registradas:** O WhatsApp entrou como mais uma implementação: "quase não mexemos no job" (Slack #geral 2023-09-12 10:05).
- **Situação no HEAD:** vigente, contrato alterado. `app/Lembretes/CanalLembrete.php` tem nome, aceita e enviar.
- **3 Es:**
  - Estrutural: sim. Separa o job dos fornecedores.
  - Evidente: sim. Explica por que o job não chama o fornecedor direto.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** ADR

### C24. Canal de lembrete único para todas as clínicas

- **Data:** 2020-03-10. Fonte: Slack #arquitetura (10:27).
- **Commits:**
  - `8aad430` (2020-03-12): escolha por LEMBRETES_CANAL.
  - `ecca671` (2020-03-16): LEMBRETES_CANAL=sms no .env.example.
  - `16d93d2` (2023-09-12): troca por lista fixa de canais em config/lembretes.php.
- **Arquivos:** `config/lembretes.php` (HEAD); `.env.example` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-03-10 10:25–10:27, Juliana Prado e Rafael Lima: "um canal pra todo mundo, configurado no .env".
- **Motivo:** "por enquanto simples" (Slack 2020-03-10 10:27).
- **Alternativas:** A clínica escolher nas configurações (pergunta de Juliana, 10:25).
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** alterada. Os canais continuam globais, mas em lista fixa (`config/lembretes.php` linha 7), não no .env.
- **3 Es:**
  - Estrutural: não. Escolha de configuração.
  - Evidente: sim. Uma clínica pode pedir canal próprio, e a pergunta volta.
  - Estável: sim. Continua global no HEAD.
- **Classificação:** NÃO ADR (detalhe interno, configuração ou ferramenta)

### C25. Teleconsulta como link externo no agendamento

- **Data:** 2020-03-24. Fonte: commit `e28ebbc`.
- **Commits:**
  - `e28ebbc` (2020-03-24): coluna link_teleconsulta e campo no formulário.
  - `f6926c7` (2020-03-26): mostra o link na agenda.
  - `b753a26` (2020-04-02): inclui o link no lembrete.
- **Arquivos:** `app/Models/Agendamento.php` (HEAD); `database/migrations/2020_03_24_101500_add_link_teleconsulta_to_agendamentos_table.php` (HEAD).
- **Rastros:**
  - `git log`, 2020-03-24 a 2020-04-02, Juliana Prado e Marcos Teixeira: só os commits.
- **Motivo:** Needs Input: motivo e origem do pedido.
- **Alternativas:** Needs Input: se vídeo integrado foi considerado.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. Campo em `app/Models/Agendamento.php` linha 43.
- **3 Es:**
  - Estrutural: não. Campo de texto em uma tabela existente.
  - Evidente: não. Campo de link que se explica sozinho.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C26. Envio de lembretes para o log em desenvolvimento

- **Data:** 2020-07-08. Fonte: commit `8e6ba6a`.
- **Commits:**
  - `8e6ba6a` (2020-07-08): LogCanal envolve o canal real quando o driver é log.
  - `16d93d2` (2023-09-12): mesmo padrão para WhatsApp e SMS na fábrica.
- **Arquivos:** `app/Lembretes/Canais/LogCanal.php` (HEAD); `app/Lembretes/FabricaDeCanais.php` (HEAD).
- **Rastros:**
  - `git log`, 2020-07-08 14:30, Marcos Teixeira: só o commit.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. O driver padrão é log em `config/lembretes.php`.
- **3 Es:**
  - Estrutural: não. Conveniência de ambiente.
  - Evidente: não. Conveniência de ambiente que se explica pelo código.
  - Estável: sim. Vigente desde 2020.
- **Classificação:** NÃO ADR (ambiente de desenvolvimento ou teste)

### C27. tenants:migrate continua quando um schema falha

- **Data:** 2020-12-02. Fonte: commit `827eee1`.
- **Commits:**
  - `827eee1` (2020-12-02): try/catch por schema e lista de falhas no fim.
  - `d2bbdab` (2022-04-20): registra no log o tempo de cada schema.
- **Arquivos:** `app/Console/Commands/TenantsMigrate.php` (só no histórico; removido em `827b1b7`).
- **Rastros:**
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: ação "Registrar o tempo de cada schema".
  - `contexto/slack/arquitetura.md`, 2022-04-20 11:30, Juliana Prado: ação concluída.
- **Motivo:** Registrar o tempo por schema: o comando não mostrava tempo nem estimativa (postmortem). Continuar após falha: Needs Input: por que `827eee1` mudou esse comportamento.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** removida em `827b1b7` junto com o comando.
- **3 Es:**
  - Estrutural: não. Comportamento de um comando operacional.
  - Evidente: não. O comando não existe mais.
  - Estável: sim. Durou de dezembro de 2020 a junho de 2022.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C28. Upgrade para Laravel 8 e PHP 8.0

- **Data:** 2021-01-12. Fonte: commit `2069974`.
- **Commits:**
  - `2069974` (2021-01-12): framework ^8.12 e imagem php:8.0-fpm; limitador da API em 60 requisições por minuto no provider.
  - `110855e` (2021-01-14): seeders e factories no formato novo.
- **Arquivos:** `composer.json` (HEAD); `docker/Dockerfile` (HEAD); `app/Providers/RouteServiceProvider.php` (HEAD).
- **Rastros:**
  - `git log`, 2021-01-12 10:20, Rafael Lima; 2021-01-14 15:40, Juliana Prado: só os commits.
- **Motivo:** Needs Input: motivo e momento do upgrade.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** substituída por C60.
- **3 Es:**
  - Estrutural: não. Mantém a stack; troca a versão.
  - Evidente: não. Atualização de versão, sem escolha de desenho a explicar.
  - Estável: sim. Durou até 2022-09-13.
- **Classificação:** NÃO ADR (upgrade de manutenção)

### C29. API do app do paciente no mesmo projeto

- **Data:** 2021-02-17. Fonte: Slack #arquitetura (10:03).
- **Commits:**
  - `e75f608` (2021-03-04): controllers em app/Http/Controllers/Api/V1 e rotas em routes/api.php.
- **Arquivos:** `routes/api.php` (HEAD); `app/Http/Controllers/Api/V1/AuthController.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-02-17 10:00–10:03, Rafael Lima e Beatriz Nogueira: "a api mora no mesmo monolito, em routes/api.php".
  - `contexto/slack/arquitetura.md`, 2021-03-24 10:05, Beatriz Nogueira: em produção.
- **Motivo:** Needs Input: por que no mesmo projeto e não em outro serviço; o Slack só diz onde a API fica (2021-02-17 10:03). A necessidade de uma API vem do app, porque tudo era Blade (10:02).
- **Alternativas:** Needs Input: se um serviço separado foi considerado.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `routes/api.php` no HEAD.
- **3 Es:**
  - Estrutural: sim. Define onde fica a API.
  - Evidente: sim. Quem pensar em separar a API precisa do motivo, hoje Needs Input.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C30. Estilo REST para a API do paciente

- **Data:** 2021-02-17. Fonte: Slack #arquitetura (10:30).
- **Commits:**
  - `c1f87bc` (2021-03-09): GET /horarios.
  - `5d1b376` (2021-03-11): GET e POST /agendamentos com resource JSON.
  - `b267361` (2021-03-17): DELETE /agendamentos/{id}.
- **Arquivos:** `routes/api.php` (HEAD); `app/Http/Resources/AgendamentoResource.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-02-17 10:10 e 10:30, Beatriz Nogueira e Rafael Lima: "fechado: REST, /api/v1, Sanctum".
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: próximos passos: API GraphQL.
- **Motivo:** Needs Input: por que REST; a proposta foi aceita sem justificativa escrita.
- **Alternativas:** Needs Input: se GraphQL, previsto em `docs/ARQUITETURA.md`, foi comparado em 2021.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. Quatro rotas autenticadas em `routes/api.php` linhas 11–16.
- **3 Es:**
  - Estrutural: sim. Contrato público com o app.
  - Evidente: sim. O documento de arquitetura fala em GraphQL; quem ler os dois vai perguntar.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C31. Versão da API na URL (/api/v1)

- **Data:** 2021-02-17. Fonte: Slack #arquitetura (10:16).
- **Commits:**
  - `e75f608` (2021-03-04): Route::prefix(v1).
- **Arquivos:** `routes/api.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-02-17 10:10–10:16, Beatriz Nogueira, Marcos Teixeira e Rafael Lima: discussão.
  - `contexto/slack/arquitetura.md`, 2023-08-01 14:30, Beatriz Nogueira: "o app 3.0 continua usando /api/v1".
- **Motivo:** Não dá para forçar atualização do app; não se pode quebrar contrato. Na URL é mais fácil ver no log e rotear (Slack 2021-02-17 10:10–10:15).
- **Alternativas:** Versão no header (levantada por Marcos, 10:13; preterida por simplicidade).
- **Consequências registradas:** Não foi preciso criar v2 até 2023-08-01 (Slack).
- **Situação no HEAD:** vigente. `routes/api.php` linha 8.
- **3 Es:**
  - Estrutural: sim. Regra de evolução do contrato.
  - Evidente: sim. Quem mudar o contrato precisa saber por que a v1 tem de continuar viva.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C32. Autenticação da API com tokens opacos do Sanctum

- **Data:** 2021-02-17. Fonte: Slack #arquitetura (10:30).
- **Commits:**
  - `4381c6b` (2021-03-02): instala o Sanctum e a tabela personal_access_tokens.
  - `e75f608` (2021-03-04): emissão de token com nome do dispositivo; Paciente passa a ser autenticável.
  - `7e10085` (2021-04-20): senha do app definida no cadastro do paciente.
- **Arquivos:** `config/sanctum.php` (HEAD); `app/Models/Paciente.php` (HEAD); `app/Http/Controllers/Api/V1/AuthController.php` (HEAD); `database/migrations/2019_12_14_000001_create_personal_access_tokens_table.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-02-17 10:20–10:30, Beatriz Nogueira, Juliana Prado e Rafael Lima: JWT x Sanctum.
- **Motivo:** Token no banco, "revogar é apagar a linha"; pacote oficial do Laravel, "menos uma dependência de terceiro" (Slack 10:27–10:28).
- **Alternativas:** JWT com tymon/jwt-auth, difícil de revogar; com blacklist no cache ou token curto com refresh, "a gente reinventa sessão em cima de jwt" (Slack 10:20–10:27).
- **Consequências registradas:** Na unificação, os tokens não foram copiados e os pacientes precisariam entrar de novo (mensagem do comando em `f60eb60`).
- **Situação no HEAD:** vigente, versão ^3.3. `routes/api.php` linha 11 usa auth:sanctum.
- **3 Es:**
  - Estrutural: sim. Define a segurança da API.
  - Evidente: sim. Explica por que não há JWT.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C33. Clínica informada pelo app no login e no header X-Clinica

- **Data:** 2021-02-18. Fonte: Slack #arquitetura (15:20).
- **Commits:**
  - `4381c6b` (2021-03-02): tabela de tokens nas migrations por clínica.
  - `e75f608` (2021-03-04): login recebe clinica; middleware lê X-Clinica.
  - `827b1b7` (2022-06-28): reescreve como IdentificarTenantPorCabecalho.
  - `9356b12` (2022-07-12): remove o header.
- **Arquivos:** `app/Http/Middleware/DefinirSchemaTenant.php` (só no histórico; removido em `827b1b7`); `app/Http/Middleware/IdentificarTenantPorCabecalho.php` (só no histórico; removido em `9356b12`).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-02-18 15:12–15:20, Beatriz Nogueira e Rafael Lima: tokens "no schema da clínica".
- **Motivo:** Pedir a clínica no login: "o paciente loga antes de a gente saber a clínica" (Slack 2021-02-18 15:12). Guardar os tokens no schema da clínica e usar o header: Needs Input: o Slack só descreve a solução (15:20).
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** substituída por C59. O login ainda recebe clinica, mas não há X-Clinica no código do HEAD.
- **3 Es:**
  - Estrutural: sim. Faz parte do contrato da API e do isolamento.
  - Evidente: sim. Explica por que o login do app ainda pede a clínica e por que o header saiu.
  - Estável: sim. Vigorou de 2021 a julho de 2022.
- **Classificação:** ADR

### C34. Trava de concorrência ao marcar pelo app, com resposta 409

- **Data:** 2021-04-06. Fonte: commit `7be0a67`.
- **Commits:**
  - `7be0a67` (2021-04-06): transação com lockForUpdate no profissional; conflito passa de 422 para 409.
- **Arquivos:** `app/Http/Controllers/Api/V1/AgendamentoController.php` (HEAD).
- **Rastros:**
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: "Não deixamos dois agendamentos do mesmo profissional se sobreporem".
- **Motivo:** Needs Input: o caso que levou ao ajuste.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente na API (linhas 51–56). O painel verifica o conflito sem lockForUpdate.
- **3 Es:**
  - Estrutural: sim. Garante a regra de não sobreposição sob concorrência.
  - Evidente: sim. O painel não usa a mesma trava; quem mexer na agenda precisa saber por quê.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C35. Proxies confiáveis para uso atrás do balanceador

- **Data:** 2021-05-11. Fonte: commit `69b2887`.
- **Commits:**
  - `69b2887` (2021-05-11): $proxies = "*" em TrustProxies.
  - `40d1dc9` (2023-07-11): $proxies volta a ficar sem valor no upgrade.
- **Arquivos:** `app/Http/Middleware/TrustProxies.php` (HEAD).
- **Rastros:**
  - `git log`, 2021-05-11 16:00, Rafael Lima: só o commit.
- **Motivo:** Needs Input: por que confiar em qualquer proxy e por que o valor foi removido em `40d1dc9`; só há a mensagem do commit.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** removida. `app/Http/Middleware/TrustProxies.php` linha 15 declara $proxies sem valor desde `40d1dc9`.
- **3 Es:**
  - Estrutural: não. Ajuste operacional de configuração.
  - Evidente: sim. O valor foi posto e depois retirado; quem operar atrás do balanceador vai perguntar.
  - Estável: sim. Durou de maio de 2021 a julho de 2023.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C36. Log da aplicação em stderr

- **Data:** 2021-05-11. Fonte: commit `69b2887`.
- **Commits:**
  - `abd9fdd` (2019-08-20): canal stack para daily.
  - `69b2887` (2021-05-11): canal daily para stderr no .env.example.
- **Arquivos:** `.env.example` (HEAD); `config/logging.php` (HEAD).
- **Rastros:**
  - `git log`, 2019-08-20 e 2021-05-11, Rafael Lima: só os commits.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `.env.example` linha 7.
- **3 Es:**
  - Estrutural: não. Configuração de ambiente.
  - Evidente: não. Configuração de ambiente que se explica sozinha.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C37. Produção migrada da VPS para a AWS

- **Data:** 2021-06-07. Fonte: Slack #arquitetura, mensagem de 2021-06-07 09:35, que diz "terminou na sexta" sem escrever o dia; usada a data da mensagem. A data da decisão é Needs Input.
- **Commits:**
  - `69b2887` (2021-05-11): ajustes para balanceador (2021-05-11).
  - `cad4e26` (2021-06-08): remove os scripts da VPS.
- **Arquivos:** `scripts/deploy.sh` (só no histórico; removido em `cad4e26`); `scripts/supervisor/horalis-worker.conf` (só no histórico; removido em `cad4e26`); `scripts/crontab` (só no histórico; removido em `cad4e26`).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-06-07 09:35, Rafael Lima: "RDS, ElastiCache, aplicação e worker rodando lá".
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: contexto da infraestrutura.
  - `contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03 17:42, Paula Mendes: banco na AWS com criptografia de disco.
- **Motivo:** Needs Input: por que sair da VPS e por que AWS; o registro só informa a conclusão.
- **Alternativas:** Needs Input: outros provedores ou serviços avaliados.
- **Consequências registradas:** A VPS seria desligada no dia 30 (Slack 2021-06-07).
- **Situação no HEAD:** vigente segundo as fontes; o repositório não tem definição da infraestrutura da AWS.
- **3 Es:**
  - Estrutural: sim. Muda toda a infraestrutura de produção.
  - Evidente: sim. Mudou toda a base de produção; o motivo é Needs Input.
  - Estável: sim. Citada em 2021, 2022 e 2024.
- **Classificação:** ADR

### C38. Postgres gerenciado (RDS)

- **Data:** 2021-06-07. Fonte: Slack #arquitetura, mensagem de 2021-06-07 09:35, que diz "terminou na sexta" sem escrever o dia; usada a data da mensagem.
- **Commits:** nenhum; a mudança só aparece nas fontes escritas.
- **Arquivos:** nenhum no repositório.
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-06-07 09:35, Rafael Lima: RDS em uso.
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: "uma instância, com um schema por clínica".
  - `contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20 10h–12h15, redação de Marcos Teixeira: limite de conexões do RDS "já é uma preocupação".
  - `contexto/slack/arquitetura.md`, 2024-02-07 09:40, Thiago Fonseca: atualização do RDS.
- **Motivo:** Needs Input: por que banco gerenciado.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Limite de conexões pesou contra um banco por clínica (ata 2022). A conta caiu depois da unificação (Slack #geral 2023-10-17 15:04).
- **Situação no HEAD:** vigente segundo as fontes (último registro em 2024-02-07); sem arquivo que comprove no HEAD.
- **3 Es:**
  - Estrutural: sim. Define a operação do banco.
  - Evidente: sim. Condiciona conexões e migrations; o motivo é Needs Input.
  - Estável: sim. Citado de 2021 a 2024.
- **Classificação:** ADR

### C39. Redis gerenciado (ElastiCache)

- **Data:** 2021-06-07. Fonte: Slack #arquitetura, mensagem de 2021-06-07 09:35, que diz "terminou na sexta" sem escrever o dia; usada a data da mensagem.
- **Commits:** nenhum; a mudança só aparece nas fontes escritas.
- **Arquivos:** nenhum no repositório.
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-06-07 09:35, Rafael Lima: em uso.
  - `contexto/slack/arquitetura.md`, 2021-08-10 11:06, Rafael Lima: "que a gente já tem no ElastiCache".
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: fila e sessões.
- **Motivo:** Needs Input: por que Redis gerenciado.
- **Alternativas:** Needs Input: alternativas consideradas; a revisão do SQS prometida em 2020-02-12 não aparece.
- **Consequências registradas:** Reaproveitado para a sessão (C45).
- **Situação no HEAD:** vigente segundo as fontes; sem arquivo que comprove no HEAD.
- **3 Es:**
  - Estrutural: sim. Define a operação da fila, da sessão e do cache.
  - Evidente: sim. Fila, sessão e cache dependem dele; o motivo é Needs Input.
  - Estável: sim. Citado de 2021 a 2022.
- **Classificação:** ADR

### C40. Agendador em contêiner próprio

- **Data:** 2021-06-15. Fonte: commit `d93c79b`.
- **Commits:**
  - `d93c79b` (2021-06-15): serviço scheduler com schedule:work no compose.
- **Arquivos:** `docker-compose.yml` (HEAD).
- **Rastros:**
  - `git log`, 2021-06-15 14:50, Thiago Fonseca: só o commit.
- **Motivo:** Needs Input: motivo; o crontab da VPS tinha sido removido uma semana antes em `cad4e26`.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `docker-compose.yml` linhas 44–46.
- **3 Es:**
  - Estrutural: sim. Cria um processo próprio para tarefas agendadas.
  - Evidente: não. O papel do contêiner se explica pelo compose.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** LIMÍTROFE

### C41. Rota de verificação de saúde

- **Data:** 2021-06-22. Fonte: commit `3f8c39d`.
- **Commits:**
  - `3f8c39d` (2021-06-22): GET /health devolve status ok.
- **Arquivos:** `routes/web.php` (HEAD); `tests/Feature/HealthTest.php` (HEAD).
- **Rastros:**
  - `git log`, 2021-06-22 11:20, Thiago Fonseca: só o commit.
- **Motivo:** Needs Input: quem consome a rota.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `routes/web.php` linha 12.
- **3 Es:**
  - Estrutural: não. Uma rota sem dependências.
  - Evidente: não. Rota que se explica sozinha.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C42. Duas instâncias da aplicação atrás de um balanceador

- **Data:** 2021-08-10. Fonte: Slack #arquitetura, mensagem de 2021-08-10 09:12, que diz "subi ontem no fim do dia" sem escrever o dia; usada a data da mensagem.
- **Commits:**
  - `69b2887` (2021-05-11): preparação para balanceador.
- **Arquivos:** `app/Http/Middleware/TrustProxies.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-08-10 09:12–10:51, Thiago Fonseca e Rafael Lima: sobe a segunda instância e retira no mesmo dia.
  - `contexto/slack/arquitetura.md`, 2021-08-18 08:50, Thiago Fonseca: duas instâncias de volta.
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: "Duas instâncias da aplicação Laravel atrás de um balanceador".
- **Motivo:** Needs Input: por que uma segunda instância.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Anexos com 404 e sessões perdidas entre instâncias; levou a C43 e C45.
- **Situação no HEAD:** vigente segundo as fontes (último registro no postmortem de 2022); não verificável no HEAD.
- **3 Es:**
  - Estrutural: sim. Exige aplicação sem estado local.
  - Evidente: sim. Explica por que nada pode ficar no disco ou na memória de uma instância.
  - Estável: sim. Retirada em 2021-08-10 e retomada em 2021-08-18; ainda citada em 2022.
- **Classificação:** ADR

### C43. Anexos em armazenamento de objetos (S3)

- **Data:** 2021-08-10. Fonte: Slack #arquitetura (11:05).
- **Commits:**
  - `72295a3` (2021-08-10): driver S3 e variáveis AWS.
  - `1eec607` (2021-08-11): ArmazenamentoAnexos grava em tenants/{id}/agendamentos/{id}/uuid.
  - `220dd2e` (2021-08-12): comando anexos:migrar-para-s3.
  - `6ac7756` (2021-08-24): envia o ContentType.
  - `d7a7363` (2022-08-09): remove o comando já executado.
  - `d83fcc2` (2022-09-15): ajustes ao Flysystem 3.
- **Arquivos:** `app/Anexos/ArmazenamentoAnexos.php` (HEAD); `config/filesystems.php` (HEAD); `app/Console/Commands/MigrarAnexosParaS3.php` (só no histórico; removido em `d7a7363`).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-08-10 10:40–11:12, Marcos Teixeira, Juliana Prado, Thiago Fonseca e Rafael Lima: problema e decisão.
  - `contexto/slack/arquitetura.md`, 2021-08-18 08:50 e 2021-08-19 11:40, Thiago Fonseca e Juliana Prado: cerca de 41 mil arquivos copiados e locais apagados.
- **Motivo:** Sair do disco local: o upload caía em uma instância e o download na outra (Slack 2021-08-10 10:45). Usar S3: Needs Input: por que este serviço.
- **Alternativas:** Needs Input: alternativas ao S3; nenhuma é citada.
- **Consequências registradas:** Duas instâncias voltaram ao balanceador em 2021-08-18 (Slack).
- **Situação no HEAD:** vigente. `app/Anexos/ArmazenamentoAnexos.php`: DISCO = s3.
- **3 Es:**
  - Estrutural: sim. Tira os arquivos do servidor.
  - Evidente: sim. Explica por que anexo não fica no servidor.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C44. Download de anexo por URL temporária assinada

- **Data:** 2021-08-10. Fonte: Slack #arquitetura (11:05).
- **Commits:**
  - `1eec607` (2021-08-11): show redireciona para temporaryUrl com validade de 10 minutos.
- **Arquivos:** `app/Http/Controllers/AnexoController.php` (HEAD); `app/Anexos/ArmazenamentoAnexos.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-08-10 11:05, Rafael Lima: "expirando em poucos minutos. o arquivo nunca fica público".
  - `contexto/slack/arquitetura.md`, 2021-08-10 11:08, Thiago Fonseca: bloqueio de acesso público no bucket.
- **Motivo:** Needs Input: por que URL assinada em vez de manter o download pela aplicação; o Slack só descreve a regra ("expirando em poucos minutos. o arquivo nunca fica público", 2021-08-10 11:05).
- **Alternativas:** Needs Input: se manter o download passando pelo Laravel foi considerado.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. VALIDADE_MINUTOS = 10.
- **3 Es:**
  - Estrutural: sim. Define o modelo de acesso a dado de saúde.
  - Evidente: sim. Quem mexer no download precisa saber por que o arquivo não passa pela aplicação.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C45. Sessão do painel no Redis

- **Data:** 2021-08-10. Fonte: Slack #arquitetura (11:06); commit em 2021-08-17.
- **Commits:**
  - `4e96d46` (2021-08-17): SESSION_DRIVER e default de file para redis.
- **Arquivos:** `config/session.php` (HEAD); `.env.example` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-08-10 10:46–11:13, Thiago Fonseca, Juliana Prado e Rafael Lima: sessão em arquivo perdida entre instâncias.
  - `contexto/slack/arquitetura.md`, 2021-08-18 08:50, Thiago Fonseca: "sessão no redis".
- **Motivo:** Trocar de instância fazia perder a sessão; o Redis já existia no ElastiCache (Slack 10:47 e 11:06).
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Sessões compartilhadas entre as duas instâncias (Slack 2021-08-18).
- **Situação no HEAD:** vigente. `config/session.php` linha 21.
- **3 Es:**
  - Estrutural: sim. Remove estado local da aplicação.
  - Evidente: sim. Explica por que a sessão não pode voltar a arquivo.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C46. Emulador de S3 no ambiente de desenvolvimento

- **Data:** 2021-08-10. Fonte: Slack #arquitetura (11:12) e commit `72295a3`.
- **Commits:**
  - `72295a3` (2021-08-10): serviços minio e mc no compose.
  - `23ac85a` (2025-07-08): troca por adobe/s3mock e porta 9090.
- **Arquivos:** `docker-compose.yml` (HEAD); `.env.example` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2021-08-10 11:12, Thiago Fonseca: "minio no compose de dev".
- **Motivo:** Needs Input: por que usar um emulador e por que trocar o MinIO em 2025; o Slack só anuncia "minio no compose de dev" (2021-08-10 11:12).
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** alterada. `docker-compose.yml` linha 72 usa adobe/s3mock:4.7.0.
- **3 Es:**
  - Estrutural: não. Só afeta o ambiente local.
  - Evidente: não. Ferramenta de ambiente local.
  - Estável: sim. O MinIO durou de 2021 a 2025 e o papel de emulador continua.
- **Classificação:** NÃO ADR (ambiente de desenvolvimento ou teste)

### C47. Cache da aplicação no Redis

- **Data:** 2021-08-17. Fonte: commit `4e96d46`.
- **Commits:**
  - `4e96d46` (2021-08-17): CACHE_DRIVER e default de file para redis, no mesmo commit das sessões.
- **Arquivos:** `config/cache.php` (HEAD); `.env.example` (HEAD).
- **Rastros:**
  - `git log`, 2021-08-17 14:20, Thiago Fonseca: a mensagem do commit só fala em sessões.
- **Motivo:** Needs Input: motivo; o Slack só combinou a sessão.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes; a trava de C19 usa o cache.
- **Situação no HEAD:** vigente. `config/cache.php` linha 18.
- **3 Es:**
  - Estrutural: sim. Muda onde ficam as travas e o cache.
  - Evidente: sim. As travas de lembrete dependem desse cache, e nada escrito explica a troca.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C48. Mudança no formato do agendamento na v1

- **Data:** 2021-10-05. Fonte: commit `5da94bb`.
- **Commits:**
  - `5da94bb` (2021-10-05): troca profissional_id e servico_id por objetos profissional e servico na mesma v1.
  - `1cd87ff` (2021-07-13): paginação de 20 itens na lista.
- **Arquivos:** `app/Http/Resources/AgendamentoResource.php` (HEAD).
- **Rastros:**
  - `git log`, 2021-10-05 11:40, Beatriz Nogueira: só o commit.
- **Motivo:** Needs Input: motivo e efeito em versões antigas do app.
- **Alternativas:** Needs Input: se uma v2 foi considerada.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. O resource não devolve profissional_id nem servico_id na raiz.
- **3 Es:**
  - Estrutural: sim. Altera um contrato público.
  - Evidente: sim. Contraria a regra de não quebrar a v1; quem mantiver a API vai perguntar.
  - Estável: sim. Vigente desde 2021.
- **Classificação:** ADR

### C49. Versão do Postgres no ambiente de desenvolvimento

- **Data:** 2022-01-18. Fonte: commit `ea99585`.
- **Commits:**
  - `ea99585` (2022-01-18): postgres 11 para 13.
  - `3962b4f` (2023-04-11): 13 para 15.
  - `c83bd4a` (2024-05-14): 15 para 16.
- **Arquivos:** `docker-compose.yml` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2024-02-07 09:40, Thiago Fonseca: atualização do RDS agendada, sem dizer a versão.
- **Motivo:** Needs Input: motivo e relação com a versão do RDS.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente na última versão: postgres:16.15-alpine em `docker-compose.yml` linha 49.
- **3 Es:**
  - Estrutural: não. Só versão do contêiner local.
  - Evidente: não. Atualização de versão no ambiente local.
  - Estável: sim. Cada versão durou mais de um ano.
- **Classificação:** NÃO ADR (upgrade de manutenção)

### C50. Validação dos dígitos do CPF no cadastro

- **Data:** 2022-02-15. Fonte: commit `3c1ddda`.
- **Commits:**
  - `3c1ddda` (2022-02-15): regra Cpf no cadastro de paciente.
- **Arquivos:** `app/Rules/Cpf.php` (HEAD); `app/Http/Controllers/PacienteController.php` (HEAD).
- **Rastros:**
  - `git log`, 2022-02-15 11:10, Marcos Teixeira: só o commit.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `app/Http/Controllers/PacienteController.php` linha 47.
- **3 Es:**
  - Estrutural: não. Validação de um campo.
  - Evidente: não. A regra se explica pelo próprio código.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C51. Convênio como texto livre no agendamento

- **Data:** 2022-04-11. Fonte: commit `bc6e413`.
- **Commits:**
  - `bc6e413` (2022-04-11): coluna convenio(100) com índice, campo no painel e na API.
- **Arquivos:** `database/migrations/2022_04_11_162000_add_convenio_to_agendamentos_table.php` (HEAD); `app/Models/Agendamento.php` (HEAD).
- **Rastros:**
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: "release 2.14 (campo de convênio no agendamento)".
  - `contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02 14h–16h10, redação de Juliana Prado: integração com convênios fora do MVP.
- **Motivo:** Needs Input: motivo do formato em texto.
- **Alternativas:** Needs Input: se uma tabela de convênios foi considerada.
- **Consequências registradas:** A migration em 380 schemas causou o incidente de 2022-04-12 (postmortem).
- **Situação no HEAD:** vigente. `app/Models/Agendamento.php` linha 44.
- **3 Es:**
  - Estrutural: não. Um campo em tabela existente.
  - Evidente: sim. Quem fizer relatórios por convênio vai perguntar por que é texto livre.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C52. Deploy fora do horário comercial

- **Data:** 2022-04-14. Fonte: postmortem.
- **Commits:**
  - `a3612e0` (2022-04-14): registra as ações no postmortem.
- **Arquivos:** `docs/postmortems/2022-04-12-deploy-travado.md` (HEAD).
- **Rastros:**
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: ações: janela fora do horário comercial; migrations grandes só depois das 20h.
  - `contexto/slack/arquitetura.md`, 2020-02-14 15:31 e 2021-08-13 15:20, Rafael Lima, Marcos Teixeira e Thiago Fonseca: costume de não publicar às sextas.
- **Motivo:** O incidente ocorreu às 10h de uma terça, "horário de pico de uso pela recepção" (postmortem).
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** A regra das 20h valia até concluir a avaliação do multi-tenancy (postmortem).
- **Situação no HEAD:** não verificável no HEAD: regra de processo, sem código.
- **3 Es:**
  - Estrutural: não. Regra de processo, não do sistema.
  - Evidente: sim. Explica a restrição de horário.
  - Estável: não. A regra das 20h valia só até concluir a avaliação do multi-tenancy; a duração do resto não está registrada.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C53. Criptografia de CPF e notas clínicas em nível de campo

- **Data:** 2022-05-04. Fonte: e-mail de Rafael Lima (09:15), que aceita a orientação de 2022-05-03.
- **Commits:**
  - `1be1d22` (2022-05-10): cast encrypted em cpf e notas_clinicas; cpf passa a text.
  - `1896d92` (2022-05-17): comando pacientes:criptografar para dados existentes.
  - `0b019de` (2022-05-24): testes.
- **Arquivos:** `app/Models/Paciente.php` (HEAD); `app/Models/Agendamento.php` (HEAD); `app/Console/Commands/CriptografarDadosPacientes.php` (HEAD); `database/migrations/2022_05_10_142000_altera_cpf_para_text_em_pacientes.php` (HEAD).
- **Rastros:**
  - `contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03 17:42, Paula Mendes: itens 1, 2 e 4.
  - `contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-04 09:15, Rafael Lima: "antes de qualquer unificação".
  - `contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20 10h–12h15, redação de Marcos Teixeira: condição para a migração.
- **Motivo:** Com os dados unificados, quem acessa o banco ou uma consulta mal escrita veria dado de outra clínica em texto claro (e-mail da DPO).
- **Alternativas:** Só a criptografia em repouso do banco gerenciado: "não basta" (e-mail). Unificar e criptografar depois: não recomendado (e-mail).
- **Consequências registradas:** CPF criptografado não pode ser pesquisado diretamente, o que levou a C54 (e-mail).
- **Situação no HEAD:** vigente. `app/Models/Paciente.php` linha 36 e `app/Models/Agendamento.php` linha 52.
- **3 Es:**
  - Estrutural: sim. Muda como dado sensível é gravado.
  - Evidente: sim. Explica por que a coluna é ilegível no banco e por que não basta a criptografia de disco.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** ADR

### C54. Busca por CPF com hash com chave (HMAC-SHA256)

- **Data:** 2022-05-04. Fonte: e-mail de Rafael Lima (09:15); algoritmo na ata de 2022-05-20.
- **Commits:**
  - `98ff77d` (2022-05-12): classe HashCpf, coluna cpf_hash com índice, chave CPF_HASH_KEY e rota de busca.
- **Arquivos:** `app/Criptografia/HashCpf.php` (HEAD); `config/app.php` (HEAD); `database/migrations/2022_05_12_110000_add_cpf_hash_to_pacientes_table.php` (HEAD).
- **Rastros:**
  - `contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03 17:42, Paula Mendes: item 3.
  - `contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20 10h–12h15, redação de Marcos Teixeira: "HMAC-SHA256 com chave própria".
- **Motivo:** A recepção busca por CPF o tempo todo e o valor criptografado não pode ser pesquisado (e-mail).
- **Alternativas:** Needs Input: outras formas de busca avaliadas.
- **Consequências registradas:** A chave deve ficar separada do banco (e-mail).
- **Situação no HEAD:** vigente. `app/Criptografia/HashCpf.php` usa hash_hmac sha256.
- **3 Es:**
  - Estrutural: sim. Cria um índice de busca e uma chave a gerir.
  - Evidente: sim. Explica a coluna extra e a chave separada.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** ADR

### C55. Schema único com tenant_id e escopo global na aplicação

- **Data:** 2022-05-20. Fonte: ata da reunião de multi-tenancy.
- **Commits:**
  - `396964c` (2022-06-07): trait BelongsToTenant, TenantScope e TenantContext em oito models.
  - `e75b0d0` (2022-06-08): middleware IdentificarTenant no painel.
  - `08fab1a` (2022-06-09): migrations voltam à pasta comum e sete tabelas ganham tenant_id.
  - `f61f605` (2022-06-21): testes de isolamento.
  - `827b1b7` (2022-06-28): remove o schema por clínica.
- **Arquivos:** `app/Tenancy/BelongsToTenant.php` (HEAD); `app/Tenancy/TenantScope.php` (HEAD); `app/Tenancy/TenantContext.php` (HEAD); `app/Http/Middleware/IdentificarTenant.php` (HEAD); `database/migrations/2022_06_09_162000_add_tenant_id_to_tabelas_da_clinica.php` (HEAD); `tests/Feature/Tenancy/IsolamentoEntreClinicasTest.php` (HEAD).
- **Rastros:**
  - `docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14, Thiago Fonseca: ação de avaliar o multi-tenancy.
  - `contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03 17:42, Paula Mendes: condições.
  - `contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20 10h–12h15, redação de Marcos Teixeira: opção (d) escolhida.
  - `contexto/slack/arquitetura.md`, 2022-06-27 09:10, Thiago Fonseca: "janela de sábado concluída".
- **Motivo:** A migration roda uma vez só, qualquer que seja o número de clínicas, e o deploy deixa de ter estado misto. A ata diz que economia "não foi motivo da escolha".
- **Alternativas:** (a) Schemas com migration em paralelo: só reduz o tempo, e o estado misto continua. (b) Um banco por clínica: piora a migração e as conexões. (c) RLS do Postgres: conflita com o pool de conexões e o time não domina (ata).
- **Consequências registradas:** Riscos aceitos: consulta fora do escopo pode trazer dado de outra clínica; a separação física acaba (ata). A reescrita trouxe o erro de fuso (C62). A conta do RDS caiu (Slack #geral 2023-10-17 15:04).
- **Situação no HEAD:** vigente. A trait é usada em nove models; `lista_espera` já nasceu com tenant_id em `7af58ab`.
- **3 Es:**
  - Estrutural: sim. Redefine o isolamento e o modelo de dados.
  - Evidente: sim. É a base do isolamento atual, com três alternativas descartadas.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** ADR

### C56. Unificação dos dados em uma única janela

- **Data:** 2022-05-20. Fonte: ata (responsáveis e prazos). A execução foi relatada em 2022-06-27 09:10 como "janela de sábado concluída", sem o dia escrito.
- **Commits:**
  - `f60eb60` (2022-06-14): comando tenancy:unificar-schemas copia tabelas e remapeia ids em uma transação por clínica.
  - `d7a7363` (2022-08-09): remove o comando.
- **Arquivos:** `app/Console/Commands/UnificarSchemas.php` (só no histórico; removido em `d7a7363`).
- **Rastros:**
  - `contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20 10h–12h15, redação de Marcos Teixeira: comando único, ensaio e janela de sábado.
  - `contexto/slack/arquitetura.md`, 2022-06-27 09:10–09:12, Thiago Fonseca e Rafael Lima: "contagens batendo em todas as tabelas".
- **Motivo:** Needs Input: por que copiar tudo de uma vez; a ata só descreve a janela ("sábado, fora do horário comercial").
- **Alternativas:** Needs Input: se migração gradual por clínica foi avaliada.
- **Consequências registradas:** Tokens do app não copiados (mensagem do comando em `f60eb60`).
- **Situação no HEAD:** removida: comando apagado em `d7a7363`, depois de executado.
- **3 Es:**
  - Estrutural: não. Operação única, sem efeito permanente próprio.
  - Evidente: sim. O contexto ajuda a entender os dados antigos.
  - Estável: não. Executada uma vez.
- **Classificação:** NÃO ADR (operação única)

### C57. CPF obrigatório no cadastro de paciente

- **Data:** 2022-06-28. Fonte: commit `827b1b7`.
- **Commits:**
  - `827b1b7` (2022-06-28): cpf passa de nullable a required na validação.
- **Arquivos:** `app/Http/Controllers/PacienteController.php` (HEAD).
- **Rastros:**
  - `git log`, 2022-06-28 11:30, Rafael Lima: a mensagem do commit não cita a mudança.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente no cadastro (linha 47).
- **3 Es:**
  - Estrutural: não. Regra de validação do cadastro.
  - Evidente: não. Regra de cadastro simples.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C58. CPF único por clínica

- **Data:** 2022-06-28. Fonte: commit `827b1b7`.
- **Commits:**
  - `827b1b7` (2022-06-28): o cadastro recusa cpf_hash já existente.
- **Arquivos:** `app/Http/Controllers/PacienteController.php` (HEAD).
- **Rastros:**
  - `git log`, 2022-06-28 11:30, Rafael Lima: a mensagem do commit não cita a mudança.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: se uma restrição única no banco foi considerada.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente no cadastro (linha 55). Não há restrição única de cpf_hash nas migrations.
- **3 Es:**
  - Estrutural: não. Regra de validação do cadastro.
  - Evidente: sim. A regra só existe na aplicação; quem importar dados vai perguntar.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C59. Clínica da API identificada pelo dono do token

- **Data:** 2022-07-12. Fonte: commit `9356b12`; já prevista na ata de 2022-05-20.
- **Commits:**
  - `9356b12` (2022-07-12): remove IdentificarTenantPorCabecalho; ordem passa a ser auth:sanctum e depois tenant.
- **Arquivos:** `app/Http/Middleware/IdentificarTenant.php` (HEAD); `routes/api.php` (HEAD).
- **Rastros:**
  - `contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20 10h–12h15, redação de Marcos Teixeira: "identifica a clínica do usuário logado (ou do token, na API)".
- **Motivo:** Needs Input: por que identificar pelo token e o que levou à correção depois de `827b1b7`; a ata só descreve o middleware.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `routes/api.php` linha 11.
- **3 Es:**
  - Estrutural: sim. Faz parte do isolamento da API.
  - Evidente: sim. Define de onde a API tira a clínica e por que o header não vale mais.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** ADR

### C60. Upgrade para Laravel 9 e PHP 8.1

- **Data:** 2022-09-13. Fonte: commit `9cae2ef`.
- **Commits:**
  - `9cae2ef` (2022-09-13): framework ^9.19, imagem php:8.1-fpm e Flysystem 3.
  - `d83fcc2` (2022-09-15): ajusta anexos ao Flysystem 3.
- **Arquivos:** `composer.json` (HEAD); `docker/Dockerfile` (HEAD).
- **Rastros:**
  - `git log`, 2022-09-13 15:10, Rafael Lima; 2022-09-15 11:00, Thiago Fonseca: só os commits.
- **Motivo:** Needs Input: motivo e momento do upgrade.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** substituída por C67.
- **3 Es:**
  - Estrutural: não. Mantém a stack; troca a versão.
  - Evidente: não. Atualização de versão, sem escolha de desenho a explicar.
  - Estável: sim. Durou até 2023-07-11.
- **Classificação:** NÃO ADR (upgrade de manutenção)

### C61. Evento interno para mudança de status do agendamento

- **Data:** 2022-10-04. Fonte: commit `8aad4ed`.
- **Commits:**
  - `8aad4ed` (2022-10-04): AgendamentoStatusAlterado e método alterarStatus.
  - `9c5c3ab` (2022-10-06): listener que grava a mudança no log.
  - `3f24942` (2023-11-14): segundo listener, para a lista de espera.
- **Arquivos:** `app/Events/AgendamentoStatusAlterado.php` (HEAD); `app/Listeners/RegistrarMudancaDeStatus.php` (HEAD); `app/Providers/EventServiceProvider.php` (HEAD).
- **Rastros:**
  - `git log`, 2022-10-04 14:30 e 2022-10-06 10:50, Marcos Teixeira: só os commits.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `app/Models/Agendamento.php` linha 86.
- **3 Es:**
  - Estrutural: sim. Desacopla reações à mudança de status.
  - Evidente: sim. Quem adicionar uma reação à mudança de status precisa saber por que há um evento.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** ADR

### C62. Janela de lembretes calculada em PHP no fuso da clínica

- **Data:** 2022-11-08. Fonte: Slack #geral (21:12–23:41).
- **Commits:**
  - `827b1b7` (2022-06-28): troca a consulta por now() do Postgres e remove o teste do comando.
  - `81c9949` (2022-11-08): volta a percorrer clínicas e usa now() no fuso de cada uma, com testes.
- **Arquivos:** `app/Console/Commands/EnfileirarLembretes.php` (HEAD); `tests/Feature/Lembretes/EnfileirarLembretesTest.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2022-11-08 21:12–23:43, Helena Duarte, Juliana Prado, Marcos Teixeira e Rafael Lima: relato, causa e hotfix.
  - `contexto/slack/geral.md`, 2022-11-09 09:25, Juliana Prado: sem lembrete adiantado.
- **Motivo:** now() do Postgres roda em UTC e o agendamento está no horário de Brasília (Slack 21:53).
- **Alternativas:** Needs Input: outras correções avaliadas.
- **Consequências registradas:** Lembretes já na fila foram reenfileirados (Slack 23:42).
- **Situação no HEAD:** vigente. `app/Console/Commands/EnfileirarLembretes.php` linhas 22–29.
- **3 Es:**
  - Estrutural: não. Hotfix de uma consulta.
  - Evidente: sim. O defeito pode voltar se a consulta usar now() do banco.
  - Estável: sim. Vigente desde 2022.
- **Classificação:** NÃO ADR (hotfix)

### C63. Laravel Pint como formatador

- **Data:** 2023-01-10. Fonte: Slack #geral (10:00).
- **Commits:**
  - `d179407` (2023-01-10): remove php-cs-fixer e cria pint.json.
  - `97ab0bf` (2023-01-10): formata 120 arquivos.
- **Arquivos:** `pint.json` (HEAD); `composer.json` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-01-10 10:00–11:20, Marcos Teixeira: troca e aviso de rebase.
  - `contexto/slack/geral.md`, 2023-01-11 09:30–09:41, Thiago Fonseca e Beatriz Nogueira: rebase feito.
- **Motivo:** Needs Input: por que trocar; o Slack só descreve a ferramenta como "o formatador oficial do laravel" (2023-01-10 10:00).
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Conflitos em 3 arquivos no rebase de Beatriz (Slack 2023-01-11).
- **Situação no HEAD:** vigente. `pint.json` com preset laravel.
- **3 Es:**
  - Estrutural: não. Só afeta a formatação.
  - Evidente: não. Ferramenta de estilo; o código não depende do motivo.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** NÃO ADR (formatador)

### C64. Redis 7 no ambiente de desenvolvimento

- **Data:** 2023-04-11. Fonte: commit `3962b4f`.
- **Commits:**
  - `3962b4f` (2023-04-11): redis 5 para 7, no mesmo commit do Postgres 15.
- **Arquivos:** `docker-compose.yml` (HEAD).
- **Rastros:**
  - `git log`, 2023-04-11 15:30, Thiago Fonseca: só o commit.
- **Motivo:** Needs Input: motivo e relação com o ElastiCache.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente: redis:7.2.16-alpine em `docker-compose.yml` linha 64.
- **3 Es:**
  - Estrutural: não. Só versão do contêiner local.
  - Evidente: não. Atualização de versão no ambiente local.
  - Estável: sim. Mesma versão principal até o HEAD.
- **Classificação:** NÃO ADR (upgrade de manutenção)

### C65. Teste de busca de pacientes com Scout e Meilisearch

- **Data:** 2023-05-09. Fonte: Slack #geral (11:01–11:12); reversão em 2023-06-06.
- **Commits:**
  - `a08461f` (2023-05-16): Scout e cliente Meilisearch; Paciente indexável.
  - `0494bd3` (2023-05-16): serviço meilisearch no compose.
  - `8629f57` (2023-05-18): busca do painel usa o Scout.
  - `a9de541` (2023-06-06): reverte `8629f57`.
  - `307e564` (2023-06-06): reverte 0494bd3.
  - `c99efbb` (2023-06-06): reverte a08461f.
- **Arquivos:** `config/scout.php` (só no histórico; removido em `c99efbb`); `app/Http/Controllers/PacienteController.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-05-09 11:00–11:12, Marcos Teixeira, Thiago Fonseca, Helena Duarte e Rafael Lima: "é teste. duas semanas e a gente decide".
  - `contexto/slack/geral.md`, 2023-05-24 10:00–10:05, Juliana Prado e Thiago Fonseca: índice desatualizado.
  - `contexto/slack/geral.md`, 2023-06-06 10:30–10:35, Marcos Teixeira, Thiago Fonseca e Rafael Lima: resultado e reversão.
- **Motivo:** Testar: a busca não achava nome com erro ou sem acento (2023-05-09). Reverter: "mais um serviço pra manter" e diferença pequena no volume atual (2023-06-06 10:31).
- **Alternativas:** Manter a busca no banco, que "dá conta", e melhorar o filtro por nome se precisar (Slack 2023-06-06 10:32).
- **Consequências registradas:** Atualizações perdidas quando o serviço reiniciou (Slack 2023-05-24).
- **Situação no HEAD:** removida. A busca voltou a ILIKE no banco (`app/Http/Controllers/PacienteController.php` linha 18); não há Scout em `composer.json`.
- **3 Es:**
  - Estrutural: sim. Acrescentaria um serviço de busca.
  - Evidente: sim. Evita repetir o teste sem saber por que foi desfeito.
  - Estável: não. Prova de conceito desfeita em três semanas.
- **Classificação:** NÃO ADR (prova de conceito)

### C66. composer.lock versionado

- **Data:** 2023-07-05. Fonte: Slack #arquitetura (2023-07-05 10:05); commit em 2023-07-11.
- **Commits:**
  - `40d1dc9` (2023-07-11): tira composer.lock do .gitignore e adiciona o arquivo.
- **Arquivos:** `composer.lock` (HEAD); `.gitignore` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2023-07-05 10:05, Rafael Lima: "o composer.lock vai passar a ser versionado".
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `composer.lock` existe no HEAD.
- **3 Es:**
  - Estrutural: não. Prática de gestão de dependências.
  - Evidente: não. Prática que se explica sozinha.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** NÃO ADR (gestão de dependências)

### C67. Upgrade para Laravel 10 e PHP 8.2

- **Data:** 2023-07-11. Fonte: commit `40d1dc9`; em staging desde 2023-07-05 (Slack).
- **Commits:**
  - `40d1dc9` (2023-07-11): framework ^10.10, imagem php:8.2-fpm-bookworm, Sanctum ^3.3.
  - `9e96e89` (2023-07-13): tipos de retorno em 25 arquivos.
- **Arquivos:** `composer.json` (HEAD); `docker/Dockerfile` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2023-07-05 10:00–10:05, Rafael Lima e Beatriz Nogueira: staging; API sem mudança externa.
- **Motivo:** Needs Input: motivo e momento do upgrade.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** A API não mudou para fora (Slack 2023-07-05 10:04–10:05).
- **Situação no HEAD:** vigente. `composer.json` linha 9.
- **3 Es:**
  - Estrutural: não. Mantém a stack; troca a versão.
  - Evidente: não. Atualização de versão, sem escolha de desenho a explicar.
  - Estável: sim. Versão do HEAD.
- **Classificação:** NÃO ADR (upgrade de manutenção)

### C68. Código incluído na imagem do contêiner

- **Data:** 2023-07-11. Fonte: commit `40d1dc9`.
- **Commits:**
  - `40d1dc9` (2023-07-11): Dockerfile passa a copiar o código e instalar dependências; compose usa a imagem horalis-app:dev em vez de montar a pasta; processo roda como www-data.
- **Arquivos:** `docker/Dockerfile` (HEAD); `docker-compose.yml` (HEAD); `.dockerignore` (HEAD).
- **Rastros:**
  - `git log`, 2023-07-11 14:00, Rafael Lima: a mensagem do commit só fala do upgrade.
- **Motivo:** Needs Input: motivo e se a imagem é usada em produção.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `docker/Dockerfile` linhas 15–23.
- **3 Es:**
  - Estrutural: sim. Muda o artefato de execução.
  - Evidente: sim. Mudou o artefato que roda, sem registro fora do diff; o motivo é Needs Input.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** ADR

### C69. Lista de espera por clínica

- **Data:** 2023-08-08. Fonte: commit `7af58ab`.
- **Commits:**
  - `7af58ab` (2023-08-08): tabela lista_espera e model.
  - `9a2bd0e` (2023-08-10): tela de consulta no painel.
  - `92c28b7` (2023-10-17): ordena por data de entrada.
  - `3f24942` (2023-11-14): listener preenche avisado_em e grava no log quando um agendamento é cancelado.
- **Arquivos:** `app/Models/ListaEspera.php` (HEAD); `app/Listeners/AvisarListaEspera.php` (HEAD); `app/Http/Controllers/ListaEsperaController.php` (HEAD); `database/migrations/2023_08_08_152000_create_lista_espera_table.php` (HEAD).
- **Rastros:**
  - `git log`, 2023-08-08 a 2023-11-14, Juliana Prado: só os commits.
- **Motivo:** Needs Input: motivo e como as entradas são criadas em produção.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. Há rota só de consulta em `routes/web.php` linha 39.
- **3 Es:**
  - Estrutural: não. Funcionalidade nova sobre a estrutura existente.
  - Evidente: não. Funcionalidade que se explica pela tela e pelo modelo.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C72. Integração direta com a Cloud API da Meta

- **Data:** 2023-09-05. Fonte: commit `174d1ba`; a conversa do Slack #geral de 2023-09-12 (10:20–10:25) explica a escolha depois de feita.
- **Commits:**
  - `174d1ba` (2023-09-05): POST em graph.facebook.com com template.
- **Arquivos:** `app/Lembretes/Canais/WhatsAppCloud.php` (HEAD); `config/lembretes.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-09-12 10:20–10:27, Thiago Fonseca, Juliana Prado e Rafael Lima: BSP x Cloud API.
- **Motivo:** BSPs cobram por cima do preço da Meta e seriam "mais um intermediário guardando dado de paciente"; a integração direta ficou simples (Slack 10:24–10:25).
- **Alternativas:** Dois BSPs olhados, sem nome (Slack 10:24).
- **Consequências registradas:** Exige template aprovado no gerenciador da Meta (Slack 10:25).
- **Situação no HEAD:** vigente. `app/Lembretes/Canais/WhatsAppCloud.php`.
- **3 Es:**
  - Estrutural: sim. Dependência de fornecedor e fluxo de dado de paciente.
  - Evidente: sim. Explica por que não há BSP.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** ADR

### C73. Aceite do paciente para receber WhatsApp

- **Data:** 2023-09-06. Fonte: commit `e1dc55f`; a regra foi anunciada no Slack #geral em 2023-09-12 (10:01).
- **Commits:**
  - `e1dc55f` (2023-09-06): coluna aceita_whatsapp, padrão false, e campo no cadastro.
  - `16d93d2` (2023-09-12): WhatsAppCloud::aceita consulta o campo.
- **Arquivos:** `database/migrations/2023_09_06_104000_add_aceita_whatsapp_to_pacientes_table.php` (HEAD); `app/Models/Paciente.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-09-12 10:01 e 10:09, Rafael Lima e Beatriz Nogueira: regra e cadastro no painel.
- **Motivo:** Needs Input: por que exigir aceite; o Slack só descreve a regra.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Sem aceite, sai SMS (Slack 10:01).
- **Situação no HEAD:** vigente. `app/Lembretes/Canais/WhatsAppCloud.php` linha 21.
- **3 Es:**
  - Estrutural: sim. Decide se o dado do paciente vai para a Meta e muda o caminho da cadeia de canais.
  - Evidente: sim. Quem mexer no envio precisa saber por que o aceite é exigido; o motivo é Needs Input.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** ADR

### C70. WhatsApp como canal principal de lembretes

- **Data:** 2023-09-12. Fonte: Slack #geral (10:00).
- **Commits:**
  - `174d1ba` (2023-09-05): classe WhatsAppCloud.
  - `16d93d2` (2023-09-12): canais = whatsapp, sms.
- **Arquivos:** `app/Lembretes/Canais/WhatsAppCloud.php` (HEAD); `config/lembretes.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-09-12 10:00–10:18, Rafael Lima, Helena Duarte, Marcos Teixeira e Thiago Fonseca: anúncio e motivo.
  - `contexto/slack/arquitetura.md`, 2020-03-10 10:22, Helena Duarte: "um dia vai ter WhatsApp, deixa preparado".
- **Motivo:** No piloto (40 clínicas, julho e agosto), as faltas caíram de 18% para 11%; o SMS é caro por mensagem e menos lido (Slack 10:02 e 10:18).
- **Alternativas:** Ficar só no SMS (Slack 10:15–10:18).
- **Consequências registradas:** "quase não mexemos no job" (Slack 10:05).
- **Situação no HEAD:** vigente. `config/lembretes.php` linha 7.
- **3 Es:**
  - Estrutural: sim. Muda o canal principal e acrescenta um fornecedor.
  - Evidente: sim. Explica o canal principal e a dependência da Meta.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** ADR

### C71. SMS como fallback do WhatsApp

- **Data:** 2023-09-12. Fonte: Slack #geral (10:00–10:01).
- **Commits:**
  - `16d93d2` (2023-09-12): CanalComFallback tenta os canais em ordem; FabricaDeCanais monta a cadeia.
  - `0e38e8f` (2023-09-19): testes.
- **Arquivos:** `app/Lembretes/CanalComFallback.php` (HEAD); `app/Lembretes/FabricaDeCanais.php` (HEAD); `app/Lembretes/FalhaNoEnvioDoLembrete.php` (HEAD).
- **Rastros:**
  - `contexto/slack/geral.md`, 2023-09-12 10:01 e 10:05, Rafael Lima e Marcos Teixeira: "sem aceite, ou se a mensagem falhar, sai SMS".
- **Motivo:** Needs Input: por que manter o SMS como segundo canal; o Slack só descreve a regra ("sem aceite, ou se a mensagem falhar, sai SMS como antes", 2023-09-12 10:01).
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `app/Lembretes/CanalComFallback.php` linhas 32–60.
- **3 Es:**
  - Estrutural: sim. Cria uma cadeia de canais.
  - Evidente: sim. Explica por que existem dois canais e em que ordem.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** ADR

### C74. Remoção do canal de e-mail dos lembretes

- **Data:** 2023-12-05. Fonte: commit `5b4aca3`.
- **Commits:**
  - `16d93d2` (2023-09-12): a fábrica de canais não inclui e-mail.
  - `5b4aca3` (2023-12-05): apaga EmailCanal.
- **Arquivos:** `app/Lembretes/Canais/EmailCanal.php` (só no histórico; removido em `5b4aca3`).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2020-03-10 10:14–10:15, Helena Duarte e Rafael Lima: em 2020, o e-mail "não resolve as faltas".
- **Motivo:** Needs Input: motivo da remoção em 2023; o registro de 2020 explica a troca de canal, não a remoção.
- **Alternativas:** Needs Input: se manter como terceiro canal foi considerado.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente: não há classe de e-mail em `app/Lembretes/Canais/`.
- **3 Es:**
  - Estrutural: sim. Retira um canal externo.
  - Evidente: sim. Alguém pode querer o e-mail de volta e precisa saber por que saiu.
  - Estável: sim. Vigente desde 2023.
- **Classificação:** ADR

### C75. Reagendamento pelo app na mesma rota de criação

- **Data:** 2024-01-16. Fonte: commit `09c6423`.
- **Commits:**
  - `09c6423` (2024-01-16): campo reagendar_de no POST; cancela o anterior na mesma transação.
  - `6cffc93` (2024-04-09): teste.
- **Arquivos:** `app/Http/Controllers/Api/V1/AgendamentoController.php` (HEAD).
- **Rastros:**
  - `git log`, 2024-01-16 10:20, Beatriz Nogueira: só os commits.
- **Motivo:** Needs Input: motivo do formato.
- **Alternativas:** Needs Input: se uma rota própria foi considerada.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente (linhas 40–75).
- **3 Es:**
  - Estrutural: não. Campo opcional em rota existente.
  - Evidente: não. Campo opcional descrito pelo próprio contrato.
  - Estável: sim. Vigente desde 2024.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C76. Relatório de faltas por comando

- **Data:** 2024-02-06. Fonte: commit `da7e7f6`.
- **Commits:**
  - `da7e7f6` (2024-02-06): comando relatorios:faltas por clínica.
  - `c9c0c54` (2024-02-08): agrupa por profissional.
  - `db89af8` (2024-12-03): conta só realizado e faltou.
- **Arquivos:** `app/Console/Commands/RelatorioFaltas.php` (HEAD).
- **Rastros:**
  - `git log`, 2024-02-06 a 2024-12-03, Marcos Teixeira: só os commits.
- **Motivo:** Needs Input: motivo e quem usa.
- **Alternativas:** Needs Input: se uma tela no painel foi considerada.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente.
- **3 Es:**
  - Estrutural: não. Comando isolado de consulta.
  - Evidente: não. Consulta isolada.
  - Estável: sim. Vigente desde 2024.
- **Classificação:** NÃO ADR (regra ou funcionalidade de negócio)

### C77. Limites de tempo e tentativas dos jobs de lembrete

- **Data:** 2024-03-12. Fonte: Slack #arquitetura (09:50–10:01).
- **Commits:**
  - `83763e2` (2024-03-12): job: timeout 120 para 30, tries 5 para 3, backoff 30, 120 e 300; worker com --tries=3 --timeout=60.
- **Arquivos:** `app/Jobs/EnviarLembreteAgendamento.php` (HEAD); `docker-compose.yml` (HEAD); `config/queue.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2024-03-12 09:50–10:01, Thiago Fonseca, Marcos Teixeira e Rafael Lima: causa e valores.
  - `contexto/slack/arquitetura.md`, 2024-03-13 11:20, Thiago Fonseca: "nenhum job preso desde ontem".
- **Motivo:** O job tinha timeout de 120s e o worker usava 60s; o worker matava o job, ele voltava à fila e às vezes o SMS já tinha saído (Slack 09:52).
- **Alternativas:** Needs Input: outros valores ou soluções avaliados.
- **Consequências registradas:** Nenhum job preso no dia seguinte (Slack 2024-03-13).
- **Situação no HEAD:** vigente. `app/Jobs/EnviarLembreteAgendamento.php` linhas 17–21; retry_after 90 em `config/queue.php` linha 69.
- **3 Es:**
  - Estrutural: não. Ajuste operacional de tempo e tentativas.
  - Evidente: sim. Os três limites dependem um do outro.
  - Estável: sim. Vigente desde 2024.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C78. Remoção do MailHog do ambiente local

- **Data:** 2024-06-11. Fonte: commit `9ca4b39`.
- **Commits:**
  - `9ca4b39` (2024-06-11): tira o serviço do compose e usa MAIL_MAILER=log.
- **Arquivos:** `docker-compose.yml` (HEAD); `.env.example` (HEAD).
- **Rastros:**
  - `docs/ARQUITETURA.md`, 2019-07-03 (última versão), Rafael Lima: cita o mailhog no desenvolvimento.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `.env.example` linha 30.
- **3 Es:**
  - Estrutural: não. Só afeta o ambiente local.
  - Evidente: não. Ferramenta de ambiente local.
  - Estável: sim. Vigente desde 2024.
- **Classificação:** NÃO ADR (ambiente de desenvolvimento ou teste)

### C79. Regras de disponibilidade em um serviço único

- **Data:** 2025-01-21. Fonte: commit `e3b2252`.
- **Commits:**
  - `e3b2252` (2025-01-21): cria App\Agenda\Disponibilidade e o painel passa a usá-la.
  - `a09664a` (2025-01-23): testes.
  - `8cd4f7d` (2025-02-18): a API passa a usar o serviço e recusa horário fora da agenda com 422.
- **Arquivos:** `app/Agenda/Disponibilidade.php` (HEAD); `app/Http/Controllers/AgendamentoController.php` (HEAD); `app/Http/Controllers/Api/V1/HorarioController.php` (HEAD).
- **Rastros:**
  - `git log`, 2025-01-21 a 2025-02-18, Camila Rocha e Beatriz Nogueira: só os commits.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente.
- **3 Es:**
  - Estrutural: sim. Centraliza a regra usada por painel e API.
  - Evidente: sim. Quem mexer na agenda precisa saber por que a regra fica num só lugar.
  - Estável: sim. Vigente desde 2025.
- **Classificação:** ADR

### C80. Migrations e seed executados na subida do contêiner

- **Data:** 2025-03-11. Fonte: Slack #arquitetura (15:00) e commit `eff7ee9`.
- **Commits:**
  - `eff7ee9` (2025-03-11): entrypoint espera o banco, roda migrate e db:seed; healthchecks no compose.
  - `d6c4aec` (2025-05-13): o seed é ignorado se já houver clínica.
- **Arquivos:** `docker/entrypoint.sh` (HEAD); `docker/aguardar-banco.php` (HEAD); `docker-compose.yml` (HEAD); `database/seeders/DatabaseSeeder.php` (HEAD).
- **Rastros:**
  - `contexto/slack/arquitetura.md`, 2025-03-11 15:00–15:12, Thiago Fonseca e Camila Rocha: "compose de dev agora espera o postgres".
- **Motivo:** Needs Input: motivo; o Slack descreve o comportamento.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Subida do zero sem erro (Slack 15:12).
- **Situação no HEAD:** vigente. `docker/entrypoint.sh` linhas 4–16.
- **3 Es:**
  - Estrutural: não. Descrita como ambiente de desenvolvimento.
  - Evidente: sim. Quem subir o ambiente vai perguntar por que o migrate roda sempre.
  - Estável: sim. Vigente desde 2025.
- **Classificação:** NÃO ADR (ajuste ou procedimento operacional)

### C81. Lembrete também para agendamento confirmado

- **Data:** 2025-04-15. Fonte: commit `c068e49`.
- **Commits:**
  - `c068e49` (2025-04-15): inclui o status confirmado na seleção e no job.
- **Arquivos:** `app/Console/Commands/EnfileirarLembretes.php` (HEAD); `app/Models/Agendamento.php` (HEAD).
- **Rastros:**
  - `git log`, 2025-04-15 15:30, Marcos Teixeira: só o commit.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `app/Console/Commands/EnfileirarLembretes.php` linha 27.
- **3 Es:**
  - Estrutural: não. Correção de regra.
  - Evidente: não. Correção de regra que se explica pelo código.
  - Estável: sim. Vigente desde 2025.
- **Classificação:** NÃO ADR (correção de regra)

### C82. Banco separado para testes no contêiner local

- **Data:** 2025-10-14. Fonte: commit `5bedfc9`.
- **Commits:**
  - `5bedfc9` (2025-10-14): cria horalis_test na inicialização do Postgres e troca o nome no phpunit.xml.
- **Arquivos:** `docker/postgres/criar-banco-testes.sql` (HEAD); `phpunit.xml` (HEAD).
- **Rastros:**
  - `git log`, 2025-10-14 14:20, Thiago Fonseca: só o commit.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente. `phpunit.xml` usa horalis_test.
- **3 Es:**
  - Estrutural: não. Só afeta os testes.
  - Evidente: não. Configuração de testes.
  - Estável: sim. Vigente até o HEAD.
- **Classificação:** NÃO ADR (ambiente de desenvolvimento ou teste)

### C83. Imagens de contêiner com versão fixa

- **Data:** 2025-11-18. Fonte: commit `989d7cc`.
- **Commits:**
  - `989d7cc` (2025-11-18): fixa nginx, postgres, redis, composer e php em versões completas.
- **Arquivos:** `docker-compose.yml` (HEAD); `docker/Dockerfile` (HEAD).
- **Rastros:**
  - `git log`, 2025-11-18 11:00, Camila Rocha: só o commit.
- **Motivo:** Needs Input: por que a mudança foi feita.
- **Alternativas:** Needs Input: alternativas consideradas.
- **Consequências registradas:** Nenhuma registrada nas fontes.
- **Situação no HEAD:** vigente.
- **3 Es:**
  - Estrutural: não. Prática de configuração.
  - Evidente: não. Prática que se explica sozinha.
  - Estável: sim. Vigente até o HEAD.
- **Classificação:** NÃO ADR (gestão de dependências)

### Commits sem candidato próprio

Estes commits de 2019 a 2025 foram lidos e não trazem uma escolha técnica separada. Ficam listados para que a omissão seja visível.

| Commit | Data | O que o diff mostra |
|---|---|---|
| `8859caf` | 2019-04-10 | cadastro de profissionais e serviços |
| `97b8ad5` | 2019-04-12 | disponibilidades por dia da semana |
| `f29ed12` | 2019-04-16 | cadastro de pacientes |
| `0c9512e` | 2019-04-23 | criação de agendamento com verificação de conflito |
| `a465cf8` | 2019-04-30 | mudança de status |
| `04b0814` | 2019-05-22 | primeiros testes |
| `594b7f2` | 2019-05-28 | bloqueios de agenda |
| `bb17563` | 2019-06-11 | fim do agendamento passa a ser calculado pela duração do serviço |
| `fd9a487` | 2019-06-14 | cria docs/ARQUITETURA.md |
| `e97c959` | 2019-06-19 | seed |
| `d35a471` | 2019-06-28 | layout |
| `dd800dc` | 2019-07-03 | última atualização de docs/ARQUITETURA.md |
| `d8f40fb` | 2019-07-15 | ficha do paciente |
| `ec48c0a` | 2019-07-24 | README |
| `9f1bc34` | 2019-08-06 | filtro por profissional |
| `136dc02` | 2019-09-18 | teste do comando de lembrete |
| `21df2bb` | 2019-10-02 | confirmação antes de cancelar |
| `a0379fe` | 2019-11-20 | paginação de pacientes |
| `3d4d4ac` | 2020-02-04 | README |
| `81630eb` | 2020-04-15 | busca de paciente por nome com ILIKE |
| `4c4d6a8` | 2020-05-06 | teste do SMS |
| `8b34128` | 2020-05-20 | bloqueio com data final |
| `eb3dad3` | 2020-06-10 | dependências |
| `7be1f5e` | 2020-08-12 | navegação entre dias, parcial |
| `873fa9f` | 2020-08-14 | navegação entre dias |
| `fc66a73` | 2020-10-07 | status faltou e realizado |
| `6bf72e2` | 2020-11-04 | layout |
| `dedbf7d` | 2021-02-09 | README e variáveis sem uso no .env.example |
| `4f09b9c` | 2021-03-23 | testes da API |
| `e1f518b` | 2021-09-14 | teste de anexos |
| `9a0c509` | 2021-11-09 | cor por status |
| `70b1928` | 2021-12-07 | dependências |
| `0ff7246` | 2022-11-22 | horários livres da API respeitam bloqueios e feriados |
| `30f1859` | 2022-12-06 | dependências |
| `70931e1` | 2023-02-07 | horários livres ignoram cancelados |
| `6ed6dce` | 2023-03-14 | resumo do dia |
| `d1d3c8e` | 2024-08-20 | .env.example com chaves de desenvolvimento |
| `e5cb391` | 2024-09-10 | testes do middleware de tenant |
| `c982411` | 2024-10-08 | 404 ao cancelar agendamento de outro paciente |
| `239b90b` | 2024-11-12 | gzip e nginx 1.27 |
| `9b91cf8` | 2025-06-10 | recusa data no passado |
| `034da54` | 2025-08-12 | layout |
| `dafd64b` | 2025-09-16 | README |

Os dois commits de 2026 (`c6caa5f` e `683762f`) só acrescentam `contexto/` e o enunciado e estão fora do período.

## B. Relações entre candidatos

Leitura: a origem age sobre o destino (por exemplo, "origem supersedes destino").

| Origem | Relação | Destino | Evidência |
|---|---|---|---|
| C55 Schema único com tenant_id e escopo global na aplicação | supersedes | C06 Isolamento de clínicas por um schema do banco para cada clínica | `contexto/atas/2022-05-20-reuniao-tenancy.md` escolhe a opção (d) e diz que `tenants:migrate` "deixa de existir"; `827b1b7` remove o mecanismo antigo. |
| C37 Produção migrada da VPS para a AWS | supersedes | C05 Hospedagem de produção em uma VPS única | `contexto/slack/arquitetura.md` 2021-06-07 09:35: "migração da VPS pra AWS terminou na sexta". |
| C17 Envio de lembretes por fila, com worker dedicado | supersedes | C11 Lembrete por e-mail enviado de forma síncrona por comando no cron | `contexto/slack/arquitetura.md` 2020-02-12 10:25; `d79772d` apaga lembretes:enviar. |
| C43 Anexos em armazenamento de objetos (S3) | supersedes | C12 Anexos no disco local do servidor | `contexto/slack/arquitetura.md` 2021-08-10 11:05: "anexos vão pro S3"; `1eec607` e `d7a7363`. |
| C59 Clínica da API identificada pelo dono do token | supersedes | C33 Clínica informada pelo app no login e no header X-Clinica | `9356b12` apaga IdentificarTenantPorCabecalho e troca o middleware das rotas. |
| C63 Laravel Pint como formatador | supersedes | C09 Formatação com php-cs-fixer | `contexto/slack/geral.md` 2023-01-10 10:00: "troquei o php-cs-fixer pelo Pint"; `d179407`. |
| C70 WhatsApp como canal principal de lembretes | amends | C21 SMS como canal de lembrete | tira do SMS o papel de canal principal: `contexto/slack/geral.md` 2023-09-12 10:00, "SMS fica de fallback"; o SMS continua em uso. |
| C28 Upgrade para Laravel 8 e PHP 8.0 | supersedes | C16 Upgrade para Laravel 6 e PHP 7.4 | `2069974` troca ^6.18 por ^8.12. |
| C60 Upgrade para Laravel 9 e PHP 8.1 | supersedes | C28 Upgrade para Laravel 8 e PHP 8.0 | `9cae2ef` troca ^8.75 por ^9.19. |
| C67 Upgrade para Laravel 10 e PHP 8.2 | supersedes | C60 Upgrade para Laravel 9 e PHP 8.1 | `40d1dc9` troca ^9.40 por ^10.10. |
| C45 Sessão do painel no Redis | amends | C08 Login do painel por e-mail e senha com sessão, só para a equipe | `contexto/slack/arquitetura.md` 2021-08-10 11:06; `4e96d46` muda só o armazenamento da sessão. |
| C44 Download de anexo por URL temporária assinada | amends | C12 Anexos no disco local do servidor | `1eec607` troca o download pelo Laravel por redirecionamento para URL temporária. |
| C21 SMS como canal de lembrete | amends | C11 Lembrete por e-mail enviado de forma síncrona por comando no cron | `contexto/slack/arquitetura.md` 2020-03-10 10:15: "vamos de SMS"; `ecca671` muda o canal padrão. |
| C71 SMS como fallback do WhatsApp | amends | C23 Interface CanalLembrete para os canais de envio | `16d93d2` acrescenta aceita() à interface e cria CanalComFallback. |
| C71 SMS como fallback do WhatsApp | amends | C24 Canal de lembrete único para todas as clínicas | `16d93d2` troca LEMBRETES_CANAL pela lista fixa de canais. |
| C77 Limites de tempo e tentativas dos jobs de lembrete | amends | C17 Envio de lembretes por fila, com worker dedicado | `contexto/slack/arquitetura.md` 2024-03-12 09:55; `83763e2` muda os valores definidos em `2fb26b9` e `e4cf1d5`. |
| C62 Janela de lembretes calculada em PHP no fuso da clínica | amends | C17 Envio de lembretes por fila, com worker dedicado | `81c9949` corrige a seleção do comando que enfileira. |
| C62 Janela de lembretes calculada em PHP no fuso da clínica | amends | C55 Schema único com tenant_id e escopo global na aplicação | `contexto/slack/geral.md` 2022-11-08 21:55–21:56: o erro "veio na reescrita do comando na unificação". |
| C81 Lembrete também para agendamento confirmado | amends | C17 Envio de lembretes por fila, com worker dedicado | `c068e49` muda os status selecionados pelo comando e pelo job. |
| C74 Remoção do canal de e-mail dos lembretes | amends | C23 Interface CanalLembrete para os canais de envio | `5b4aca3` remove a implementação EmailCanal criada em `850b301`. |
| C48 Mudança no formato do agendamento na v1 | amends | C30 Estilo REST para a API do paciente | `5da94bb` muda o formato do recurso criado em `5d1b376`. |
| C67 Upgrade para Laravel 10 e PHP 8.2 | amends | C35 Proxies confiáveis para uso atrás do balanceador | `40d1dc9` retira o valor de $proxies posto em `69b2887`. |
| C17 Envio de lembretes por fila, com worker dedicado | depends on | C18 Redis como driver da fila | `contexto/slack/arquitetura.md` 2020-02-12 10:25: "redis + worker dedicado"; `docker-compose.yml` linha 42. |
| C22 Twilio como provedor de SMS | depends on | C21 SMS como canal de lembrete | `contexto/slack/arquitetura.md` 2020-03-10 10:15–10:18. |
| C72 Integração direta com a Cloud API da Meta | depends on | C70 WhatsApp como canal principal de lembretes | `contexto/slack/geral.md` 2023-09-12 10:20–10:25. |
| C70 WhatsApp como canal principal de lembretes | depends on | C23 Interface CanalLembrete para os canais de envio | `contexto/slack/geral.md` 2023-09-12 10:05: "mais uma implementação do CanalLembrete". |
| C71 SMS como fallback do WhatsApp | depends on | C73 Aceite do paciente para receber WhatsApp | `contexto/slack/geral.md` 2023-09-12 10:01: "sem aceite, ou se a mensagem falhar, sai SMS". |
| C55 Schema único com tenant_id e escopo global na aplicação | depends on | C53 Criptografia de CPF e notas clínicas em nível de campo | `contexto/atas/2022-05-20-reuniao-tenancy.md`, "Condição para a migração"; `contexto/emails/2022-05-03-dpo-criptografia.md`, item 4. |
| C54 Busca por CPF com hash com chave (HMAC-SHA256) | depends on | C53 Criptografia de CPF e notas clínicas em nível de campo | `contexto/emails/2022-05-03-dpo-criptografia.md`, item 3: o CPF criptografado não pode ser pesquisado. |
| C56 Unificação dos dados em uma única janela | depends on | C55 Schema único com tenant_id e escopo global na aplicação | `contexto/atas/2022-05-20-reuniao-tenancy.md`, tabela de responsáveis; `f60eb60` copia para as tabelas com tenant_id. |
| C59 Clínica da API identificada pelo dono do token | depends on | C55 Schema único com tenant_id e escopo global na aplicação | `contexto/atas/2022-05-20-reuniao-tenancy.md`, opção (d): middleware identifica pela conta logada ou pelo token. |
| C44 Download de anexo por URL temporária assinada | depends on | C43 Anexos em armazenamento de objetos (S3) | `contexto/slack/arquitetura.md` 2021-08-10 11:05. |
| C45 Sessão do painel no Redis | depends on | C39 Redis gerenciado (ElastiCache) | `contexto/slack/arquitetura.md` 2021-08-10 11:06: "que a gente já tem no ElastiCache". |
| C33 Clínica informada pelo app no login e no header X-Clinica | depends on | C06 Isolamento de clínicas por um schema do banco para cada clínica | `contexto/slack/arquitetura.md` 2021-02-18 15:20: tokens "no schema da clínica". |
| C29 API do app do paciente no mesmo projeto | depends on | C01 Aplicação única (monólito) | `contexto/slack/arquitetura.md` 2021-02-17 10:03: "a api mora no mesmo monolito". |
| C38 Postgres gerenciado (RDS) | depends on | C37 Produção migrada da VPS para a AWS | `contexto/slack/arquitetura.md` 2021-06-07 09:35. |
| C39 Redis gerenciado (ElastiCache) | depends on | C37 Produção migrada da VPS para a AWS | `contexto/slack/arquitetura.md` 2021-06-07 09:35. |
| C42 Duas instâncias da aplicação atrás de um balanceador | relates to | C43 Anexos em armazenamento de objetos (S3) | `contexto/slack/arquitetura.md` 2021-08-10 09:12–11:05: a segunda instância expôs o problema dos anexos. |
| C42 Duas instâncias da aplicação atrás de um balanceador | relates to | C45 Sessão do painel no Redis | `contexto/slack/arquitetura.md` 2021-08-10 10:46–11:06: o mesmo com as sessões. |
| C51 Convênio como texto livre no agendamento | relates to | C55 Schema único com tenant_id e escopo global na aplicação | `docs/postmortems/2022-04-12-deploy-travado.md`: a migration de convênio causou o incidente cuja ação foi avaliar o multi-tenancy. |
| C19 Trava contra lembrete duplicado na fila | relates to | C77 Limites de tempo e tentativas dos jobs de lembrete | ambas tratam lembretes repetidos, por causas diferentes: `contexto/slack/arquitetura.md` 2020-02-11 e 2024-03-12. |
| C37 Produção migrada da VPS para a AWS | relates to | C18 Redis como driver da fila | `contexto/slack/arquitetura.md` 2020-02-12 10:19: a escolha seria revista se fossem para a AWS; não há registro da revisão. |
| C62 Janela de lembretes calculada em PHP no fuso da clínica | depends on | C10 Fuso configurado por clínica | `81c9949` calcula o agora com o timezone de cada clínica. |
| C10 Fuso configurado por clínica | depends on | C07 Horários gravados no fuso local da aplicação (America/Sao_Paulo) | `contexto/slack/geral.md` 2022-11-08 21:53: o horário é gravado local; `3b304c1` guarda o fuso no tenant. |
| C74 Remoção do canal de e-mail dos lembretes | relates to | C70 WhatsApp como canal principal de lembretes | `16d93d2` monta a cadeia com WhatsApp e SMS, sem e-mail; `5b4aca3` apaga a classe. |
| C48 Mudança no formato do agendamento na v1 | relates to | C31 Versão da API na URL (/api/v1) | `contexto/slack/arquitetura.md` 2021-02-17 10:11 pede não quebrar contrato; `5da94bb` muda o formato na mesma v1. |
| C07 Horários gravados no fuso local da aplicação (America/Sao_Paulo) | relates to | C62 Janela de lembretes calculada em PHP no fuso da clínica | `contexto/slack/geral.md` 2022-11-08 21:53. |
| C32 Autenticação da API com tokens opacos do Sanctum | relates to | C31 Versão da API na URL (/api/v1) | decididas juntas em `contexto/slack/arquitetura.md` 2021-02-17 10:30. |
| C34 Trava de concorrência ao marcar pelo app, com resposta 409 | relates to | C79 Regras de disponibilidade em um serviço único | `8cd4f7d` passa a verificação de conflito, dentro da transação de `7be0a67`, para o serviço. |
| C47 Cache da aplicação no Redis | relates to | C45 Sessão do painel no Redis | `4e96d46` faz as duas mudanças. |
| C68 Código incluído na imagem do contêiner | relates to | C67 Upgrade para Laravel 10 e PHP 8.2 | `40d1dc9` faz as duas mudanças. |

## C. Divergências

Os dois lados aparecem como estão nas fontes, sem escolha entre eles.

### X01. Data e ordem da escolha de Laravel e Blade

- **Lado 1:** `contexto/atas/2019-04-02-kickoff-tecnico.md`: decisão em 2019-04-02; próximo passo é criar repositório e projeto até 05/04.
- **Lado 2:** `c5c258b` (projeto Laravel) e `92b00f0` ("vamos de blade puro") são de 2019-04-01, um dia antes.

### X02. O que o advogado orientou

- **Lado 1:** `contexto/atas/2019-04-02-kickoff-tecnico.md`: isolar "da forma mais forte que for viável"; os schemas aparecem como decisão da reunião.
- **Lado 2:** `docs/ARQUITETURA.md`: logo após descrever o isolamento por schema, "Essa foi a orientação do advogado da empresa".

### X03. Responsável pelos backups da VPS

- **Lado 1:** `contexto/atas/2019-04-02-kickoff-tecnico.md`: Rafael "cuida do servidor e dos backups"; `contexto/slack/arquitetura.md` 2020-05-06 14:24, Rafael: "eu".
- **Lado 2:** `docs/ARQUITETURA.md`: "backup diário do banco feito pelo provedor".

### X04. Data e autoria do lembrete por e-mail

- **Lado 1:** `contexto/slack/arquitetura.md` 2019-06-03 15:40, Juliana: "lembrete por e-mail pronto".
- **Lado 2:** `2187466` é de 2019-06-04, com autoria de Rafael.

### X05. Hora em que a fila entrou no ar

- **Lado 1:** `contexto/slack/arquitetura.md` 2020-02-17 09:40: "fila no ar".
- **Lado 2:** `d79772d`, que troca o comando síncrono pelo que enfileira, é de 2020-02-17 16:10.

### X06. Como o worker rodava em 2020

- **Lado 1:** `contexto/slack/arquitetura.md` 2020-02-17 09:40: "container worker, com supervisor reiniciando se cair".
- **Lado 2:** `e4cf1d5` configura duas formas: serviço worker no compose e supervisor direto na VPS (`scripts/supervisor/horalis-worker.conf`, com caminho /var/www/horalis).

### X07. SMS por grupo de clínicas

- **Lado 1:** `contexto/slack/arquitetura.md` 2020-03-16 11:45: "SMS em produção nas 3 parceiras primeiro".
- **Lado 2:** `8aad430` e `ecca671`: o canal é uma configuração global, sem seleção por clínica.

### X08. GraphQL x REST

- **Lado 1:** `docs/ARQUITETURA.md`: app consumindo "uma API GraphQL".
- **Lado 2:** `contexto/slack/arquitetura.md` 2021-02-17 10:30 fecha REST; `routes/api.php` é REST. O documento não foi atualizado.

### X09. Contrato da v1

- **Lado 1:** `contexto/slack/arquitetura.md` 2021-02-17 10:11: "a gente não pode quebrar contrato"; se mudar muito, vira v2.
- **Lado 2:** `5da94bb` retira profissional_id e servico_id da resposta na mesma v1; `1cd87ff` pagina a lista; `7be0a67` troca 422 por 409; `c982411` troca 403 por 404.

### X10. Sequência do S3 em 2021-08-10

- **Lado 1:** `contexto/slack/arquitetura.md`: decisão às 11:05 e Thiago assume o disco S3 às 11:12.
- **Lado 2:** `72295a3`, com disco S3 e MinIO, tem hora de 10:40, antes da decisão.

### X11. Escopo da mudança de sessão

- **Lado 1:** `contexto/slack/arquitetura.md` 2021-08-10 11:13: "sessão é só SESSION_DRIVER=redis"; a mensagem de `4e96d46` fala só em sessões.
- **Lado 2:** O diff de `4e96d46` também muda CACHE_DRIVER e o cache padrão para redis.

### X12. Ordem das clínicas no tenants:migrate

- **Lado 1:** `docs/postmortems/2022-04-12-deploy-travado.md`: "ordem alfabética do slug".
- **Lado 2:** O comando usava orderBy("id") desde `797ec44`; ainda era assim em `bc6e413`, versão da release.

### X13. Tempo por schema no incidente

- **Lado 1:** `docs/postmortems/2022-04-12-deploy-travado.md`: o comando não mostra tempo por schema; "Só descobrimos o tempo por schema olhando o log manualmente".
- **Lado 2:** O comando só passou a gravar tempo no log em `d2bbdab`, de 2022-04-20. As fontes não dizem qual log foi consultado.

### X14. Clínica nos jobs

- **Lado 1:** `contexto/atas/2022-05-20-reuniao-tenancy.md`: "os jobs carregam o tenant_id no payload".
- **Lado 2:** `827b1b7` retira tenantId do job; no HEAD, `app/Jobs/EnviarLembreteAgendamento.php` recebe só agendamentoId.

### X15. Conferência da cópia dos dados

- **Lado 1:** `contexto/atas/2022-05-20-reuniao-tenancy.md`: comando "com verificação de contagem por tabela"; `contexto/slack/arquitetura.md` 2022-06-27 09:10: "contagens batendo em todas as tabelas".
- **Lado 2:** `f60eb60`: UnificarSchemas só imprime a quantidade lida; não compara origem e destino.

### X16. Clínica da API pelo token

- **Lado 1:** `contexto/atas/2022-05-20-reuniao-tenancy.md`: o middleware identifica pelo usuário ou "do token, na API".
- **Lado 2:** `827b1b7` implementa pelo header X-Clinica; só `9356b12`, em 2022-07-12, usa o dono do token.

### X17. Motivo da unificação do banco

- **Lado 1:** `contexto/atas/2022-05-20-reuniao-tenancy.md`: economia "**Não foi motivo da escolha**"; "o motivo é o deploy". `docs/postmortems/2022-04-12-deploy-travado.md` liga a avaliação ao incidente.
- **Lado 2:** `contexto/slack/geral.md` 2023-10-17 15:00, Helena: "a unificação do banco foi pra economizar no RDS"; 15:04, Thiago: "sim, a conta caiu bastante depois disso".

### X18. Duração do teste de busca

- **Lado 1:** `contexto/slack/geral.md` 2023-05-09 11:10–11:12: "duas semanas".
- **Lado 2:** Primeiro commit em 2023-05-16 (`a08461f`) e reversão em 2023-06-06 (`a9de541`, `307e564`, `c99efbb`): três semanas.

### X19. Piloto do WhatsApp

- **Lado 1:** `contexto/slack/geral.md` 2023-09-12 10:02: piloto com 40 clínicas em "julho e agosto".
- **Lado 2:** O primeiro código de WhatsApp é `174d1ba`, de 2023-09-05, e não há seleção de clínicas no histórico.

### X20. Hora do WhatsApp como canal principal

- **Lado 1:** `contexto/slack/geral.md` 2023-09-12 10:00: "a partir de hoje".
- **Lado 2:** `16d93d2`, que liga a cadeia de canais, é de 2023-09-12 16:00.

### X21. Seed "na primeira subida"

- **Lado 1:** `contexto/slack/arquitetura.md` 2025-03-11 15:00: roda migrate e seed "sozinho na primeira subida".
- **Lado 2:** `eff7ee9` roda os dois em toda subida do php-fpm; só `d6c4aec`, de 2025-05-13, ignora o seed quando já há clínicas. O migrate continua em toda subida.

### X22. Aviso da lista de espera

- **Lado 1:** Mensagem de `3f24942`: "avisa a lista de espera quando um agendamento é cancelado".
- **Lado 2:** O diff preenche avisado_em e grava no log; não envia mensagem ao paciente. `app/Listeners/AvisarListaEspera.php` continua assim no HEAD.

### X23. Documento de arquitetura x HEAD

- **Lado 1:** `docs/ARQUITETURA.md` (julho de 2019) descreve Laravel 5.8, schema por clínica, sessão em arquivo, anexos em disco, e-mail síncrono, VPS e paciente sem acesso ao sistema.
- **Lado 2:** No HEAD: Laravel ^10.10, tenant_id, sessão no Redis, S3, fila com WhatsApp e SMS e API do paciente (C67, C55, C45, C43, C17, C70, C29).

## D. Afirmações que o código do HEAD não confirma

| Nº | Afirmação e fonte | O que o repositório mostra |
|---|---|---|
| D01 | `contexto/atas/2019-04-02-kickoff-tecnico.md`: "relatório simples de atendimentos do mês" no MVP. | Não há relatório no código de 2019; o único no HEAD é `app/Console/Commands/RelatorioFaltas.php`, de 2024, e só trata faltas. |
| D02 | `contexto/atas/2019-04-02-kickoff-tecnico.md`: remarcação pela recepção. | `routes/web.php` tem criação e mudança de status; não há rota de remarcação no painel. No app existe reagendar_de. |
| D03 | `docs/ARQUITETURA.md`: comando `tenants:criar` para clínica nova. | Removido em `827b1b7`, sem comando equivalente no HEAD; Tenant::create só aparece em seeders e testes. |
| D04 | `docs/ARQUITETURA.md`: app em React Native, API GraphQL e microsserviço de agenda em 2020. | Nenhum deles existe no repositório. O app é citado no Slack, mas o código dele não está aqui. |
| D05 | `contexto/slack/arquitetura.md` 2021-02-17 10:27–10:30: revogar é apagar a linha; "um token por dispositivo". | O HEAD emite token com o nome do dispositivo, mas não tem rota de revogação nem remove o token anterior do mesmo dispositivo (`app/Http/Controllers/Api/V1/AuthController.php`). |
| D06 | `contexto/slack/arquitetura.md` 2021-11-03 15:30: PR de "push notification do app". | Não há código nem commit de push no histórico. |
| D07 | `contexto/slack/arquitetura.md` 2022-01-19 14:08: link do Postman no README arrumado. | Nenhum commit altera o README em janeiro de 2022, e "Postman" não aparece no histórico do arquivo. |
| D08 | `docs/postmortems/2022-04-12-deploy-travado.md`: o deploy é feito "pela pipeline". | Não há arquivo de pipeline no HEAD nem no histórico. |
| D09 | `docs/postmortems/2022-04-12-deploy-travado.md`: pausar o worker durante deploys, alerta de 500 eventos no Sentry e janela de deploy. | Não há código nem configuração dessas ações. Só o tempo por schema foi feito (`d2bbdab`), e o comando saiu depois. |
| D10 | `contexto/atas/2022-05-20-reuniao-tenancy.md`: testes garantem que nenhum job de uma clínica veja dados de outra. | `tests/Feature/Tenancy/IsolamentoEntreClinicasTest.php` tem seis testes, nenhum de job. `tests/Feature/Lembretes/EnviarLembreteTest.php` não testa duas clínicas. |
| D11 | `contexto/atas/2022-05-20-reuniao-tenancy.md`: todas as consultas de clínica filtradas pelo escopo. | `app/Tenancy/TenantScope.php` só filtra quando há clínica no contexto. O comando e o job de lembretes não definem o contexto; o comando filtra por tenant_id de forma explícita e o job busca pelo id. |
| D12 | `contexto/atas/2022-05-20-reuniao-tenancy.md`: revisão obrigatória de withoutGlobalScopes e DB::table. | Regra de processo, sem verificação no repositório. No HEAD, DB::table aparece em `app/Console/Commands/CriptografarDadosPacientes.php`; withoutGlobalScopes, só em teste. |
| D13 | `contexto/atas/2022-05-20-reuniao-tenancy.md` e `contexto/emails/2022-05-03-dpo-criptografia.md`: dados antigos convertidos em todos os schemas antes da unificação. | A ata deixa a confirmação pendente e nenhuma fonte a registra depois. O comando pacientes:criptografar ainda existe no HEAD; `d7a7363` removeu outros dois. |
| D14 | `contexto/slack/geral.md` 2023-09-12 10:09: o aceite de WhatsApp "no app entra na próxima versão". | Nenhuma rota de `routes/api.php` recebe aceita_whatsapp. |
| D15 | `contexto/slack/geral.md` 2023-05-09 11:00: problema da busca com erro ou sem acento. | Depois da reversão, a busca continua como ILIKE simples; nenhum commit posterior muda o filtro por nome. |
| D16 | `contexto/slack/arquitetura.md`, `docs/postmortems/2022-04-12-deploy-travado.md` e `contexto/emails/2022-05-03-dpo-criptografia.md`: RDS, ElastiCache, balanceador, duas instâncias, criptografia de disco, bucket privado e role só com put/get. | Não há definição da infraestrutura da AWS no repositório. O código só mostra o uso de S3 e Redis por variáveis de ambiente. Quanto ao balanceador, `app/Http/Middleware/TrustProxies.php` não declara proxies no HEAD. |
| D17 | `contexto/emails/2022-05-03-dpo-criptografia.md`: atualizar o RIPD, restringir e registrar o acesso ao banco. | Não verificável no repositório. |

## E. Conjunto proposto de ADRs

São 16 itens, que juntam os 39 candidatos classificados como ADR. Cada item responde a uma pergunta de arquitetura. Os demais candidatos ficam listados no fim da seção.

### E01. Monólito em Laravel com telas em Blade

- **Candidatos:** C01 Aplicação única (monólito); C02 PHP com Laravel como stack de back-end; C03 Telas renderizadas no servidor com Blade, sem front-end separado.
- **Data:** 2019-04-02. Fonte: ata do kickoff.
- **Por que é uma só decisão:** Respondem a *com que stack e em quantos projetos construir o MVP*. A ata decide os três em uma só frase, com os mesmos motivos e a mesma alternativa (Node com React).

### E02. PostgreSQL como banco de dados

- **Candidatos:** C04 PostgreSQL como banco de dados.
- **Data:** 2019-04-02. Fonte: ata do kickoff.
- **Por que é uma só decisão:** Decisão isolada: *onde os dados ficam*. Vale para a VPS e para a AWS e sobreviveu à troca do modelo de clínicas.
- **Motivo com Needs Input:** C04.

### E03. Isolamento por schema de clínica

- **Candidatos:** C06 Isolamento de clínicas por um schema do banco para cada clínica; C33 Clínica informada pelo app no login e no header X-Clinica.
- **Data:** 2019-04-02. Fonte: ata do kickoff; a parte da API é de 2021-02-18.
- **Por que é uma só decisão:** Respondem a *como separar os dados das clínicas* no primeiro modelo. O X-Clinica existia para escolher o schema na API.
- **Motivo com Needs Input:** C33.

### E04. Horário local e fuso por clínica

- **Candidatos:** C07 Horários gravados no fuso local da aplicação (America/Sao_Paulo); C10 Fuso configurado por clínica.
- **Data:** 2019-04-03. Fonte: commit `9657955`; o fuso por clínica é de 2019-05-06.
- **Por que é uma só decisão:** Respondem a *como o sistema representa e compara horários*. Um só funciona com o outro: o horário gravado não tem fuso, e a clínica informa qual é.
- **Motivo com Needs Input:** C07, C10.

### E05. Lembretes em fila no Redis

- **Candidatos:** C17 Envio de lembretes por fila, com worker dedicado; C18 Redis como driver da fila.
- **Data:** 2020-02-12. Fonte: Slack #arquitetura.
- **Por que é uma só decisão:** Respondem a *como enviar sem travar o comando*. Fechados na mesma mensagem: "redis + worker dedicado".

### E06. Canal de lembrete abstrato, com SMS pelo Twilio

- **Candidatos:** C21 SMS como canal de lembrete; C22 Twilio como provedor de SMS; C23 Interface CanalLembrete para os canais de envio.
- **Data:** 2020-03-10. Fonte: Slack #arquitetura.
- **Por que é uma só decisão:** Respondem a *como alcançar o paciente que não lê e-mail sem prender o job a um fornecedor*. Decididos na mesma conversa, em dez minutos.

### E07. API REST do paciente, no monólito e versionada na URL

- **Candidatos:** C29 API do app do paciente no mesmo projeto; C30 Estilo REST para a API do paciente; C31 Versão da API na URL (/api/v1); C48 Mudança no formato do agendamento na v1.
- **Data:** 2021-02-17. Fonte: Slack #arquitetura; a mudança de formato é de 2021-10-05.
- **Por que é uma só decisão:** Respondem a *como o app conversa com o sistema e como esse contrato evolui*. A mudança de 2021 entra como caso que contraria a regra de versão (X09).
- **Motivo com Needs Input:** C29, C30, C48.

### E08. Autenticação do app com Sanctum

- **Candidatos:** C32 Autenticação da API com tokens opacos do Sanctum.
- **Data:** 2021-02-17. Fonte: Slack #arquitetura.
- **Por que é uma só decisão:** Pergunta própria, *como o paciente se autentica e como revogar*, com alternativa própria (JWT).

### E09. Produção na AWS com serviços gerenciados

- **Candidatos:** C37 Produção migrada da VPS para a AWS; C38 Postgres gerenciado (RDS); C39 Redis gerenciado (ElastiCache).
- **Data:** 2021-06-07. Fonte: Slack #arquitetura (data da mensagem).
- **Por que é uma só decisão:** Respondem a *onde a produção roda e quem opera banco e Redis*. Aparecem juntos em um único registro.
- **Motivo com Needs Input:** C37, C38, C39.

### E10. Aplicação sem estado local para várias instâncias

- **Candidatos:** C42 Duas instâncias da aplicação atrás de um balanceador; C43 Anexos em armazenamento de objetos (S3); C44 Download de anexo por URL temporária assinada; C45 Sessão do painel no Redis; C47 Cache da aplicação no Redis.
- **Data:** 2021-08-10. Fonte: Slack #arquitetura; o cache é do commit de 2021-08-17.
- **Por que é uma só decisão:** Respondem a *como rodar mais de uma instância*. A segunda instância expôs os problemas; S3, URL e sessão foram decididos em duas mensagens seguidas, e o cache mudou no commit da sessão.
- **Motivo com Needs Input:** C42, C43, C44, C47.

### E11. Criptografia de campos com hash para busca

- **Candidatos:** C53 Criptografia de CPF e notas clínicas em nível de campo; C54 Busca por CPF com hash com chave (HMAC-SHA256).
- **Data:** 2022-05-04. Fonte: e-mail.
- **Por que é uma só decisão:** Respondem a *como proteger CPF e notas sem perder a busca por CPF*. O hash só existe por causa da criptografia.

### E12. Schema único com tenant_id e escopo na aplicação

- **Candidatos:** C55 Schema único com tenant_id e escopo global na aplicação; C59 Clínica da API identificada pelo dono do token.
- **Data:** 2022-05-20. Fonte: ata; a parte da API é do commit de 2022-07-12.
- **Por que é uma só decisão:** Respondem a *como separar os dados das clínicas* no segundo modelo. A ata inclui a identificação pelo token na mesma opção.
- **Motivo com Needs Input:** C59.

### E13. Evento interno para mudança de status

- **Candidatos:** C61 Evento interno para mudança de status do agendamento.
- **Data:** 2022-10-04. Fonte: commit `8aad4ed`.
- **Por que é uma só decisão:** Decisão isolada: *como outras partes reagem à mudança de um agendamento*. Dois listeners dependem dela.
- **Motivo com Needs Input:** C61.

### E14. Código embutido na imagem do contêiner

- **Candidatos:** C68 Código incluído na imagem do contêiner.
- **Data:** 2023-07-11. Fonte: commit `40d1dc9`.
- **Por que é uma só decisão:** Decisão isolada: *qual é o artefato que roda*. Veio no commit do upgrade, mas pode ser desfeita sem ele.
- **Motivo com Needs Input:** C68.

### E15. WhatsApp pela Cloud API, com SMS de reserva

- **Candidatos:** C70 WhatsApp como canal principal de lembretes; C71 SMS como fallback do WhatsApp; C72 Integração direta com a Cloud API da Meta; C73 Aceite do paciente para receber WhatsApp; C74 Remoção do canal de e-mail dos lembretes.
- **Data:** 2023-09-12. Fonte: Slack #geral; o primeiro commit é de 2023-09-05 e a remoção do e-mail, de 2023-12-05.
- **Por que é uma só decisão:** Respondem a *por quais canais o lembrete sai, em que ordem e com qual aceite*. Todos definem a mesma cadeia de canais; o e-mail já não entrava nela em `16d93d2`.
- **Motivo com Needs Input:** C71, C73, C74.

### E16. Regras da agenda em um serviço único, com trava

- **Candidatos:** C34 Trava de concorrência ao marcar pelo app, com resposta 409; C79 Regras de disponibilidade em um serviço único.
- **Data:** 2025-01-21. Fonte: commit `e3b2252`; a trava é de 2021-04-06.
- **Por que é uma só decisão:** Respondem a *como garantir que um horário só seja marcado uma vez e dentro da agenda*. Em `8cd4f7d`, o serviço passou a ser usado dentro da transação com trava.
- **Motivo com Needs Input:** C34, C79.

### Relações entre os itens

Derivadas da seção B; a última coluna indica os candidatos de origem.

| Origem | Relação | Destino | Linhas da seção B |
|---|---|---|---|
| E07 | depends on | E01 | C29 e C01 |
| E08 | relates to | E07 | C32 e C31 |
| E09 | relates to | E05 | C37 e C18 |
| E10 | depends on | E09 | C45 e C39 |
| E12 | depends on | E11 | C55 e C53 |
| E12 | supersedes | E03 | C55 e C06; C59 e C33 |
| E15 | amends | E06 | C70 e C21; C71 e C23; C74 e C23 |
| E15 | depends on | E06 | C70 e C23 |

### Candidatos fora do conjunto

| Id | Candidato | Classificação | E que falhou | Categoria |
|---|---|---|---|---|
| C05 | Hospedagem de produção em uma VPS única | LIMÍTROFE | Evidente | escolha substituída ou que se explica sozinha |
| C08 | Login do painel por e-mail e senha com sessão, só para a equipe | LIMÍTROFE | Evidente | escolha substituída ou que se explica sozinha |
| C09 | Formatação com php-cs-fixer | NÃO ADR | Estrutural, Evidente | formatador |
| C11 | Lembrete por e-mail enviado de forma síncrona por comando no cron | LIMÍTROFE | Evidente | escolha substituída ou que se explica sozinha |
| C12 | Anexos no disco local do servidor | LIMÍTROFE | Evidente | escolha substituída ou que se explica sozinha |
| C13 | Deploy por script SSH na VPS | NÃO ADR | Estrutural, Evidente | ajuste ou procedimento operacional |
| C14 | Sentry para captura de erros | NÃO ADR | Estrutural | detalhe interno, configuração ou ferramenta |
| C15 | Feriados em arquivo de configuração | NÃO ADR | Estrutural | regra ou funcionalidade de negócio |
| C16 | Upgrade para Laravel 6 e PHP 7.4 | NÃO ADR | Estrutural, Evidente | upgrade de manutenção |
| C19 | Trava contra lembrete duplicado na fila | NÃO ADR | Estrutural | detalhe interno, configuração ou ferramenta |
| C20 | Cliente Redis predis | NÃO ADR | Estrutural, Evidente | gestão de dependências |
| C24 | Canal de lembrete único para todas as clínicas | NÃO ADR | Estrutural | detalhe interno, configuração ou ferramenta |
| C25 | Teleconsulta como link externo no agendamento | NÃO ADR | Estrutural, Evidente | regra ou funcionalidade de negócio |
| C26 | Envio de lembretes para o log em desenvolvimento | NÃO ADR | Estrutural, Evidente | ambiente de desenvolvimento ou teste |
| C27 | tenants:migrate continua quando um schema falha | NÃO ADR | Estrutural, Evidente | ajuste ou procedimento operacional |
| C28 | Upgrade para Laravel 8 e PHP 8.0 | NÃO ADR | Estrutural, Evidente | upgrade de manutenção |
| C35 | Proxies confiáveis para uso atrás do balanceador | NÃO ADR | Estrutural | ajuste ou procedimento operacional |
| C36 | Log da aplicação em stderr | NÃO ADR | Estrutural, Evidente | ajuste ou procedimento operacional |
| C40 | Agendador em contêiner próprio | LIMÍTROFE | Evidente | escolha substituída ou que se explica sozinha |
| C41 | Rota de verificação de saúde | NÃO ADR | Estrutural, Evidente | ajuste ou procedimento operacional |
| C46 | Emulador de S3 no ambiente de desenvolvimento | NÃO ADR | Estrutural, Evidente | ambiente de desenvolvimento ou teste |
| C49 | Versão do Postgres no ambiente de desenvolvimento | NÃO ADR | Estrutural, Evidente | upgrade de manutenção |
| C50 | Validação dos dígitos do CPF no cadastro | NÃO ADR | Estrutural, Evidente | regra ou funcionalidade de negócio |
| C51 | Convênio como texto livre no agendamento | NÃO ADR | Estrutural | regra ou funcionalidade de negócio |
| C52 | Deploy fora do horário comercial | NÃO ADR | Estrutural, Estável | ajuste ou procedimento operacional |
| C56 | Unificação dos dados em uma única janela | NÃO ADR | Estrutural, Estável | operação única |
| C57 | CPF obrigatório no cadastro de paciente | NÃO ADR | Estrutural, Evidente | regra ou funcionalidade de negócio |
| C58 | CPF único por clínica | NÃO ADR | Estrutural | regra ou funcionalidade de negócio |
| C60 | Upgrade para Laravel 9 e PHP 8.1 | NÃO ADR | Estrutural, Evidente | upgrade de manutenção |
| C62 | Janela de lembretes calculada em PHP no fuso da clínica | NÃO ADR | Estrutural | hotfix |
| C63 | Laravel Pint como formatador | NÃO ADR | Estrutural, Evidente | formatador |
| C64 | Redis 7 no ambiente de desenvolvimento | NÃO ADR | Estrutural, Evidente | upgrade de manutenção |
| C65 | Teste de busca de pacientes com Scout e Meilisearch | NÃO ADR | Estável | prova de conceito |
| C66 | composer.lock versionado | NÃO ADR | Estrutural, Evidente | gestão de dependências |
| C67 | Upgrade para Laravel 10 e PHP 8.2 | NÃO ADR | Estrutural, Evidente | upgrade de manutenção |
| C69 | Lista de espera por clínica | NÃO ADR | Estrutural, Evidente | regra ou funcionalidade de negócio |
| C75 | Reagendamento pelo app na mesma rota de criação | NÃO ADR | Estrutural, Evidente | regra ou funcionalidade de negócio |
| C76 | Relatório de faltas por comando | NÃO ADR | Estrutural, Evidente | regra ou funcionalidade de negócio |
| C77 | Limites de tempo e tentativas dos jobs de lembrete | NÃO ADR | Estrutural | ajuste ou procedimento operacional |
| C78 | Remoção do MailHog do ambiente local | NÃO ADR | Estrutural, Evidente | ambiente de desenvolvimento ou teste |
| C80 | Migrations e seed executados na subida do contêiner | NÃO ADR | Estrutural | ajuste ou procedimento operacional |
| C81 | Lembrete também para agendamento confirmado | NÃO ADR | Estrutural, Evidente | correção de regra |
| C82 | Banco separado para testes no contêiner local | NÃO ADR | Estrutural, Evidente | ambiente de desenvolvimento ou teste |
| C83 | Imagens de contêiner com versão fixa | NÃO ADR | Estrutural, Evidente | gestão de dependências |
