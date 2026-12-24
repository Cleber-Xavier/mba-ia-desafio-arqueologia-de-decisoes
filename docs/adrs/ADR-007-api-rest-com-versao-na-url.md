# ADR-007: API REST do app do paciente com versão na URL

- **Status:** Accepted
- **Data:** 2021-02-17
- **Relações:**
  - depends on [ADR-002](ADR-002-monolito-laravel-com-blade.md)
  - relates to [ADR-008](ADR-008-autenticacao-da-api-com-sanctum.md)

## Contexto e problema

Em 2021-02-17, Rafael Lima e Beatriz Nogueira fecharam o escopo da primeira versão do app do paciente: ver horários livres, marcar, ver os agendamentos e cancelar (`contexto/slack/arquitetura.md`, 2021-02-17 10:00). O sistema só tinha telas Blade, e Beatriz precisava de uma API (mesmo canal, 2021-02-17 10:02–10:03).

Em 2019, o plano para o app do paciente era consumir uma API GraphQL (`docs/ARQUITETURA.md`, seção "Próximos passos", 2019-07-03). A conversa de 2021-02-17 não menciona esse plano.

- Needs Input: por que o estilo da API passou do GraphQL planejado em 2019 para REST? A proposta de REST foi aceita sem justificativa do estilo (`contexto/slack/arquitetura.md`, 2021-02-17 10:10 e 10:30).

A questão desta ADR é onde essa API fica, que estilo segue e como o contrato evolui. A autenticação, fechada na mesma conversa, está na ADR-008.

## Fatores de decisão

- **Versões antigas do app em uso:** não dá para forçar a atualização de um app de loja, e "tem paciente que vai ficar meses com a versão velha instalada" (`contexto/slack/arquitetura.md`, 2021-02-17 10:10).
- **Contrato estável:** por isso, "a gente não pode quebrar contrato" (`contexto/slack/arquitetura.md`, 2021-02-17 10:11).
- **Operação simples:** a versão deveria ser fácil de ver no log e de rotear (`contexto/slack/arquitetura.md`, 2021-02-17 10:15).
- Needs Input: por que a API ficou no mesmo monólito, e que outros lugares foram avaliados? O chat só informa o lugar, `routes/api.php` (`contexto/slack/arquitetura.md`, 2021-02-17 10:03).

## Opções consideradas

### API REST no monólito, com a versão na URL (escolhida)

- A versão na URL "é mais fácil de enxergar no log e de rotear", e no app muda só a URL base (`contexto/slack/arquitetura.md`, 2021-02-17 10:15).

### Versão no header

- Marcos perguntou se ela não seria mais correta (`contexto/slack/arquitetura.md`, 2021-02-17 10:13).
- **Descartada** pela facilidade da URL no log e no roteamento; Rafael fechou com "vai de URL. simples" (`contexto/slack/arquitetura.md`, 2021-02-17 10:15–10:16).

## Decisão

Criar a API no mesmo monólito, em `routes/api.php`, no estilo REST e sob `/api/v1` (`contexto/slack/arquitetura.md`, 2021-02-17 10:03 e 10:30). Uma mudança grande vira `/api/v2`, "e a v1 continua viva até o pessoal atualizar" (mesmo canal, 2021-02-17 10:11).

O prefixo `v1` entrou com o login (`e75f608`, 2021-03-04), seguido por horários (`c1f87bc`, 2021-03-09), agendamentos (`5d1b376`, 2021-03-11) e cancelamento (`b267361`, 2021-03-17). A API foi anunciada em produção em 2021-03-24 (`contexto/slack/arquitetura.md`, 10:05).

Fato posterior: a regra de não quebrar contrato e o código divergem.

- O chat diz que o contrato não pode quebrar e que mudança grande vira v2 (`contexto/slack/arquitetura.md`, 2021-02-17 10:11).
- O código mudou o formato do agendamento na própria v1: `profissional_id` e `servico_id` saíram da resposta e deram lugar aos objetos `profissional` e `servico` (`5da94bb`, 2021-10-05). Antes, a lista de agendamentos já tinha passado a vir em páginas de 20 (`1cd87ff`, 2021-07-13).
- Needs Input: por que o formato mudou na v1 em 2021-10-05, e versões do app já instaladas foram afetadas?

A decisão continua em vigor: no HEAD, todas as rotas da API estão sob `v1` (`routes/api.php`).

## Consequências

### Positivas

Na data da decisão:

- A versão ficaria visível no log e simples de rotear, e o app só precisaria da URL base (`contexto/slack/arquitetura.md`, 2021-02-17 10:15).

Registradas depois:

- 2023-08-01: o app 3.0 continuou em `/api/v1`, "não precisou de v2" (`contexto/slack/arquitetura.md`, 2023-08-01 14:30).

### Negativas

Na data da decisão:

- Se houvesse uma v2, a v1 teria de continuar no ar até os pacientes atualizarem o app (`contexto/slack/arquitetura.md`, 2021-02-17 10:11).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `e75f608` (2021-03-04) | Prefixo `v1` e primeira rota da API. |
| commit | `c1f87bc`, `5d1b376`, `b267361` | Rotas de horários, agendamentos e cancelamento. |
| commit | `1cd87ff` (2021-07-13), `5da94bb` (2021-10-05) | Mudanças na resposta da v1. Não trazem motivo. |
| arquivo | `routes/api.php` (HEAD) | Rotas sob `v1`, no mesmo projeto do painel. |
| arquivo | `app/Http/Resources/AgendamentoResource.php` (HEAD) | Formato atual, com os objetos `profissional` e `servico`. |
| rastro | `contexto/slack/arquitetura.md` (2021-02-17) | Necessidade da API, proposta, alternativa e decisão. |
| rastro | `contexto/slack/arquitetura.md` (2021-03-24 e 2023-08-01) | Entrada em produção e uso da v1 pelo app 3.0. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | Plano anterior de uma API GraphQL. |
