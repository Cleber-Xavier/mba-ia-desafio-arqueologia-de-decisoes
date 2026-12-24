# Prompts da Fase 2 (escrita das ADRs)

Copiados como foram aprovados. O agente é outro, sem contexto da Fase 1, e recebeu antes só a pasta de trabalho e a instrução de usar apenas ferramentas locais.

## Lote 1, prompt 1: ADRs 001 a 005

```text
Escreva 5 ADRs do sistema Horalis, em português, no formato MADR, uma por
arquivo, em docs/adrs/. Elas registram decisões passadas: não avalie se foram
boas nem sugira mudanças.

BASE: docs/adrs/mapeamento/inventario.md (candidatos entre parênteses). Ele é um
índice, não a prova: abra cada fonte e cada commit antes de citar. Se o
inventário e a fonte divergirem, vale a fonte, e você me avisa.
Não use o README.md da raiz, o diario.md nem o inventario-v1.md.

ADRs DESTE LOTE
- ADR-001-postgresql-como-banco-de-dados.md (C04). Data 2019-04-01. Accepted
- ADR-002-monolito-laravel-com-blade.md (C01, C02, C03). Data 2019-04-02. Accepted
- ADR-003-um-schema-por-clinica.md (C06). Data 2019-04-02. Superseded
- ADR-004-fila-de-lembretes-no-redis.md (C17, C18). Data 2020-02-12. Accepted
- ADR-005-interface-canal-de-lembrete.md (C23). Data 2020-03-10. Accepted

RELAÇÕES (só estas; se achar outra com evidência, relate, não inclua)
- ADR-003 depends on ADR-001
- ADR-003 superseded by ADR-013 (ADR-013-schema-unico-com-tenant-id.md,
  que será escrita em outro lote)
- ADR-005 relates to ADR-004

ESTRUTURA DE CADA ARQUIVO
# ADR-NNN: Título
- **Status:** (em inglês)
- **Data:** AAAA-MM-DD
- **Relações:** termo em inglês + link relativo, ou "nenhuma"
## Contexto e problema
## Fatores de decisão
## Opções consideradas (inclua por que cada uma foi descartada)
## Decisão
## Consequências
### Positivas
### Negativas
## Evidências
Tabela: tipo (commit, arquivo ou rastro) | referência | o que prova.
Pelo menos um hash e um caminho. Em arquivo que não existe mais no HEAD,
escreva "só no histórico" e o commit que o removeu.

REGRAS
- Todo motivo, alternativa e consequência traz a fonte na própria frase
  (arquivo e data, ou hash). Sem fonte, não entra.
- O que as fontes não respondem fica como "Needs Input: <pergunta específica>",
  no lugar em que a resposta estaria. Isso inclui opções e consequências.
- Mensagem de commit e diff provam o que mudou, não o motivo.
- Separe o que se sabia na data da decisão do que só apareceu depois. Uma
  consequência posterior entra com a data em que foi registrada.
- Se duas fontes divergirem sobre o motivo, mostre as duas, diga qual adotou
  e por quê.
- Uma decisão por ADR. A escolha do canal SMS e do Twilio não é da ADR-005.
- Sem blocos de código. Entre 40 e 100 linhas por arquivo.
- Não altere outros arquivos e não faça commit.

ANTES DE TERMINAR
- git cat-file -e em cada hash; git log main --oneline -- <caminho> em cada caminho.
- Confira cada citação entre aspas contra a fonte.
- Relate: lacunas marcadas, divergências achadas e pontos em que o inventário
  estava errado ou incompleto.
```

## Lote 1, prompt 2: correção, ao mesmo agente

```text
Corrija as ADRs 001 a 005. Altere só o que está abaixo.

1. Needs Input não sugere resposta: a pergunta não pode citar alternativa,
   tecnologia ou motivo que nenhuma fonte associe àquela decisão. Revise todos,
   começando por "manter o Vue" (002) e "sistema de notificações do próprio
   Laravel" (005).
2. Consequência só entra se a fonte a liga à decisão da ADR. Revise todas:
   - 001: retire o erro de fuso de 2022 e a ida para o RDS.
   - 002: retire a pergunta sobre o microsserviço de agenda.
   - 003: retire a pergunta sobre quando os schemas foram apagados.
   - 005: retire o item sobre lembrete_enviado_em sem e-mail.
   Ajuste a tabela de evidências ao que restar.
3. 005, consequências negativas na data da decisão: releia o Slack de
   2020-03-10 10:25 a 10:27 e registre a limitação que está lá. Só afirme que
   uma fonte "não registra" algo depois de reler o trecho inteiro.
4. 003: em "Opções consideradas", troque o título "Um banco por clínica" por
   "Outras opções", mantendo o Needs Input e a menção ao registro de 2022.
5. 004: acrescente "relates to ADR-005", com link.

Refaça as verificações de hash, caminho e citação e liste tudo o que mudou.
```
