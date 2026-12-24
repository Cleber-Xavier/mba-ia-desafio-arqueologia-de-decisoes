# Arqueologia de decisões da Horalis: como conduzi a IA

Sou o Cleber. Este README conta como reconstruí, com agentes de IA, as decisões de arquitetura da Horalis e o retrato do sistema de hoje. A base é o [diário do processo](docs/adrs/mapeamento/diario.md), os prompts guardados e os commits.

## 1. O desafio

A Horalis é um SaaS de agendamento para clínicas, no ar desde 2019, e nenhuma das suas decisões de arquitetura foi registrada como decisão.
O trabalho era reconstruí-las a partir do código, do histórico do git e de rastros incompletos (atas, um e-mail, Slack, um postmortem), e descrever o sistema atual, sem inventar nada.
O que as fontes não respondem tinha de aparecer como lacuna, e não como palpite.
O texto completo está no [enunciado original](https://github.com/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/blob/683762ff17c93179b597bb06c703a80d82d82d06/README.md).

## 2. O que foi entregue e por onde começar

A tabela segue a ordem de leitura que sugiro.

| Ordem | Parte | O que procurar |
|---|---|---|
| 1 | [Índice das ADRs](docs/adrs/README.md) | A linha do tempo das 15 ADRs, o diagrama Mermaid de relações, o que vale hoje e os 10 candidatos que não viraram ADR, com o E que falhou em cada um. |
| 2 | [ADR-013](docs/adrs/ADR-013-schema-unico-com-tenant-id.md) e [ADR-003](docs/adrs/ADR-003-um-schema-por-clinica.md) | A única substituição do conjunto. As duas registram fontes que divergem sobre o motivo e dizem qual foi adotada e por quê. |
| 3 | [As demais ADRs](docs/adrs/) | Em cada uma: metadados, opções consideradas, consequências, marcações Needs Input e a tabela de evidências no fim. |
| 4 | [HLD](docs/HLD.md) | O sistema no HEAD: containers, fluxos, dados, rotas e 17 riscos com evidência, em três grupos de gravidade. |
| 5 | C4: [C1](docs/c4/horalis-c1.puml), [C2](docs/c4/horalis-c2.puml) e [C3](docs/c4/horalis-c3.puml) | Contexto, containers e componentes. Imagens: [C1](docs/c4/horalis-c1.png), [C2](docs/c4/horalis-c2.png) e [C3](docs/c4/horalis-c3.png). |
| 6 | [Diário](docs/adrs/mapeamento/diario.md) e [pasta de mapeamento](docs/adrs/mapeamento/) | Os erros de cada fase, as minhas decisões, os prompts, o inventário e o script de verificação. |

O diagrama de relações está só no índice, e não em cada ADR. Nas ADRs, as relações aparecem nos metadados, com link: são 14, entre 13 pares de ADRs. O diagrama tem 13 setas, porque o par 015 e 005 tem duas relações no mesmo rótulo.

O C2 mostra os containers de hoje e o protocolo de cada relação:

![Diagrama C4 de nível 2: containers da Horalis](docs/c4/horalis-c2.png)

## 3. Ferramentas de IA e o papel de cada uma

| Quem ou o quê | Papel |
|---|---|
| Claude, no aplicativo (modelo Opus 5.6) | Propôs o plano e os prompts, revisou as saídas contra as fontes e escreveu os scripts de verificação. |
| Agentes do Claude, um novo por etapa e sem o contexto das anteriores | Escreveram o inventário, as ADRs, o índice, o HLD, os diagramas e a primeira versão deste README, em cópias isoladas do repositório. |
| Eu | Aprovei ou ajustei cada prompt, tomei as decisões da seção 7 e fiz todos os commits. |
| Material do curso | As regras do gerador de ADRs e as seções do prompt de HLD, adaptadas. |
| PlantUML 1.2026.10 (não é IA) | Compilou os três diagramas C4. |

As adaptações principais:

- **ADRs:** status e Needs Input em inglês, data no formato AAAA-MM-DD e pelo menos um commit citado em cada uma.
- **HLD:** o prompt do curso é uma entrevista. As seções ficaram, e as respostas passaram a vir do código.
- **C4:** o gerador do curso parte de um FDD, que este repositório não tem. O agente recebeu o HLD no lugar, com a ordem de conferir tudo no código.

## 4. Como conduzi a investigação

**Ordem das fontes.** O inventário leu primeiro `contexto/`, a começar pelo `LEIA-ME.md`. Depois vieram `docs/ARQUITETURA.md` e o postmortem, o `git log` do mais antigo ao mais novo e, por fim, o código no HEAD. Nas ADRs, o inventário serviu de índice, não de prova: o agente tinha de abrir cada fonte antes de citá-la. No HLD a ordem se inverteu: o código primeiro.

**Ordem das fases.** Cada fase usou o resultado da anterior:

| Fase | O que produziu | Commit | Prompts |
|---|---|---|---|
| 1 | Inventário de evidências, com os candidatos a ADR | `0f2d73b` (2026-12-23) | [fase 1](docs/adrs/mapeamento/prompts-fase-1.md) |
| 2, lote 1 | ADRs 001 a 005 | `f7e4532` (2026-12-24) | [fase 2](docs/adrs/mapeamento/prompts-fase-2.md) |
| 2, lote 2 | ADRs 006 a 011 | `c35629a` (2026-12-24) | [fase 2](docs/adrs/mapeamento/prompts-fase-2.md) |
| 2, lote 3, e 3 | ADRs 012 a 015 e verificação das 15 por script | `139f2f0` (2026-12-24) | [fase 2](docs/adrs/mapeamento/prompts-fase-2.md) |
| 4 | Índice das ADRs | `f786d00` (2026-12-24) | [fase 4](docs/adrs/mapeamento/prompts-fase-4.md) |
| 5 | HLD | `90d6960` (2026-12-24) | [fase 5](docs/adrs/mapeamento/prompts-fase-5.md) |
| 6 | Diagramas C4 | `2f6bd91` (2026-12-24) | [fase 6](docs/adrs/mapeamento/prompts-fase-6.md) |
| 7 | Este README e a conferência final | o commit que traz este arquivo | [fase 7](docs/adrs/mapeamento/prompts-fase-7.md) |

**O ciclo de cada etapa** foi este:

1. **Prompt aprovado.** O Claude propunha o prompt, e eu aprovava ou ajustava.
2. **Agente novo.** Ele recebia o prompt sem o contexto das etapas anteriores.
3. **Revisão.** A saída era conferida contra as fontes, por script e por leitura.
4. **Correção.** Um segundo prompt, ao mesmo agente, listava só o que mudar.
5. **Commit.** Eu fechava a etapa com um commit, junto com o diário.

A fase 3 foi só verificação, sem prompt. Nas fases 6 e 7 não houve rodada de correção com o agente: a primeira versão foi aceita, e no README o Claude fez três ajustes pequenos. Os erros de um lote viravam regras no prompt do lote seguinte.

## 5. Prompts

Os dois primeiros abaixo estão na íntegra, copiados sem alteração. O Claude os propôs, e eu os aprovei antes do envio. O terceiro é o trecho que a minha decisão acrescentou a um prompt já aprovado.

**Inventário (fase 1, prompt 1).** Importa porque fixou a ordem das fontes e a regra de que commit prova o que mudou, não o porquê:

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

**Correção do lote 1 (fase 2).** Importa porque trata do erro que os scripts não acharam: texto com fonte citada, mas que sugere ou atribui o que a fonte não diz:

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

**Complemento da correção do índice (fase 4, prompt 2).** Importa porque mudou o resultado: o agente tratava o fuso por clínica como um caso discutível, e eu decidi que é um requisito não funcional:

```text
Complemento, decidido pelo responsável pela entrega:
6. Fuso por clínica: a conclusão passa a ser que se trata de um requisito não
   funcional: o sistema precisa gravar e comparar horários no fuso de cada
   clínica. É uma condição que qualquer desenho teria de cumprir, e não uma
   escolha entre desenhos; por isso falha no Estrutural. Diga que a regra fica
   descrita no HLD (docs/HLD.md, ainda por escrever: cite sem link). Deixe claro
   que essa classificação é deste README, não de uma fonte da Horalis. Mantenha
   os fatos e o argumento a favor.
```

Os demais prompts estão em [fase 1](docs/adrs/mapeamento/prompts-fase-1.md), [fase 2](docs/adrs/mapeamento/prompts-fase-2.md), [fase 4](docs/adrs/mapeamento/prompts-fase-4.md), [fase 5](docs/adrs/mapeamento/prompts-fase-5.md), [fase 6](docs/adrs/mapeamento/prompts-fase-6.md) e [fase 7](docs/adrs/mapeamento/prompts-fase-7.md).

## 6. Erros da IA que peguei

São cinco casos dos que estão no [diário](docs/adrs/mapeamento/diario.md). Eles apareceram na revisão que conduzi com o Claude; no quinto, foi o próprio agente que apontou o erro. Os dois primeiros podem ser vistos na [primeira versão do inventário](docs/adrs/mapeamento/inventario-v1.md), que guardei. Dos outros três, o registro é o diário e os prompts de correção, porque só a versão corrigida foi para o commit.

### 6.1. Uma definição inventada de "evidente"

- **O que a IA escreveu:** no inventário, "evidente" era a escolha que "está escrita em alguma fonte além do commit".
- **O que denunciou:** a aula 8 do capítulo 5 define evidente como o que outros desenvolvedores precisarão entender. Pela regra inventada, o evento de mudança de status (`8aad4ed`, 2022-10-04) caiu para limítrofe, só por não ter rastro.
- **Correção:** o segundo prompt trouxe as definições do curso e mandou reavaliar todos os candidatos. Falta de motivo passou a ser Needs Input, e o evento virou a [ADR-014](docs/adrs/ADR-014-evento-de-mudanca-de-status.md). Parte da falha foi do prompt 1, que citou os 3 Es sem defini-los.

### 6.2. Datas que nenhuma fonte traz

- **O que a IA escreveu:** 2021-06-04 para a ida à AWS e 2021-08-09 para a segunda instância.
- **O que denunciou:** um script não achou essas datas em nenhum commit nem rastro. Elas foram deduzidas de "terminou na sexta" e "subi ontem", em `contexto/slack/arquitetura.md` (2021-06-07 e 2021-08-10).
- **Correção:** passou a valer a data da mensagem, 2021-06-07 e 2021-08-10. A [ADR-009](docs/adrs/ADR-009-producao-na-aws.md) avisa que a data dela é a da mensagem, não a da decisão.

### 6.3. Needs Input que sugeria a resposta

- **O que a IA escreveu:** nas ADRs 002 e 005, a própria pergunta citava uma alternativa: manter o Vue e usar o sistema de notificações do Laravel.
- **O que denunciou:** nenhuma fonte mostra essas opções em discussão. Sobre o Vue, só existe a remoção, em `92b00f0` (2019-04-01). Na conversa sobre os canais, `contexto/slack/arquitetura.md` (2020-03-10) só traz a interface e a chamada direta ao fornecedor.
- **Correção:** as perguntas ficaram neutras ([ADR-002](docs/adrs/ADR-002-monolito-laravel-com-blade.md) e [ADR-005](docs/adrs/ADR-005-interface-canal-de-lembrete.md)), e a regra entrou nos prompts dos lotes 2 e 3.

### 6.4. O hotfix de fuso descrito pela metade

- **O que a IA escreveu:** no índice, que a correção do lembrete adiantado tinha mudado só o cálculo do "agora".
- **O que denunciou:** o diff de `81c9949` (2022-11-08), em `app/Console/Commands/EnfileirarLembretes.php`. Ele também passa a selecionar clínica por clínica, com filtro por `tenant_id`.
- **Correção:** o fato foi completado na [seção 5 do índice](docs/adrs/README.md). A conclusão não mudou: é a correção de um defeito, não uma ADR.

### 6.5. A fila no Redis com o motivo do SQS

- **O que a IA escreveu:** na ADR-009, que a fila foi para o Redis porque o sistema não estava na AWS.
- **O que denunciou:** `contexto/slack/arquitetura.md` (2020-02-12 10:18). Não estar na AWS foi o motivo para descartar o SQS, não para escolher o Redis. Quem apontou o erro foi o próprio agente, ao revisar.
- **Correção:** a frase foi corrigida na [ADR-009](docs/adrs/ADR-009-producao-na-aws.md). O prompt do lote 3 ganhou a regra: "O motivo de descartar uma opção não vira motivo de escolher outra."

## 7. Decisões que foram minhas

| Decisão | Por quê |
|---|---|
| Tirar da [ADR-001](docs/adrs/ADR-001-postgresql-como-banco-de-dados.md) a frase sobre SQLite, MySQL e SQL Server | Eles aparecem em `config/database.php` de `c5c258b` (2019-04-01), mas nenhuma fonte diz que foram comparados com o PostgreSQL. O agente tinha deixado o ponto em aberto. |
| Manter separadas a [ADR-005](docs/adrs/ADR-005-interface-canal-de-lembrete.md) (interface dos canais) e a [ADR-006](docs/adrs/ADR-006-sms-pelo-twilio.md) (SMS pelo Twilio) | São duas decisões. |
| Deixar comparações de mercado fora da entrega | Nas ADRs só entram alternativas citadas nas fontes. |
| Aceitar que a [ADR-015](docs/adrs/ADR-015-whatsapp-com-fallback-para-sms.md) também emenda a ADR-005 | O agente propôs a relação. `16d93d2` (2023-09-12) acrescentou `aceita()` à interface que a ADR-005 definiu. |
| Manter o fuso por clínica fora das ADRs | Explico abaixo. |
| Incluir uma imagem PNG de cada nível do C4 | O GitHub não desenha arquivos `.puml`. |

**O caso do fuso horário.** Dois agentes, em fases diferentes, discordavam da minha posição: classificaram o fuso por clínica como ADR. No [inventário](docs/adrs/mapeamento/inventario.md), ele aparece assim nos candidatos C07 e C10.

Decidi deixá-lo fora porque é um requisito não funcional. Gravar e comparar horários no fuso de cada clínica é uma condição que qualquer desenho teria de cumprir, e não uma escolha entre desenhos. O índice registra o argumento a favor e avisa que a classificação é dele, não de uma fonte da Horalis. A regra está descrita na [seção 10 do HLD](docs/HLD.md).

## 8. Como verificar

Na raiz de um clone completo, com Python 3, Java e o `plantuml.jar`:

```bash
# Histórico do base intacto: código 0
git merge-base --is-ancestor 683762f main; echo $?

# Nada mudou fora da entrega: nenhuma linha
git diff --stat 683762f main -- . ':!docs/adrs' ':!docs/HLD.md' ':!docs/c4' ':!README.md'

# Os três diagramas compilam: código 0
java -jar plantuml.jar -checkonly "docs/c4/*.puml"; echo $?

# As ADRs contra o git e as fontes: código 0
python docs/adrs/mapeamento/verificar_adrs.py
```

Os quatro deram o resultado indicado. O script [verificar_adrs.py](docs/adrs/mapeamento/verificar_adrs.py) lista as relações e informa:

```text
15 ADRs | hashes: 72 | caminhos: 99 | citações: 116 | Needs Input: 40
Nenhum erro.
```

Hashes e caminhos são somados por ADR, então um mesmo item pode contar em mais de uma. O script confere numeração, ordem das datas, status, seções, hashes, caminhos, citações, links e relações nas duas pontas. Para testar o próprio script, uma cópia recebeu seis erros de propósito, e ele acusou todos.

**O que o script não verifica:**

- Se o motivo atribuído a uma decisão está certo. Os erros mais graves das ADRs só apareceram na leitura contra as fontes.
- Se a citação está na fonte indicada ao lado dela. Ele só confirma que o texto existe em algum rastro ou no histórico.
- Se falta alguma decisão, relação ou Needs Input.
- O índice, o HLD, os diagramas e este README. Eles foram conferidos à parte.

## 9. Limites

- **Needs Input:** há 40 marcações, em 14 das 15 ADRs; só a ADR-013 não tem nenhuma. A [ADR-009](docs/adrs/ADR-009-producao-na-aws.md) é a que tem mais, com 7: as fontes não dizem quem decidiu ir para a AWS, quando nem por quê.
- **Decisão só com commits:** o motivo do evento de status ([ADR-014](docs/adrs/ADR-014-evento-de-mudanca-de-status.md)) não aparece em nenhum rastro.
- **"Não documentado" no HLD:** entre outros pontos, os serviços da AWS em que a aplicação roda, a pipeline, backup, rotação de chaves, testes de carga e metas de disponibilidade.
- **Produção:** o repositório não a define. O que o HLD e o C2 contam vem de registros do time, com data, e nenhuma fonte confirma o estado de hoje. Os containers do C2 são os do `docker-compose.yml`.
- **Conversão para a criptografia:** nenhuma fonte confirma que os dados antigos foram todos convertidos. Está nos riscos do HLD como não confirmado.
- **A aplicação não foi executada.** O retrato vem da leitura do código, da configuração e das fontes.
