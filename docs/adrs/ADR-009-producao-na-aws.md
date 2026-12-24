# ADR-009: Produção na AWS, com banco e Redis gerenciados

- **Status:** Accepted
- **Data:** 2021-06-07
- **Relações:** relates to [ADR-004](ADR-004-fila-de-lembretes-no-redis.md)

## Contexto e problema

A produção nasceu em uma VPS contratada por Rafael Lima, que cuidava do servidor (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02). Nginx, PHP-FPM, PostgreSQL e cron ficavam na mesma máquina (`docs/ARQUITETURA.md`, seção "Infraestrutura", 2019-07-03). Em 2020, o time decidiu pôr também Redis e worker na VPS (`contexto/slack/arquitetura.md`, 2020-02-12 10:21–10:25).

Em 2021-06-07, Rafael registrou que a migração tinha terminado (`contexto/slack/arquitetura.md`, 09:35). A mensagem diz "na sexta", sem escrever o dia; por isso, a data desta ADR é a da mensagem, não a da decisão.

- Needs Input: quando, e por quem, a ida para a AWS foi decidida?

## Fatores de decisão

- Needs Input: por que a produção saiu da VPS, e por que a escolha foi a AWS? A mensagem de 2021-06-07 só informa a conclusão.
- Needs Input: por que o Postgres e o Redis passaram a serviços gerenciados?

## Opções consideradas

### AWS, com RDS e ElastiCache (escolhida)

- É o destino que a mensagem de Rafael registra (`contexto/slack/arquitetura.md`, 2021-06-07 09:35).

### Outras opções

- Needs Input: que outras opções de hospedagem foram avaliadas antes da migração?

## Decisão

Levar a produção da VPS para a AWS: "RDS, ElastiCache, aplicação e worker rodando lá" (`contexto/slack/arquitetura.md`, 2021-06-07 09:35). A mesma mensagem avisa que a VPS seria desligada no dia 30.

O postmortem de 2022 descreve o resultado: Postgres gerenciado (RDS) em uma instância, Redis gerenciado (ElastiCache) para fila e sessões, duas instâncias da aplicação atrás de um balanceador e um contêiner de worker (`docs/postmortems/2022-04-12-deploy-travado.md`, seção "Contexto da infraestrutura", 2022-04-14). A segunda instância é posterior à migração: foi anunciada em 2021-08-10, retirada no mesmo dia e estava de volta em 2021-08-18 (`contexto/slack/arquitetura.md`, 2021-08-10 09:12 e 10:51; 2021-08-18 08:50).

- Needs Input: em quais serviços da AWS a aplicação e o worker passaram a rodar?

O repositório não prova essa infraestrutura, porque não tem definição dela nem no HEAD nem no histórico. Ele mostra só o fim da VPS: os scripts de deploy, cron e supervisor saíram em `cad4e26` (2021-06-08).

Quanto à relação com a ADR-004, o SQS foi descartado em 2020 porque o sistema não estava na AWS, e Rafael disse que reveria a escolha "se um dia a gente for pra lá" (`contexto/slack/arquitetura.md`, 2020-02-12 10:18–10:19). A lacuna sobre essa revisão está marcada na ADR-004.

Segundo as fontes, a decisão continuava em vigor nos últimos registros: 2022-04-14 para o ElastiCache (`docs/postmortems/2022-04-12-deploy-travado.md`) e 2024-02-07 para o RDS (`contexto/slack/arquitetura.md`, 09:40).

## Consequências

### Positivas

Na data da decisão:

- Needs Input: que benefícios eram esperados da ida para a AWS?

Registradas depois:

- 2021-08-10: o Redis que já existia no ElastiCache pôde receber as sessões do painel (`contexto/slack/arquitetura.md`, 2021-08-10 11:06).
- 2022-05-03: a DPO registrou que o banco na AWS estava com criptografia de disco ativada e que isso "é bom e deve continuar", embora não bastasse para proteger CPF e notas clínicas (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 2).

### Negativas

Na data da decisão:

- Needs Input: que custos ou riscos da ida para a AWS eram conhecidos na época?

Registradas depois:

- 2022-05-20: o limite de conexões do RDS "já é uma preocupação hoje" (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção b).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `69b2887` (2021-05-11) | Configuração "para rodar atrás do load balancer". Não prova a infraestrutura de produção. |
| commit | `cad4e26` (2021-06-08) | Remoção dos scripts da VPS, um dia depois do registro. |
| arquivo | `scripts/deploy.sh`, `scripts/crontab` e `scripts/supervisor/horalis-worker.conf`, só no histórico (removidos em `cad4e26`) | Como a VPS era operada. |
| rastro | `contexto/slack/arquitetura.md` (2021-06-07) | Conclusão da migração e serviços em uso. |
| rastro | `contexto/slack/arquitetura.md` (2020-02-12) | Redis e worker na VPS e escolha da fila fora da AWS. |
| rastro | `contexto/slack/arquitetura.md` (2021-08-10, 2021-08-18 e 2024-02-07) | Segunda instância e uso do ElastiCache e do RDS depois da migração. |
| rastro | `docs/postmortems/2022-04-12-deploy-travado.md` | Infraestrutura descrita em abril de 2022. |
| rastro | `contexto/atas/2022-05-20-reuniao-tenancy.md` | Preocupação com o limite de conexões do RDS. |
| rastro | `contexto/emails/2022-05-03-dpo-criptografia.md` | Criptografia de disco no banco da AWS. |
| rastro | `contexto/atas/2019-04-02-kickoff-tecnico.md` e `docs/ARQUITETURA.md` | Hospedagem anterior, em uma VPS. |
