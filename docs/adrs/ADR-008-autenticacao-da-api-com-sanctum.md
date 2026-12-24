# ADR-008: Autenticação da API com tokens do Sanctum

- **Status:** Accepted
- **Data:** 2021-02-17
- **Relações:** relates to [ADR-007](ADR-007-api-rest-com-versao-na-url.md)

## Contexto e problema

Em julho de 2019, só a equipe da clínica tinha login, por e-mail e senha com sessão em arquivo, e os pacientes não acessavam o sistema (`docs/ARQUITETURA.md`, seções "Visão geral" e "Autenticação", 2019-07-03). Com o app do paciente, a API precisava de uma forma de autenticação (`contexto/slack/arquitetura.md`, 2021-02-17 10:00–10:20).

A questão era como autenticar o paciente e conseguir derrubar o acesso depois. Juliana deu dois casos: "paciente perde o celular, clínica bloqueia o paciente" (`contexto/slack/arquitetura.md`, 2021-02-17 10:24).

## Fatores de decisão

- **Revogação:** era preciso conseguir derrubar o token (`contexto/slack/arquitetura.md`, 2021-02-17 10:24).
- **Simplicidade:** para Rafael, contornar a revogação com blacklist ou refresh seria reinventar "sessão em cima de jwt" (`contexto/slack/arquitetura.md`, 2021-02-17 10:27).
- **Dependências:** o Sanctum é oficial do Laravel, "menos uma dependência de terceiro" (`contexto/slack/arquitetura.md`, 2021-02-17 10:28).

## Opções consideradas

### Tokens opacos do Sanctum (escolhida)

- O token fica guardado no banco, e "revogar é apagar a linha" (`contexto/slack/arquitetura.md`, 2021-02-17 10:27).

### JWT com `tymon/jwt-auth`

- Beatriz propôs o pacote, que usava no emprego anterior (`contexto/slack/arquitetura.md`, 2021-02-17 10:20).
- **Descartada** porque "jwt stateless é chato de revogar" (`contexto/slack/arquitetura.md`, 2021-02-17 10:24). Beatriz sugeriu blacklist no cache ou token curto com refresh, e Rafael respondeu que isso seria reinventar a sessão (mesmo canal, 2021-02-17 10:25–10:27).

### Outras opções

- Needs Input: que outras formas de autenticação foram avaliadas? A conversa de 2021-02-17 só cita JWT e Sanctum.

## Decisão

Autenticar a API com o Sanctum, "com um token por dispositivo" (`contexto/slack/arquitetura.md`, 2021-02-17 10:30).

O pacote entrou em `4381c6b` (2021-03-02), e o login do paciente por token, em `e75f608` (2021-03-04). A decisão continua em vigor: no HEAD, as rotas de horários e agendamentos exigem `auth:sanctum` (`routes/api.php`).

O chat e o código divergem em um ponto. A conversa fala em um token por dispositivo e em revogar apagando a linha (`contexto/slack/arquitetura.md`, 2021-02-17 10:27–10:30). O código dá ao token o nome do dispositivo, que é opcional, mas cria um novo a cada login sem apagar o anterior (`e75f608`, 2021-03-04), e o HEAD não tem rota de revogação (`routes/api.php`; `app/Http/Controllers/Api/V1/AuthController.php`).

Fato posterior: em 2021-02-18, ficou definido que o app mandaria a clínica no header `X-Clinica` (`contexto/slack/arquitetura.md`, 2021-02-18 15:20). O header saiu em `9356b12` (2022-07-12), quando a clínica passou a vir do dono do token. O modelo de isolamento das clínicas é assunto das ADRs 003 e 013.

## Consequências

### Positivas

Na data da decisão:

- O token poderia ser revogado com a remoção de uma linha do banco (`contexto/slack/arquitetura.md`, 2021-02-17 10:27).
- O projeto teria uma dependência de terceiro a menos (`contexto/slack/arquitetura.md`, 2021-02-17 10:28).

### Negativas

Na data da decisão:

- Needs Input: que limitações ou custos do Sanctum eram conhecidos em 2021-02-17?

Registradas depois:

- 2021-02-18: por guardar tokens no banco, foi preciso definir em qual schema a tabela `personal_access_tokens` ficaria (`contexto/slack/arquitetura.md`, 2021-02-18 15:12).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `4381c6b` (2021-03-02) | Instalação do Sanctum e tabela de tokens nas migrations da clínica. |
| commit | `e75f608` (2021-03-04) | Login do paciente, token com nome do dispositivo e leitura do `X-Clinica`. |
| commit | `9356b12` (2022-07-12) | Remoção do header; `auth:sanctum` passa a rodar antes da identificação da clínica. |
| arquivo | `routes/api.php` (HEAD) | Rotas protegidas por `auth:sanctum`. |
| arquivo | `app/Http/Controllers/Api/V1/AuthController.php` (HEAD) | Emissão do token, com nome de dispositivo opcional. |
| arquivo | `app/Http/Middleware/IdentificarTenant.php` (HEAD) | Clínica obtida do usuário autenticado. |
| arquivo | `app/Http/Middleware/IdentificarTenantPorCabecalho.php`, só no histórico (removido em `9356b12`) | Leitura do `X-Clinica` até a remoção. |
| rastro | `contexto/slack/arquitetura.md` (2021-02-17 e 2021-02-18) | Problema, alternativa, decisão e uso do header. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | Autenticação que existia antes do app. |
