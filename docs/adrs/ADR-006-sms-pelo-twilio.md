# ADR-006: Lembretes por SMS, com o Twilio como provedor

- **Status:** Accepted
- **Data:** 2020-03-10
- **Relações:**
  - depends on [ADR-005](ADR-005-interface-canal-de-lembrete.md)
  - amended by [ADR-015](ADR-015-whatsapp-com-fallback-para-sms.md)

## Contexto e problema

Os lembretes saíam só por e-mail (`2fb26b9`, 2020-02-13). Em 2020-03-10, Helena Duarte relatou que seis clínicas diziam a mesma coisa, "paciente não lê e-mail", e que na Odonto Vila Mariana as faltas tinham subido para 22% em fevereiro (`contexto/slack/arquitetura.md`, 2020-03-10 10:02–10:03).

A questão desta ADR é por qual canal, e com qual fornecedor, alcançar o paciente que não abre o e-mail. A forma de ligar o job aos canais, tratada na mesma conversa, está na ADR-005.

## Fatores de decisão

- **Faltas:** para Rafael, "ficar só no e-mail não resolve as faltas" (`contexto/slack/arquitetura.md`, 2020-03-10 10:15).
- **Pedido das clínicas:** elas pediam SMS, e muitas pediam também WhatsApp (`contexto/slack/arquitetura.md`, 2020-03-10 10:06).
- **Rapidez:** Juliana avaliou que "sms dá pra fazer rápido" (`contexto/slack/arquitetura.md`, 2020-03-10 10:10).
- **Provedor pronto:** Rafael queria um provedor externo, "não vou inventar nada" (`contexto/slack/arquitetura.md`, 2020-03-10 10:18).

## Opções consideradas

### SMS pelo Twilio (escolhida)

- O SMS era o que as clínicas pediam (`contexto/slack/arquitetura.md`, 2020-03-10 10:06), e Rafael o escolheu porque o e-mail sozinho não resolvia as faltas (mesmo canal, 2020-03-10 10:15).
- O Twilio foi escolhido porque Rafael o viu com "API simples e tem número brasileiro" (`contexto/slack/arquitetura.md`, 2020-03-10 10:18).

### Ficar só no e-mail, com outro texto e outros horários

- Marcos sugeriu mandar 24h antes e de novo 2h antes (`contexto/slack/arquitetura.md`, 2020-03-10 10:12).
- **Descartada** porque o paciente não abre o e-mail, "não é questão de horário", como disse Helena, com a concordância de Rafael (`contexto/slack/arquitetura.md`, 2020-03-10 10:14–10:15).

### WhatsApp

- **Não escolhida naquele momento:** Juliana considerou o WhatsApp oficial "bem burocrático" (`contexto/slack/arquitetura.md`, 2020-03-10 10:10). Helena pediu que o sistema ficasse preparado para ele (mesmo canal, 2020-03-10 10:22).

### Outros provedores de SMS

- Needs Input: que outros provedores de SMS foram avaliados em março de 2020? A conversa de 2020-03-10 só cita o Twilio.

## Decisão

Enviar os lembretes por SMS, "vamos de SMS", usando o Twilio (`contexto/slack/arquitetura.md`, 2020-03-10 10:15–10:18).

A implementação veio em dois commits: a classe `SmsTwilio`, que chama a API HTTP do Twilio (`8aad430`, 2020-03-12), e a troca do canal padrão de `email` para `sms` (`ecca671`, 2020-03-16).

As fontes divergem sobre o alcance da entrada em produção. O chat diz "SMS em produção nas 3 parceiras primeiro", com o resto previsto para a semana seguinte (`contexto/slack/arquitetura.md`, 2020-03-16 11:45). No código, o canal é uma configuração única, sem seleção por clínica (`8aad430`, 2020-03-12; `ecca671`, 2020-03-16). A diferença não muda a decisão nem a data desta ADR.

A decisão foi alterada em 2023-09-12, quando o WhatsApp virou o canal principal e o SMS ficou "de fallback" (`contexto/slack/geral.md`, 2023-09-12 10:00; `16d93d2`). No HEAD, o SMS continua como segundo canal (`config/lembretes.php`), e o provedor ainda é o Twilio (`app/Lembretes/Canais/SmsTwilio.php`).

## Consequências

### Positivas

Na data da decisão:

- O lembrete deixaria de depender só do e-mail, que os pacientes não abriam (`contexto/slack/arquitetura.md`, 2020-03-10 10:14–10:15).

### Negativas

Na data da decisão:

- Needs Input: que custos ou limitações do SMS e do Twilio eram conhecidos em 2020-03-10?

Registradas depois:

- 2020-03-11: cada SMS tem custo, estimado por Marcos em "uns centavos" (`contexto/slack/arquitetura.md`, 2020-03-11 14:12–14:15).
- 2023-09-12: Rafael avaliou que o SMS "é caro por mensagem e paciente lê muito menos que whatsapp" (`contexto/slack/geral.md`, 2023-09-12 10:18).
- 2024-03-12: Thiago relatou instabilidade do provedor, "Twilio estourando timeout direto" (`contexto/slack/arquitetura.md`, 2024-03-12 09:50). O efeito nos jobs está na ADR-004.

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `2fb26b9` (2020-02-13) | Antes, o job enviava só e-mail. |
| commit | `8aad430` (2020-03-12) | Canal `SmsTwilio` e `config/lembretes.php`, ainda com `email` como padrão. |
| commit | `ecca671` (2020-03-16) | Canal padrão passa a `sms`. |
| commit | `16d93d2` (2023-09-12) | Lista de canais com WhatsApp e, depois, SMS. |
| arquivo | `app/Lembretes/Canais/SmsTwilio.php` (HEAD) | Envio pela API do Twilio. |
| arquivo | `config/lembretes.php` (HEAD) | SMS como segundo canal e credenciais do Twilio por variável de ambiente. |
| rastro | `contexto/slack/arquitetura.md` (2020-03-10 a 2020-03-16) | Problema, opções, decisão, custo e entrada em produção. |
| rastro | `contexto/slack/geral.md` (2023-09-12) | Mudança de papel do SMS e avaliação do canal. |
| rastro | `contexto/slack/arquitetura.md` (2024-03-12) | Instabilidade do Twilio. |
