# ADR-015: Lembretes por WhatsApp, com SMS como fallback

- **Status:** Accepted
- **Data:** 2023-09-12
- **Relações:**
  - amends [ADR-005](ADR-005-interface-canal-de-lembrete.md)
  - amends [ADR-006](ADR-006-sms-pelo-twilio.md)
  - depends on [ADR-005](ADR-005-interface-canal-de-lembrete.md)

## Contexto e problema

O SMS era o canal padrão dos lembretes desde `ecca671` (2020-03-16), decisão registrada na ADR-006. Naquele ano, Helena Duarte já tinha avisado que "um dia vai ter WhatsApp" (`contexto/slack/arquitetura.md`, 2020-03-10 10:22). Em 2023-09-12, Rafael Lima anunciou o WhatsApp como canal principal em todas as clínicas e apresentou os números de um piloto (`contexto/slack/geral.md`, 2023-09-12 10:00–10:02).

A questão desta ADR é por quais canais o lembrete sai, em que ordem, e como o sistema se liga ao WhatsApp. A interface dos canais está na ADR-005, e a escolha do SMS e do Twilio, na ADR-006.

## Fatores de decisão

- **Faltas:** no piloto, com 40 clínicas em julho e agosto, as faltas caíram "de 18% pra 11%", e Rafael atribuiu os 18% ao SMS (`contexto/slack/geral.md`, 2023-09-12 10:02 e 10:18).
- **Integração simples:** para Rafael, a Cloud API direta "ficou simples", com um template aprovado e uma chamada HTTP por lembrete (`contexto/slack/geral.md`, 2023-09-12 10:25).
- Needs Input: por que o SMS foi mantido como segundo canal? O chat só descreve a regra (`contexto/slack/geral.md`, 2023-09-12 10:00–10:01).

O chat e o código divergem sobre o piloto:

- O chat diz que ele ocorreu em julho e agosto, com 40 clínicas (`contexto/slack/geral.md`, 2023-09-12 10:02).
- O primeiro código de WhatsApp no repositório é de 2023-09-05 (`174d1ba`), e o histórico não tem seleção de clínicas para o canal.
- Needs Input: como as mensagens do piloto foram enviadas em julho e agosto de 2023?

## Opções consideradas

### WhatsApp pela Cloud API da Meta, com SMS como fallback (escolhida)

- Teve menos faltas que o SMS no piloto (`contexto/slack/geral.md`, 2023-09-12 10:02 e 10:18), e a integração direta ficou simples (mesmo canal, 2023-09-12 10:25).

### Ficar só no SMS

- Thiago Fonseca perguntou, no dia do anúncio, por que não continuar assim, "já que funcionava" (`contexto/slack/geral.md`, 2023-09-12 10:15).
- **Descartada**, segundo Rafael, porque o SMS "é o 18% do piloto", é caro por mensagem e o paciente o lê muito menos que o WhatsApp (mesmo canal, 2023-09-12 10:18).

### WhatsApp por um BSP, empresa intermediária

- Juliana Prado contou que dois foram olhados (`contexto/slack/geral.md`, 2023-09-12 10:24).
- **Descartada** porque os BSPs cobram por mensagem além do preço da Meta, e seria "mais um intermediário guardando dado de paciente" (mesmo canal, 2023-09-12 10:24).

## Decisão

Enviar os lembretes por WhatsApp, direto na Cloud API da Meta, e deixar o SMS "de fallback" (`contexto/slack/geral.md`, 2023-09-12 10:00 e 10:25). O WhatsApp só vai para o paciente com `aceita_whatsapp` marcado; "sem aceite, ou se a mensagem falhar, sai SMS como antes" (mesmo canal, 2023-09-12 10:01).

- Needs Input: por que o aceite do paciente foi exigido para o WhatsApp? O chat traz a regra, sem o motivo.

A implementação veio em três commits: canal `WhatsAppCloud` (`174d1ba`, 2023-09-05), campo de aceite, desmarcado por padrão (`e1dc55f`, 2023-09-06), e cadeia que tenta o WhatsApp e depois o SMS (`16d93d2`, 2023-09-12). No código, a falha que leva ao SMS é um erro na chamada de envio (`app/Lembretes/CanalComFallback.php`). O WhatsApp entrou como "mais uma implementação do `CanalLembrete`" (`contexto/slack/geral.md`, 2023-09-12 10:05). O contrato da ADR-005 mudou: a interface ganhou o método `aceita()`, que informa se o canal pode atender o paciente (`16d93d2`, 2023-09-12).

As fontes divergem sobre a hora da mudança: o anúncio das 10:00 diz "a partir de hoje" (`contexto/slack/geral.md`, 2023-09-12), e o commit que liga a cadeia é das 16:00 do mesmo dia (`16d93d2`). A diferença não muda a decisão nem a data desta ADR.

Fato ligado:

- **E-mail:** a cadeia de `16d93d2` (2023-09-12) não inclui o e-mail, e a classe `EmailCanal` foi apagada em `5b4aca3` (2023-12-05). Needs Input: por que o canal de e-mail foi removido em 2023-12-05?

A decisão continua em vigor: no HEAD, `config/lembretes.php` lista `whatsapp` e `sms`, nessa ordem.

## Consequências

### Positivas

Na data da decisão:

- Menos faltas: nas clínicas do piloto, a taxa tinha caído para 11% (`contexto/slack/geral.md`, 2023-09-12 10:02).

### Negativas

Na data da decisão:

- O envio depende de um template aprovado no gerenciador da Meta (`contexto/slack/geral.md`, 2023-09-12 10:25).
- A Meta também cobra pelo envio, como Juliana indicou ao comparar com os BSPs (`contexto/slack/geral.md`, 2023-09-12 10:24).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `174d1ba` (2023-09-05) | Canal `WhatsAppCloud`, com chamada direta à API da Meta. |
| commit | `e1dc55f` (2023-09-06) | Campo `aceita_whatsapp`, com padrão falso, e opção no cadastro do painel. |
| commit | `16d93d2` (2023-09-12) | Ordem dos canais e cadeia com fallback. |
| commit | `0e38e8f` (2023-09-19) | Testes do SMS sem aceite e na falha do WhatsApp. |
| commit | `5b4aca3` (2023-12-05) | Remoção do canal de e-mail. Não traz motivo. |
| arquivo | `app/Lembretes/CanalComFallback.php` e `app/Lembretes/FabricaDeCanais.php` (HEAD) | Montagem e funcionamento da cadeia. |
| arquivo | `app/Lembretes/Canais/WhatsAppCloud.php` (HEAD) | Exigência do aceite e envio por template. |
| arquivo | `config/lembretes.php` (HEAD) | WhatsApp primeiro e SMS depois. |
| arquivo | `app/Lembretes/Canais/EmailCanal.php`, só no histórico (removido em `5b4aca3`) | Canal de e-mail que existiu até 2023. |
| rastro | `contexto/slack/geral.md` (2023-09-12) | Anúncio, piloto, regra do fallback, alternativas e motivos. |
| rastro | `contexto/slack/arquitetura.md` (2020-03-10) | Aviso de Helena em 2020 sobre o WhatsApp. |
