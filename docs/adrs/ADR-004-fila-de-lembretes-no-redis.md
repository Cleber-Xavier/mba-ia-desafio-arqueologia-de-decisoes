# ADR-004: Fila de lembretes no Redis com worker dedicado

- **Status:** Accepted
- **Data:** 2020-02-12
- **Relações:**
  - relates to [ADR-005](ADR-005-interface-canal-de-lembrete.md)
  - relates to [ADR-009](ADR-009-producao-na-aws.md)
  - relates to [ADR-011](ADR-011-sessoes-no-redis.md)

## Contexto e problema

Os lembretes eram enviados por e-mail dentro do comando `lembretes:enviar`, que o cron chamava a cada 10 minutos (`2187466`, 2019-06-04). O envio era síncrono "por enquanto", quando havia três clínicas (`contexto/slack/arquitetura.md`, 2019-06-03 15:42).

Em fevereiro de 2020, uma execução levou 14 minutos. A seguinte começou antes de ela acabar, e as duas pegaram os mesmos agendamentos (`contexto/slack/arquitetura.md`, 2020-02-11 09:15–09:16). A Clínica Movimento reclamou de pacientes que recebiam o lembrete duas ou três vezes (mesmo canal, 2020-02-11 09:14).

## Fatores de decisão

- **Duração do comando:** cada e-mail abria uma conexão SMTP, e o SMTP da VPS ficava lento de tarde (`contexto/slack/arquitetura.md`, 2020-02-11 09:22).
- **Duplicação:** era preciso acabar com a sobreposição sem atrasar os lembretes (`contexto/slack/arquitetura.md`, 2020-02-11 09:31).
- **Carga no banco:** o Postgres já ficava "apertado na VPS de tarde" (`contexto/slack/arquitetura.md`, 2020-02-12 10:15).
- **Infraestrutura disponível:** a produção estava em uma VPS, fora da AWS (`contexto/slack/arquitetura.md`, 2020-02-12 10:18).

## Opções consideradas

### Fila no Redis com worker dedicado (escolhida)

- Juliana apoiou por ser leve (`contexto/slack/arquitetura.md`, 2020-02-12 10:23), e Marcos propôs rodar Redis e worker em contêineres na VPS (mesmo canal, 2020-02-12 10:21).

### Manter o envio síncrono só com `withoutOverlapping`

- **Descartada como solução única:** a execução seguinte seria pulada e os lembretes atrasariam; "resolve a duplicação, não o tempo" (`contexto/slack/arquitetura.md`, 2020-02-11 09:31). A trava entrou junto com a fila (`d79772d`, 2020-02-17).

### Fila com o driver `database`

- Marcos a considerou a mais fácil, por exigir só a tabela de jobs (`contexto/slack/arquitetura.md`, 2020-02-12 10:12).
- **Descartada** por Rafael: o polling e o lock constantes do worker pesariam no Postgres, e havia dúvida sobre em qual schema a tabela ficaria (`contexto/slack/arquitetura.md`, 2020-02-12 10:15–10:16).

### Fila no SQS

- **Descartada** porque o sistema não estava na AWS: "não vou abrir conta na aws só pra ter fila" (`contexto/slack/arquitetura.md`, 2020-02-12 10:18–10:19).

## Decisão

Tirar o envio de dentro do comando e usar "redis + worker dedicado". O comando passa a se chamar `lembretes:enfileirar`, só seleciona o que deve sair e despacha um job por lembrete, na fila `notificacoes` (`contexto/slack/arquitetura.md`, 2020-02-12 10:25–10:26).

A implementação veio em três commits: Redis e worker (`e4cf1d5`, 2020-02-12), job e conexão de fila `redis` (`2fb26b9`, 2020-02-13) e troca do comando (`d79772d`, 2020-02-17). As fontes divergem sobre a hora da entrada em produção: o chat diz "fila no ar" às 09:40 de 2020-02-17 (`contexto/slack/arquitetura.md`), mas o commit que troca o comando é das 16:10 do mesmo dia (`d79772d`). A diferença não muda a decisão nem a data desta ADR.

A decisão continua em vigor no HEAD (`config/queue.php` e `docker-compose.yml`).

## Consequências

### Positivas

Na data da decisão:

- O comando deixaria de enviar e só selecionaria e despacharia os lembretes (`contexto/slack/arquitetura.md`, 2020-02-12 10:25).

Registradas depois:

- 2020-02-17: enfileirar passou a levar 3 segundos (`contexto/slack/arquitetura.md`, 2020-02-17 11:20).
- 2020-02-18: nenhuma reclamação de lembrete duplicado desde a véspera (`contexto/slack/arquitetura.md`, 2020-02-18 09:05).
- 2022-04-12: jobs de lembrete que falharam no incidente puderam ser reprocessados (`docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14).

### Negativas

Na data da decisão:

- Um serviço novo na VPS, que o driver `database` dispensaria (`contexto/slack/arquitetura.md`, 2020-02-12 10:12 e 10:21).
- Risco de despachar o mesmo lembrete duas vezes se o worker atrasasse, o que pedia uma trava própria (`contexto/slack/arquitetura.md`, 2020-02-12 10:28).

Registradas depois:

- 2024-03-12: com o provedor de SMS instável, jobs ficaram presos e alguns lembretes se repetiram, porque o worker encerrava o job antes do timeout dele (`contexto/slack/arquitetura.md`, 2024-03-12 09:50–09:52).
- Needs Input: a escolha entre Redis e SQS foi revista na ida para a AWS, concluída em junho de 2021? Rafael tinha previsto essa revisão (`contexto/slack/arquitetura.md`, 2020-02-12 10:19), e a mensagem que registra a migração cita o ElastiCache, sem falar da revisão (mesmo canal, 2021-06-07 09:35).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `2187466` (2019-06-04) | Envio síncrono anterior, a cada 10 minutos. |
| commit | `e4cf1d5` (2020-02-12) | Serviços `redis` e `worker` no compose e configuração do supervisor para a VPS. |
| commit | `2fb26b9` (2020-02-13) | Job na fila `notificacoes` e conexão padrão `redis`. |
| commit | `d79772d` (2020-02-17) | Troca de `lembretes:enviar` por `lembretes:enfileirar`, com `withoutOverlapping`. |
| arquivo | `app/Jobs/EnviarLembreteAgendamento.php` (HEAD) | O job continua na fila `notificacoes`. |
| arquivo | `app/Console/Commands/EnfileirarLembretes.php` (HEAD) | O comando só seleciona e despacha. |
| arquivo | `config/queue.php` e `docker-compose.yml` (HEAD) | Redis como padrão e worker em contêiner próprio. |
| arquivo | `app/Console/Commands/EnviarLembretes.php`, só no histórico (removido em `d79772d`) | Comando síncrono substituído. |
| arquivo | `scripts/supervisor/horalis-worker.conf`, só no histórico (removido em `cad4e26`) | Worker mantido pelo supervisor na VPS. |
| rastro | `contexto/slack/arquitetura.md` (2020-02-11 a 2020-02-18) | Problema, opções, decisão e primeiros resultados. |
| rastro | `contexto/slack/arquitetura.md` (2021-06-07 e 2024-03-12) | Ida para a AWS e problema com o tempo limite dos jobs. |
| rastro | `docs/postmortems/2022-04-12-deploy-travado.md` | Reprocessamento dos jobs em 2022. |
