# ADR-005: Interface CanalLembrete entre o job e os canais de envio

- **Status:** Accepted
- **Data:** 2020-03-10
- **Relações:**
  - relates to [ADR-004](ADR-004-fila-de-lembretes-no-redis.md)
  - amended by [ADR-015](ADR-015-whatsapp-com-fallback-para-sms.md)

## Contexto e problema

O job `EnviarLembreteAgendamento` montava e enviava o e-mail diretamente (`2fb26b9`, 2020-02-13). Em 2020-03-10, o time decidiu acrescentar outro canal de envio, e Helena Duarte pediu que o sistema ficasse preparado para mais um: "um dia vai ter WhatsApp, deixa preparado" (`contexto/slack/arquitetura.md`, 2020-03-10 10:22).

A questão desta ADR é como ligar o job aos canais. A escolha do canal novo e do seu fornecedor, feita na mesma conversa, é outra decisão e não é registrada aqui.

## Fatores de decisão

- **Mais de um canal:** o e-mail continuaria a existir ao lado do canal novo, cada um como uma implementação (`contexto/slack/arquitetura.md`, 2020-03-10 10:24).
- **Canal futuro:** o WhatsApp deveria poder entrar depois como "só mais uma" implementação (`contexto/slack/arquitetura.md`, 2020-03-10 10:24).

## Opções consideradas

### Interface `CanalLembrete`, com uma implementação por canal (escolhida)

- Prepara o sistema para o WhatsApp, como Helena pediu (`contexto/slack/arquitetura.md`, 2020-03-10 10:22–10:24).

### Job chamando o fornecedor diretamente

- **Descartada** por Rafael em resposta ao pedido de Helena: "então o job não chama o Twilio direto" (`contexto/slack/arquitetura.md`, 2020-03-10 10:24).

### Outras formas de abstração

- Needs Input: que outras formas de ligar o job aos canais foram avaliadas? A conversa de 2020-03-10 só cita a interface e a chamada direta ao fornecedor.

## Decisão

Criar a interface `CanalLembrete`, com o método `enviar($paciente, $mensagem)`. O job passa a depender dela, e o e-mail vira "só uma implementação dela" (`contexto/slack/arquitetura.md`, 2020-03-10 10:24).

O commit `850b301` (2020-03-10) cria a interface e o `EmailCanal`, e liga os dois em `app/Providers/AppServiceProvider.php`. O código foi além do combinado no chat: a interface já nasceu também com o método `nome()` (`850b301`, 2020-03-10).

A decisão continua em vigor. No HEAD, o job recebe um `CanalLembrete` e não conhece o fornecedor (`app/Jobs/EnviarLembreteAgendamento.php`).

## Consequências

### Positivas

Na data da decisão:

- O WhatsApp poderia entrar como mais uma implementação (`contexto/slack/arquitetura.md`, 2020-03-10 10:24).

Registradas depois:

- 2020-07-08: o envio para o log em desenvolvimento foi feito com outra implementação da interface, `LogCanal`, sem mudar o job (`8e6ba6a`).
- 2023-09-12: o WhatsApp entrou como mais uma implementação, e "quase não mexemos no job" (`contexto/slack/geral.md`, 2023-09-12 10:05). Os commits do canal e da cadeia de envio não alteram o arquivo do job (`174d1ba`, 2023-09-05; `16d93d2`, 2023-09-12).
- 2023-09-12: Juliana Prado resumiu que "a interface de 2020 se pagou" (`contexto/slack/geral.md`, 2023-09-12 10:06).

### Negativas

Na data da decisão:

- A clínica não escolheria o seu canal. Quando Juliana perguntou quem faria a escolha, Rafael respondeu: "por enquanto simples: um canal pra todo mundo, configurado no .env" (`contexto/slack/arquitetura.md`, 2020-03-10 10:25–10:27).

Visíveis no código a partir da implementação, ou depois:

- 2020-03-10: o e-mail perdeu o template próprio em Blade e passou a sair como texto simples, com a mesma mensagem usada por qualquer canal (`850b301`).
- 2023-09-12: o contrato precisou crescer; o método `aceita()` foi incluído na interface e em todas as implementações (`16d93d2`).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `2fb26b9` (2020-02-13) | Antes, o job enviava o e-mail diretamente. |
| commit | `850b301` (2020-03-10) | Criação da interface e do `EmailCanal`; o job passa a depender da interface. |
| commit | `8e6ba6a` (2020-07-08) | `LogCanal` como nova implementação. |
| commit | `174d1ba` (2023-09-05) | `WhatsAppCloud` como nova implementação. |
| commit | `16d93d2` (2023-09-12) | Inclusão de `aceita()` e da cadeia de canais. |
| arquivo | `app/Lembretes/CanalLembrete.php` (HEAD) | Contrato atual: `nome`, `aceita` e `enviar`. |
| arquivo | `app/Jobs/EnviarLembreteAgendamento.php` (HEAD) | O job depende só da interface. |
| arquivo | `app/Providers/AppServiceProvider.php` (HEAD) | Ponto em que a implementação é escolhida. |
| arquivo | `app/Lembretes/Canais/EmailCanal.php`, só no histórico (removido em `5b4aca3`) | Primeira implementação da interface. |
| arquivo | `resources/views/emails/lembrete.blade.php`, só no histórico (removido em `850b301`) | Template de e-mail que existia antes. |
| rastro | `contexto/slack/arquitetura.md` (2020-03-10) | Pedido, motivo, alternativa descartada, decisão e limite de um canal para todas as clínicas. |
| rastro | `contexto/slack/geral.md` (2023-09-12) | Avaliação do time três anos depois. |
