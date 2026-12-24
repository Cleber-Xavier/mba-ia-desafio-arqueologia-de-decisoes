# Prompt da Fase 7 (README do processo)

Copiado como foi aprovado. O agente é novo e recebeu antes só a pasta de trabalho e a instrução de usar apenas ferramentas locais.

```text
Substitua o README.md da raiz pela história deste trabalho, em português e em
primeira pessoa: quem conta é o Cleber, que conduziu a IA. O leitor é o
avaliador do desafio.

BASE: docs/adrs/mapeamento/diario.md, os arquivos prompts-fase-*.md da mesma
pasta, git log a partir de 683762f e os documentos entregues. O README.md atual é
o enunciado: use-o só para saber o que é exigido.

COMO O TRABALHO FOI DIVIDIDO (seja fiel a isto)
- Claude, no aplicativo (modelo Opus 5.6): propôs o plano e os prompts, revisou
  as saídas contra as fontes e escreveu os scripts de verificação.
- Agentes do Claude, um novo por etapa e sem o contexto das anteriores: escreveram
  o inventário, as ADRs, o índice, o HLD e os diagramas, em cópias isoladas.
- Eu: aprovei ou ajustei cada prompt, tomei as decisões e fiz todos os commits.
- Do curso: as regras do gerador de ADRs e as seções do prompt de HLD, adaptadas.
- PlantUML 1.2026.10, para compilar os C4.

SEÇÕES
1. O desafio: 3 a 5 linhas, com link para o enunciado original em
   https://github.com/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/blob/683762ff17c93179b597bb06c703a80d82d82d06/README.md
2. O que foi entregue e por onde começar: tabela com cada parte, o link e o que
   procurar nela, na ordem de leitura sugerida, começando por
   docs/adrs/README.md. Diga que o diagrama de relações está no índice, não em
   cada ADR.
3. Ferramentas de IA e o papel de cada uma: tabela.
4. Como conduzi a investigação: a ordem das fontes e das fases, com o commit de
   cada uma, e o ciclo de cada etapa (prompt aprovado, agente novo, revisão,
   correção, commit).
5. Prompts: dois na íntegra, em bloco de código e copiados sem alteração: o do
   inventário (Fase 1, prompt 1) e o de correção do lote 1 (Fase 2). Uma frase
   antes de cada um diz por que ele importa. Links para os demais.
6. Erros da IA que peguei: 5, cada um com o que a IA escreveu, a evidência que
   denunciou (arquivo e data, ou hash) e a correção. Inclua: a definição
   inventada de "evidente"; as datas que nenhuma fonte traz; o Needs Input que
   sugeria a resposta; o hotfix de fuso descrito pela metade; e a fila no Redis
   com o motivo do SQS. Diga quando o próprio agente apontou o erro.
7. Decisões que foram minhas: as do diário, com o porquê. No fuso horário, conte
   que dois agentes discordavam.
8. Como verificar: os comandos do avaliador e o script verificar_adrs.py, com o
   resultado. Diga o que o script não verifica.
9. Limites: o que ficou como Needs Input ou "Não documentado", e que a aplicação
   não foi executada.

Mostre a imagem do C2 (docs/c4/horalis-c2.png) na seção 2.

REGRAS
- Só conte o que o diário, os prompts ou os commits provam. Não invente
  sentimentos, tempo gasto, dificuldades ou números.
- Não diga que escrevi sozinho o que a IA escreveu, nem que a IA decidiu o que eu
  decidi.
- Conte os números você mesmo (ADRs, relações, Needs Input, riscos).
- Tom simples e direto. Sem elogio próprio. Entre 150 e 300 linhas.
- Não altere outros arquivos e não faça commit.

ANTES DE TERMINAR
- Compare os dois prompts com os arquivos de origem, por script: têm de ser iguais.
- Confira cada hash, link e caminho.
- Percorra os 5 critérios de aceite do README no enunciado e diga onde cada um é
  atendido.
```
