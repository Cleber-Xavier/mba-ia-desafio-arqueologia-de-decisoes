# ADR-014: Evento interno para a mudança de status do agendamento

- **Status:** Accepted
- **Data:** 2022-10-04
- **Relações:** nenhuma

## Contexto e problema

Até 2022-10-04, dois pontos do código mudavam o status do agendamento, cada um gravando o campo diretamente: o painel (`a465cf8`, 2019-04-30) e o cancelamento pela API (`b267361`, 2021-03-17). Nesse dia, `8aad4ed` criou o evento `AgendamentoStatusAlterado` e fez os dois pontos passarem por um mesmo método.

A decisão só aparece nos commits. As conversas, atas e e-mails de `contexto/`, o postmortem de 2022-04-14 e `docs/ARQUITETURA.md` não mencionam o evento. Por isso, a data desta ADR é a do commit.

## Fatores de decisão

- Needs Input: que necessidade levou Marcos Teixeira a criar o evento em 2022-10-04? O commit `8aad4ed` mostra a mudança, sem o motivo.

## Opções consideradas

### Evento disparado pelo model `Agendamento` (escolhida)

- É a solução que o commit implementa (`8aad4ed`, 2022-10-04).

### Outras opções

- Needs Input: alguma outra forma de tratar a mudança de status foi avaliada antes de `8aad4ed` e, se foi, por que foi descartada?

## Decisão

Concentrar a mudança de status no método `alterarStatus` do model `Agendamento`, que grava o novo valor e dispara o evento `AgendamentoStatusAlterado` com o agendamento e o status anterior. Se o status não muda, nada é gravado nem disparado (`8aad4ed`, 2022-10-04).

O evento nasceu sem listener. O primeiro veio dois dias depois e registra a mudança no log (`9c5c3ab`, 2022-10-06).

A decisão continua em vigor. No HEAD, `app/Providers/EventServiceProvider.php` liga o evento a dois listeners, e as mudanças de status do painel e da API usam `alterarStatus` (`app/Http/Controllers/AgendamentoController.php` e `app/Http/Controllers/Api/V1/AgendamentoController.php`). O reagendamento pelo app, criado em `09c6423` (2024-01-16), também cancela o agendamento anterior por esse método.

## Consequências

### Positivas

Na data da decisão:

- Needs Input: que benefícios eram esperados do evento em 2022-10-04?

Visíveis no código depois da implementação:

- 2022-10-06: o registro no log entrou como listener, sem alterar o model nem os controllers (`9c5c3ab`).
- 2023-11-14: a lista de espera passou a reagir ao cancelamento com um segundo listener, também sem alterar o model `Agendamento` nem os controllers (`3f24942`). A mensagem do commit diz que ele "avisa a lista de espera"; o diff preenche `avisado_em` e grava no log, sem enviar mensagem ao paciente.

### Negativas

Na data da decisão:

- Needs Input: que riscos ou custos do evento eram conhecidos em 2022-10-04?

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `a465cf8` (2019-04-30) | Mudança de status no painel, com gravação direta. |
| commit | `b267361` (2021-03-17) | Cancelamento pela API, com gravação direta. |
| commit | `8aad4ed` (2022-10-04) | Evento, método `alterarStatus` e teste do disparo. Não traz motivo. |
| commit | `9c5c3ab` (2022-10-06) | Primeiro listener, que grava no log. |
| commit | `3f24942` (2023-11-14) | Segundo listener, para a lista de espera. |
| commit | `09c6423` (2024-01-16) | Reagendamento pelo app usa `alterarStatus`. |
| arquivo | `app/Events/AgendamentoStatusAlterado.php` (HEAD) | Dados que o evento carrega. |
| arquivo | `app/Models/Agendamento.php` (HEAD) | Ponto em que o evento é disparado. |
| arquivo | `app/Providers/EventServiceProvider.php` (HEAD) | Ligação do evento aos dois listeners. |
| arquivo | `app/Listeners/RegistrarMudancaDeStatus.php` e `app/Listeners/AvisarListaEspera.php` (HEAD) | O que cada listener faz. |
