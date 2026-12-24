# ADR-011: Sessões do painel no Redis

- **Status:** Accepted
- **Data:** 2021-08-10
- **Relações:**
  - depends on [ADR-009](ADR-009-producao-na-aws.md)
  - relates to [ADR-004](ADR-004-fila-de-lembretes-no-redis.md)
  - relates to [ADR-010](ADR-010-anexos-no-s3.md)

## Contexto e problema

A sessão do painel era a padrão do Laravel, gravada em arquivo em `storage/framework/sessions` (`docs/ARQUITETURA.md`, seção "Autenticação", 2019-07-03).

Em 2021-08-10, com uma segunda instância da aplicação atrás do balanceador (`contexto/slack/arquitetura.md`, 2021-08-10 09:12), surgiu a reclamação de "gente sendo deslogada do nada" (mesmo canal, 2021-08-10 10:46). Juliana explicou: "trocou de instância, perdeu a sessão" (mesmo canal, 2021-08-10 10:47). A segunda instância foi retirada até a correção (mesmo canal, 2021-08-10 10:50–10:51).

A questão era onde guardar a sessão para que ela valesse em qualquer instância. O problema dos anexos, descoberto na mesma conversa, está na ADR-010.

## Fatores de decisão

- **Mais de uma instância:** com a sessão em arquivo, trocar de instância derrubava o login (`contexto/slack/arquitetura.md`, 2021-08-10 10:47).
- **Infraestrutura disponível:** Rafael lembrou que o Redis "a gente já tem no ElastiCache" (`contexto/slack/arquitetura.md`, 2021-08-10 11:06).

## Opções consideradas

### Sessão no Redis (escolhida)

- Aproveita o Redis e a conexão que já existiam (`contexto/slack/arquitetura.md`, 2021-08-10 11:06 e 11:13).

### Continuar com a sessão em arquivo

- **Descartada** porque a sessão se perdia na troca de instância (`contexto/slack/arquitetura.md`, 2021-08-10 10:47–11:06).

### Outras opções

- Needs Input: que outros lugares para guardar a sessão foram avaliados em 2021-08-10? A conversa só cita o arquivo e o Redis.

## Decisão

Guardar a sessão no Redis, "no mesmo movimento" da ida dos anexos para o S3 (`contexto/slack/arquitetura.md`, 2021-08-10 11:06). A mudança seria "só SESSION_DRIVER=redis", na conexão que já existia (mesmo canal, 2021-08-10 11:13).

O commit `4e96d46` (2021-08-17) troca `file` por `redis` em `SESSION_DRIVER`, no `.env.example`, e no padrão de `config/session.php`. No dia seguinte, Thiago informou "sessão no redis" e as duas instâncias de volta (`contexto/slack/arquitetura.md`, 2021-08-18 08:50).

O chat e o código divergem sobre o alcance da mudança:

- O chat fala só em `SESSION_DRIVER` (`contexto/slack/arquitetura.md`, 2021-08-10 11:13), e a mensagem do commit, só em "sessões no redis" (`4e96d46`, 2021-08-17).
- O diff do mesmo commit troca também `CACHE_DRIVER` e o padrão de `config/cache.php` de `file` para `redis` (`4e96d46`, 2021-08-17).
- Needs Input: por que o cache da aplicação foi para o Redis junto com a sessão em 2021-08-17?

O Redis é o mesmo serviço da fila de lembretes (ADR-004): o postmortem de 2022 descreve "Redis gerenciado (ElastiCache) para fila e sessões" (`docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14). O uso do ElastiCache vem só dessas fontes escritas; o repositório não prova a infraestrutura de produção.

A decisão continua em vigor: no HEAD, `config/session.php` e `.env.example` usam `redis`.

## Consequências

### Positivas

Na data da decisão:

- A mudança ficaria restrita à configuração, sem criar conexão nova (`contexto/slack/arquitetura.md`, 2021-08-10 11:13).

Registradas depois:

- 2021-08-18: com a sessão no Redis e os anexos copiados (ADR-010), as duas instâncias voltaram ao balanceador (`contexto/slack/arquitetura.md`, 2021-08-18 08:50).

### Negativas

Na data da decisão:

- Needs Input: que riscos ou custos de guardar a sessão no Redis eram conhecidos em 2021-08-10?

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `4e96d46` (2021-08-17) | Sessão e cache passam de `file` para `redis`. A mensagem só cita as sessões. |
| arquivo | `config/session.php` (HEAD) | `redis` como padrão da sessão. |
| arquivo | `config/cache.php` (HEAD) | `redis` como padrão do cache. |
| arquivo | `.env.example` (HEAD) | `SESSION_DRIVER=redis` e `CACHE_DRIVER=redis`. |
| rastro | `contexto/slack/arquitetura.md` (2021-08-10) | Problema, causa e decisão. |
| rastro | `contexto/slack/arquitetura.md` (2021-08-18) | Sessão no Redis e volta das duas instâncias. |
| rastro | `docs/postmortems/2022-04-12-deploy-travado.md` | Redis gerenciado usado para fila e sessões. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | Sessão em arquivo antes da mudança. |
