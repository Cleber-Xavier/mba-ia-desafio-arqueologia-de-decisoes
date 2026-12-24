# Prompts da Fase 1 (inventário de evidências)

Copiados como foram aprovados. O agente recebeu, antes do primeiro, só a pasta de trabalho e a instrução de usar apenas ferramentas locais.

## Prompt 1: inventário

```text
Você é um arqueólogo de software. Reconstrua, só com evidências, as mudanças
técnicas relevantes do sistema Horalis entre 2019 e 2025.

FONTES (nesta ordem)
1. contexto/LEIA-ME.md e depois todo o restante de contexto/
2. docs/ARQUITETURA.md e docs/postmortems/
3. git log completo, do mais antigo ao mais novo, e git show dos commits relevantes
4. O código no HEAD, para confirmar o que ainda existe
Não use o README.md da raiz: ele é o enunciado do trabalho, não uma fonte.

SAÍDA: um único arquivo, docs/adrs/mapeamento/inventario.md, em português, com:

A. Candidatos, em ordem cronológica. Para cada um:
   - Título neutro e uma única decisão. Se duas escolhas puderem ser
     desfeitas separadamente, são dois candidatos.
   - Data (AAAA-MM-DD) e a fonte dessa data
   - Commits: hash curto, data e o que o diff mostra
   - Arquivos: caminhos existentes no HEAD ou no histórico (diga qual)
   - Rastros: arquivo, data/hora e autor
   - Motivo: o que a fonte diz, ou "Needs Input: <o que falta saber>"
   - Alternativas: só as citadas nas fontes, ou "Needs Input: <o que falta saber>"
   - Consequências registradas nas fontes
   - Situação no HEAD: vigente, alterada, substituída ou removida, com prova
   - 3 Es: estrutural, evidente e estável, com sim/não e uma frase cada
   - Classificação: ADR, NÃO ADR ou LIMÍTROFE
B. Relações entre candidatos (supersedes, amends, depends on, relates to),
   cada uma com a evidência que a sustenta
C. Divergências: fonte x fonte e fonte x código, mostrando os dois lados,
   sem escolher um
D. Afirmações das fontes que o código do HEAD não confirma

REGRAS
- Commit prova o que mudou e quando, não o porquê. Não deduza motivo a partir
  de mensagem de commit, de diff ou de boas práticas.
- Não complete lacunas com conhecimento geral. Sem fonte, é Needs Input.
- Inclua também o que foi testado, revertido, corrigido ou só configurado:
  a classificação decide depois, a omissão não.
- Não escreva ADRs, não dê opinião e não sugira melhorias.
- Não altere nenhum outro arquivo e não faça commit.

ANTES DE TERMINAR
- Rode git cat-file -e em todos os hashes citados.
- Rode git log main --oneline -- <caminho> em todos os caminhos citados.
- Informe quantos hashes e caminhos verificou e o que precisou corrigir.
```

## Prompt 2: correção, ao mesmo agente

```text
Corrija docs/adrs/mapeamento/inventario.md. Mantenha as evidências e altere
só o que está abaixo.

1. 3 Es: use as definições do curso e reavalie TODOS os candidatos.
   - Estrutural: afeta como o sistema é construído ou integrado.
   - Evidente: outros desenvolvedores precisarão entender o porquê no futuro.
     Falta de registro do motivo NÃO torna a decisão menos evidente: é Needs Input.
   - Estável: tende a durar meses ou anos, não semanas.
   Não são ADR: provas de conceito, hotfixes, formatadores, upgrades de
   manutenção e ajustes operacionais (timeout, tentativas).
2. Datas: use apenas datas escritas em uma fonte ou de um commit. Se a fonte diz
   "ontem" ou "na sexta", use a data da mensagem e explique. Revise todas.
3. Motivos: se a fonte descreve a regra, mas não o porquê, é Needs Input.
   Revise todos os campos Motivo, começando pelo C71.
4. Agrupamento: não apague candidatos. Acrescente a seção "E. Conjunto proposto
   de ADRs", com 8 a 16 itens, juntando os candidatos que respondem à mesma
   pergunta de arquitetura. Para cada item: candidatos incluídos, data, e por
   que formam uma só decisão. Liste os que ficaram de fora e o E que falhou.
5. Atualize índice, contagens e relações. Refaça as verificações de hash e
   caminho e liste tudo o que mudou de classificação, data ou motivo.
```
