# Prompts da Fase 2 (escrita das ADRs)

Copiados como foram aprovados. Cada lote teve um agente novo, sem contexto dos anteriores, que recebeu antes só a pasta de trabalho e a instrução de usar apenas ferramentas locais.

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

## Lote 2, prompt 1: ADRs 006 a 011

```text
Escreva 6 ADRs do sistema Horalis, em português, no formato MADR, uma por
arquivo, em docs/adrs/. Elas registram decisões passadas: não avalie se foram
boas nem sugira mudanças.

BASE: docs/adrs/mapeamento/inventario.md (candidatos entre parênteses). Ele é um
índice, não a prova: abra cada fonte e cada commit antes de citar. Se
divergirem, vale a fonte, e você me avisa. Não use o README.md da raiz, o
diario.md, os prompts nem o inventario-v1.md.
MODELO: siga a estrutura e o estilo das ADRs 001 a 005, já em docs/adrs/.

ADRs DESTE LOTE
- ADR-006-sms-pelo-twilio.md (C21, C22). Data 2020-03-10. Accepted
- ADR-007-api-rest-com-versao-na-url.md (C29, C30, C31; C48 como fato
  posterior). Data 2021-02-17. Accepted
- ADR-008-autenticacao-da-api-com-sanctum.md (C32; C33 e C59 como fatos
  posteriores). Data 2021-02-17. Accepted
- ADR-009-producao-na-aws.md (C37, C38, C39; C05 como contexto).
  Data 2021-06-07. Accepted
- ADR-010-anexos-no-s3.md (C43, C44; C12 e C42 como contexto).
  Data 2021-08-10. Accepted
- ADR-011-sessoes-no-redis.md (C45; C47 como mudança do mesmo commit).
  Data 2021-08-10. Accepted

RELAÇÕES (só estas; se achar outra com evidência, relate, não inclua)
- 006 depends on 005 | 006 amended by 015
  (ADR-015-whatsapp-com-fallback-para-sms.md, que virá em outro lote)
- 007 depends on 002 | 007 relates to 008
- 009 relates to 004 | 010 relates to 011
- 011 depends on 009 | 011 relates to 004
"relates to" e "amends/amended by" aparecem nas duas ADRs do par. Por isso,
acrescente em ADR-004 as relações com 009 e 011. É a única mudança permitida
nas ADRs existentes.

REGRAS
- Todo motivo, alternativa e consequência traz a fonte na própria frase
  (arquivo e data, ou hash). Sem fonte, não entra.
- Lacuna fica como "Needs Input: <pergunta específica>", no lugar da resposta.
  A pergunta não cita alternativa, tecnologia ou motivo que nenhuma fonte
  associe à decisão.
- Se a fonte descreve a regra, mas não o porquê, é Needs Input.
- Mensagem de commit e diff provam o que mudou, não o motivo.
- Consequência só entra se a fonte a liga à decisão. Defeito de implementação e
  fato de outra decisão não entram.
- Só escreva que uma fonte "não registra" algo depois de reler o trecho inteiro.
- Separe o que se sabia na data do que apareceu depois, com a data do registro.
- Use só datas escritas em uma fonte ou de um commit. "Ontem" ou "na sexta"
  viram a data da mensagem.
- Se duas fontes divergirem, ou a fonte divergir do código, mostre os dois
  lados. Sobre motivo, diga qual fonte adotou e por quê.
- O que só aparece em Slack, ata ou postmortem, como RDS e ElastiCache, é
  atribuído a essa fonte: o repositório não prova a infraestrutura de produção.
- Uma decisão por ADR. A interface CanalLembrete é da 005, não da 006. Sessão é
  da 011, não da 010.
- Sem blocos de código. Entre 40 e 100 linhas por arquivo. Não faça commit.

ANTES DE TERMINAR
- git cat-file -e em cada hash; git log main --oneline -- <caminho> em cada caminho.
- Confira cada citação entre aspas contra a fonte.
- Relate: lacunas marcadas, divergências achadas e erros do inventário.
```

## Lote 2, prompt 2: correção, ao mesmo agente

```text
Corrija as ADRs abaixo. Altere só o que está listado.

1. 009, Contexto: retire o parágrafo dos "dois sinais de aperto" na VPS e a
   evidência que só servia a ele. Não apresente um fato como possível motivo
   para depois dizer que nenhuma fonte o confirma. Procure outros casos nas
   ADRs 006 a 011.
2. 007: retire "API GraphQL" de "Opções consideradas". Leve para o Contexto o
   plano de 2019 (docs/ARQUITETURA.md) e o fato de a conversa de 2021-02-17 não
   o mencionar, com um só Needs Input sobre a mudança de GraphQL para REST.
   Junte as duas perguntas sobre a API ficar no monólito em uma.
3. 008: reduza os "Fatos posteriores" a um parágrafo curto: o X-Clinica existiu
   (2021-02-18) e saiu em 9356b12 (2022-07-12), quando a clínica passou a vir do
   dono do token. Diga que o modelo de isolamento é assunto das ADRs 003 e 013.
   Retire os dois Needs Input desse trecho e ajuste as evidências.
4. Needs Input genérico: em "Consequências", retire o bloco "Registradas depois"
   quando ele só tiver uma pergunta genérica, sem fato ligado. Mantenha os da
   data da decisão. Vale para 006 a 011 e também para a ADR-001.
5. 009: retire a atualização do RDS de 2024 das consequências negativas; ela
   pode ficar só como prova de que o RDS seguia em uso. Inclua na Decisão as
   duas instâncias atrás de um balanceador, descritas no postmortem de 2022.

Refaça as verificações de hash, caminho e citação e liste tudo o que mudou,
com a nova contagem de Needs Input por ADR.
```

## Lote 3, prompt 1: ADRs 012 a 015

```text
Escreva 4 ADRs do sistema Horalis, em português, no formato MADR, uma por
arquivo, em docs/adrs/. Elas registram decisões passadas: não avalie se foram
boas nem sugira mudanças.

BASE: docs/adrs/mapeamento/inventario.md (candidatos entre parênteses). Ele é um
índice, não a prova: abra cada fonte e cada commit antes de citar. Se
divergirem, vale a fonte, e você me avisa. Não use o README.md da raiz, o
diario.md, os prompts nem o inventario-v1.md.
MODELO: siga a estrutura e o estilo das ADRs 001 a 011, já em docs/adrs/.

ADRs DESTE LOTE
- ADR-012-criptografia-de-cpf-e-notas-clinicas.md (C53, C54).
  Data 2022-05-04. Accepted
- ADR-013-schema-unico-com-tenant-id.md (C55; C56 e C59 como implementação).
  Data 2022-05-20. Accepted
- ADR-014-evento-de-mudanca-de-status.md (C61). Data 2022-10-04. Accepted
- ADR-015-whatsapp-com-fallback-para-sms.md (C70, C71, C72; C73 e C74 como
  fatos ligados). Data 2023-09-12. Accepted

RELAÇÕES (só estas; se achar outra com evidência, relate, não inclua)
- 013 supersedes 003 | 013 depends on 012
- 015 amends 006 | 015 depends on 005
As ADRs 003 e 006 já têm o lado delas. Não altere nenhuma ADR existente; se
encontrar erro nelas, relate.

REGRAS
- Todo motivo, alternativa e consequência traz a fonte na própria frase
  (arquivo e data, ou hash). Sem fonte, não entra.
- Lacuna fica como "Needs Input: <pergunta específica>", no lugar da resposta.
  A pergunta não cita alternativa, tecnologia ou motivo que nenhuma fonte
  associe à decisão. Não use pergunta genérica só para preencher seção; as
  exceções são os blocos "Na data da decisão", que o formato exige.
- Se a fonte descreve a regra, mas não o porquê, é Needs Input.
- Não apresente um fato como possível motivo para depois dizer que nenhuma
  fonte o confirma.
- Mensagem de commit e diff provam o que mudou, não o motivo.
- "Opções consideradas" só traz o que a fonte mostra em discussão naquela
  decisão. Todas as opções discutidas entram, com o motivo do descarte.
- O motivo de descartar uma opção não vira motivo de escolher outra.
- Consequência só entra se a fonte a liga à decisão. Defeito de implementação e
  fato de outra decisão não entram.
- Só escreva que uma fonte "não registra" algo depois de reler o trecho inteiro.
- Separe o que se sabia na data do que apareceu depois, com a data do registro.
- Use só datas escritas em uma fonte ou de um commit.
- Se duas fontes divergirem, ou a fonte divergir do código, mostre os dois
  lados. Sobre motivo, procure em TODAS as fontes, inclusive nas posteriores à
  decisão, diga qual adotou e por quê.
- O que só aparece em Slack, ata, e-mail ou postmortem é atribuído a essa fonte.
- Uma decisão por ADR. A interface CanalLembrete é da 005; a escolha do SMS e do
  Twilio, da 006; a criptografia, da 012, não da 013.
- Sem blocos de código. Entre 40 e 100 linhas por arquivo. Não faça commit.

ANTES DE TERMINAR
- git cat-file -e em cada hash; git log main --oneline -- <caminho> em cada caminho.
- Confira cada citação entre aspas contra a fonte.
- Confira se todos os links entre as 15 ADRs funcionam e se supersedes e amends
  aparecem nas duas pontas.
- Relate: lacunas marcadas, divergências achadas e erros do inventário ou das
  ADRs existentes.
```

## Lote 3, prompt 2: correção, ao mesmo agente

```text
Corrija as ADRs abaixo. Altere só o que está listado.

1. 013, divergência de motivo: complete o argumento. Thiago Fonseca participou da
   reunião de 2022 e respondeu "sim" à Helena em 2023. Mostre o que a ata
   registra dele (a economia como efeito colateral previsto) e o que a resposta
   de 2023 confirma de forma expressa (a queda da conta). Mantenha a ata como
   fonte adotada, sem afirmar o que ele pensava.
2. 013, Decisão: retire os itens "Contagem" e "Ordem" e o Needs Input da janela
   única. No item da API, retire o Needs Input. Mantenha as divergências da API e
   dos jobs, e o fato de os testes de isolamento não cobrirem jobs. Ajuste a
   frase que conta as divergências e as evidências.
3. 015: retire o Needs Input sobre os nomes dos BSPs e o item "Aceite no app".
   Mantenha o fato sobre a remoção do e-mail e seu Needs Input.
4. 015, consequências negativas: retire o item do paciente sem aceite.
5. 015 e 005: acrescente "015 amends 005" nas duas pontas, mantendo "015 depends
   on 005". Na 015, diga em uma frase o que mudou no contrato (`16d93d2`).
6. 003, evidências: na linha de DefinirSchemaTenant, acrescente que, desde
   e75f608 (2021-03-04), ele também lia o header X-Clinica.

Confirme que a 013 tem no máximo 95 linhas. Refaça as verificações de hash,
caminho, citação, links e relações nas 15 ADRs e liste tudo o que mudou.
```
