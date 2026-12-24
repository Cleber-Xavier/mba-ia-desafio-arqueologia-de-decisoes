# Diário do processo

## Fase 1: inventário de evidências (2026-12-23)

**Como foi:** agente sem contexto, em clone isolado, sem ver a análise prévia. A revisão usou scripts próprios (hashes, caminhos, datas e citações) e leitura contra as fontes.

**Arquivos:** `inventario-v1.md` (primeira saída), `inventario.md` (corrigido), `prompts-fase-1.md`.

### Erros da IA na v1

| Nº | Erro | Evidência que denunciou | Correção |
|---|---|---|---|
| 1 | Definiu "evidente" como "está escrita em alguma fonte além do commit" | Aula 8 do capítulo 5: evidente é o que outros desenvolvedores precisarão entender. O evento de status (`8aad4ed`) caiu para limítrofe por falta de rastro | Definição do curso no prompt 2; falta de motivo vira Needs Input |
| 2 | Datas que nenhuma fonte traz: 2021-06-04 e 2021-08-09 | Script: não existem em commit nem em rastro. Deduzidas de "terminou na sexta" e "subi ontem" | Data da mensagem: 2021-06-07 e 2021-08-10 |
| 3 | 33 candidatos a ADR para um limite de 16 | WhatsApp, fallback e Cloud API em três ADRs | Seção E, com agrupamento |
| 4 | Meilisearch como limítrofe | `contexto/slack/geral.md`, 2023-05-09: "é teste. duas semanas" | NÃO ADR |
| 5 | Motivo do fallback para SMS deduzido | O Slack de 2023-09-12 descreve a regra, não o porquê | Needs Input |

Os erros 1 e 3 vieram em parte do prompt 1: citou os 3 Es sem definir e pediu separação sem limite.

### O que restou na v2

- C05 (VPS) e C12 (disco local) falham em "evidente" por terem sido substituídas, mas C06 (schema por clínica) também foi e passou. O critério não foi aplicado por igual. Não muda o conjunto final.
- A seção E é a proposta do agente, não a lista final.

## Fase 2, lote 1: ADRs 001 a 005 (2026-12-24)

**Como foi:** agente novo, sem contexto da Fase 1, em clone isolado. Os scripts (hashes, caminhos, datas, links e citações) não acharam falha na v1; os erros abaixo saíram da leitura contra as fontes.

### Erros da IA na v1

| Nº | ADR | Erro | Evidência que denunciou | Correção |
|---|---|---|---|---|
| 1 | 005 | Afirmou que a conversa não registra nenhuma limitação da interface | `contexto/slack/arquitetura.md`, 2020-03-10 10:27: "um canal pra todo mundo, configurado no .env" | Limitação registrada, com a citação |
| 2 | 002 e 005 | Sugeriu alternativas dentro do próprio Needs Input: manter o Vue e usar as notificações do Laravel | Nenhuma fonte cita essas opções como cogitadas | Perguntas neutras |
| 3 | 001 | Atribuiu à escolha do PostgreSQL o erro de 3 horas nos lembretes | `contexto/slack/geral.md`, 2022-11-08: a causa foi a comparação feita no comando | Item retirado |
| 4 | 001 | Listou a ida para o RDS como consequência positiva | `contexto/slack/arquitetura.md`, 2021-06-07: só informa a mudança | Item retirado |
| 5 | 002, 003 e 005 | Incluiu itens fora da decisão: microsserviço de 2020, data em que os schemas foram apagados e um defeito do job em `850b301` | Não são consequências dessas decisões | Itens retirados |
| 6 | 003 e 004 | Apresentou "Um banco por clínica" como opção de 2019 e deixou a 004 sem a relação com a 005 | A opção só aparece na ata de 2022-05-20 | Título neutro e relação nas duas pontas |

O erro 6 veio em parte do prompt 1, que pediu a relação só na ADR 005. Ao aplicar a regra de consequências, o agente retirou por conta própria outros cinco itens sem ligação direta com a decisão.

### Decisões do Cleber

- **ADR 001, opções consideradas:** decidi retirar a frase que citava SQLite, MySQL e SQL Server. Eles aparecem no `config/database.php` de `c5c258b`, mas nenhuma fonte diz que foram comparados com o PostgreSQL. O agente tinha deixado o ponto em aberto.
- **ADRs 005 e 006:** decidi manter a interface `CanalLembrete` e o SMS via Twilio em ADRs separadas, porque são duas decisões.
- **Comparações de mercado:** decidi deixá-las fora da entrega, em um guia de estudo à parte. Nas ADRs só entram alternativas citadas nas fontes.

**Pendente:** o link da ADR 003 para a ADR 013 só passa a funcionar quando o lote 3 for escrito.

## Fase 2, lote 2: ADRs 006 a 011 (2026-12-24)

**Como foi:** agente novo, sem contexto do lote 1. Os seis erros do lote anterior viraram regras no prompt, e nenhum motivo inventado apareceu na v1.

### Pontos corrigidos na v1

| Nº | ADR | Ponto | Por que estava errado | Correção |
|---|---|---|---|---|
| 1 | 009 | Citava "dois sinais de aperto" na VPS e avisava que nenhuma fonte os liga à AWS | Sugere o motivo e depois o nega | Parágrafo retirado |
| 2 | 007 | GraphQL em "Opções consideradas" | `docs/ARQUITETURA.md` (2019) previa GraphQL, mas a conversa de 2021-02-17 não o cita | Passou para o contexto, com um Needs Input |
| 3 | 008 | Cinco itens sobre como a API identifica a clínica | O assunto é das ADRs 003 e 013 | Um parágrafo |
| 4 | 001, 007, 008 e 011 | Needs Input genérico, só para preencher a seção | Esconde as perguntas que importam | Blocos retirados; de 33 para 24 marcações nessas ADRs e nas demais do lote |
| 5 | 009 | Manutenção do RDS em 2024 como consequência, e falta das duas instâncias | `contexto/slack/arquitetura.md`, 2024-02-07, não liga a manutenção à decisão; o postmortem descreve as instâncias | Item retirado e instâncias incluídas |
| 6 | 009 | "A fila foi para o Redis porque o sistema não estava na AWS" | `contexto/slack/arquitetura.md`, 2020-02-12 10:18: esse foi o motivo para descartar o SQS | Frase corrigida; o próprio agente apontou o erro ao revisar |

O ponto 3 veio em parte do prompt, que pediu esses fatos na ADR 008. O ponto 4 já existia na ADR 001 e tinha passado na revisão do lote 1.

**Erro da Fase 1 achado agora:** o inventário citava o Slack às 10:48 de 2021-08-10 (C45), horário que não existe. O certo é 10:47, já corrigido em `inventario.md`.

**Pendente:** o link da ADR 006 para a ADR 015 só passa a funcionar quando o lote 3 for escrito.

## Fase 2, lote 3: ADRs 012 a 015 (2026-12-24)

**Como foi:** agente novo, com as regras dos dois lotes anteriores. O prompt não contou a divergência sobre o motivo da unificação do banco; o agente a encontrou sozinho, em um Slack de mais de um ano depois da decisão.

### Pontos corrigidos na v1

| Nº | ADR | Ponto | Por que estava errado | Correção |
|---|---|---|---|---|
| 1 | 013 | Adotou a ata porque Helena não estava na reunião, sem tratar do "sim" de Thiago em 2023 | `contexto/atas/2022-05-20-reuniao-tenancy.md` lista Thiago entre os participantes | Argumento completo: o que a ata registra dele e o que a resposta confirma |
| 2 | 013 | Detalhes da execução: contagem do comando, ordem dos dias e janela única | Não são da decisão e escondiam a divergência principal | Itens retirados |
| 3 | 015 | Nomes dos BSPs e aceite no app | Não explicam a decisão | Itens retirados |
| 4 | 015 | "O paciente sem aceite continuaria a receber SMS" como consequência negativa | `contexto/slack/geral.md`, 2023-09-12 10:01, descreve isso como a regra | Item retirado |
| 5 | 003 | Evidência dizia que o schema era escolhido só pelo usuário logado | `e75f608` passou a ler também o `X-Clinica` | Linha completada |

### Decisões do Cleber

- **ADR 015 emenda também a ADR 005:** decidi aceitar a relação proposta pelo agente, porque `16d93d2` acrescentou `aceita()` à interface que a ADR 005 definiu.

## Fase 3: verificação das 15 ADRs (2026-12-24)

O script `verificar_adrs.py` confere numeração, ordem das datas, status, seções, hashes, caminhos, citações, links e relações nas duas pontas. Resultado: nenhum erro. Para provar que ele detecta falhas, uma cópia recebeu seis erros de propósito, e todos foram acusados.

O script não avalia motivos. Os erros mais graves das três levas só apareceram na leitura contra as fontes.

## Fase 4: índice das ADRs (2026-12-24)

**Como foi:** agente novo. A tabela e o diagrama saíram certos na v1: 15 ADRs iguais aos metadados e 13 setas, uma por par, conferidas por script. Os erros estavam na lista de candidatos descartados.

### Pontos corrigidos na v1

| Nº | Candidato | Ponto | Evidência | Correção |
|---|---|---|---|---|
| 1 | Lembrete adiantado | Dizia que o hotfix mudou só o cálculo do "agora" | O diff de `81c9949` também passa a selecionar clínica por clínica, com filtro por `tenant_id` | Fato corrigido |
| 2 | Sentry | Ficou fora por ser chamado em um só ponto do código | Twilio (`app/Lembretes/Canais/SmsTwilio.php`) e S3 (`app/Anexos/ArmazenamentoAnexos.php`) também ficam em uma classe cada, e têm ADR | Argumento trocado pelo efeito no sistema |
| 3 | Casos discutíveis | Texto hesitante, com "falha fraca" três vezes | A lista existe para mostrar o julgamento | Rótulo único e conclusão firme |
| 4 | Agenda e ADR 008 | Apontava problemas do sistema | O enunciado manda riscos para o HLD | Retirado e anotado para o HLD |

### Decisões do Cleber

- **Fuso por clínica:** decidi manter fora das ADRs. É um requisito não funcional: gravar e comparar horários no fuso de cada clínica é uma condição que qualquer desenho teria de cumprir. Dois agentes, em fases diferentes, tinham classificado o caso como ADR. A regra vai para o HLD.

## Fase 5: HLD (2026-12-24)

**Como foi:** agente novo. O prompt apontou as áreas de risco, mas não os riscos já anotados nas fases anteriores, para comparar as duas listas depois. A revisão não achou erro de fato nos pontos conferidos no código.

**O que o agente achou e a análise anterior não tinha:** login do painel sem limite de tentativas, papel do usuário sem verificação, WhatsApp aceito e não entregue que não vira SMS, CPF na URL da busca e feriados móveis que param em 2020. Os cinco foram conferidos no código.

### Pontos corrigidos na v1

| Nº | Ponto | Evidência | Correção |
|---|---|---|---|
| 1 | Sentry fora do diagrama, embora citado nas integrações | `app/Exceptions/Handler.php` | Incluído |
| 2 | Faltava o risco da conversão dos dados antigos | `contexto/atas/2022-05-20-reuniao-tenancy.md` deixa a confirmação pendente | Incluído como não confirmado, sem afirmar que não foi feito |
| 3 | O risco do proxy não contava o histórico | `69b2887` configurou, `40d1dc9` apagou | Evidência completada |
| 4 | 23 riscos com o mesmo peso | Vazamento entre clínicas ao lado de feriado desatualizado | Três grupos, do mais grave ao menos grave, em 17 linhas |

## Fase 6: diagramas C4 (2026-12-24)

**Como foi:** agente novo, um nível por vez, cada um compilado antes do seguinte. O `plantuml.jar` é o da página oficial de releases, versão 1.2026.10. O comando do avaliador, `-checkonly "docs/c4/*.puml"`, termina com código 0 nos três; com um arquivo quebrado de propósito, em uma pasta de teste, ele acusou o erro.

**Revisão:** containers, caminhos e relações conferidos no código e na configuração, e as três imagens abertas para checar a leitura. Não houve segunda rodada: a v1 foi aceita.

**Limites registrados nos próprios diagramas:** os containers são os do `docker-compose.yml`; a produção vem do postmortem de 2022-04-14. S3 e Sentry aparecem como HTTP(S), porque o esquema depende do endpoint e do DSN, que o repositório não fixa.

### Decisões do Cleber

- **Imagens PNG:** decidi incluir uma imagem de cada nível em `docs/c4/`, porque o GitHub não desenha arquivos `.puml`. As imagens foram geradas da versão final dos arquivos.

## Fase 7: README e conferência final (2026-12-24)

**Como foi:** agente novo, com o diário, os prompts e os commits como base. A revisão conferiu os prompts citados contra os arquivos de origem, os hashes, os links e os números. O Claude fez três ajustes: o complemento sobre o fuso entre os prompts, a linha da fase 7 e a menção de que o próprio README começou com um agente.

**Decisão do Cleber:** README em primeira pessoa.

**Conferência final:** os critérios de aceite do enunciado foram percorridos um a um, com os comandos do fluxo do avaliador.
