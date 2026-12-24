# Prompts da Fase 4 (índice das ADRs)

Copiados como foram enviados. O agente é novo e recebeu antes só a pasta de trabalho e a instrução de usar apenas ferramentas locais.

## Prompt 1: índice

```text
Escreva docs/adrs/README.md, em português: a porta de entrada das 15 ADRs do
sistema Horalis. O leitor é um desenvolvedor novo ou um agente de IA que nunca
viu o projeto.

BASE: as 15 ADRs em docs/adrs/ e docs/adrs/mapeamento/inventario.md. O inventário
é um índice, não a prova: confira cada evidência na fonte ou no commit. Não use
o README.md da raiz, o diario.md, os prompts nem o inventario-v1.md.

SEÇÕES
1. Como ler: em até 8 linhas, o que são os status usados, o que significa
   "Needs Input" e que uma ADR Superseded não vale para o sistema de hoje.
2. Linha do tempo: tabela com as 15, em ordem: número, data, título com link,
   status e uma frase com o que foi decidido. Copie número, data, título e
   status das ADRs, sem reescrever.
3. Relações: um diagrama Mermaid (flowchart) com as 15 ADRs como nós.
   - Uma seta por par de ADRs, com o termo da relação no rótulo, lida da origem
     para o destino. Em pares com o inverso (supersedes, amends), use a forma
     ativa. Se um par tem duas relações, ponha as duas no mesmo rótulo.
   - Toda relação dos metadados aparece, e nenhuma seta existe sem metadado.
   - Destaque a ADR Superseded. A ADR sem relação aparece solta.
   - Use só sintaxe que o GitHub renderiza, sem HTML, ícones ou temas externos.
4. O que vale hoje: a lista das ADRs em vigor por assunto (dados, API,
   notificações, infraestrutura), com link. A ADR-003 fica fora, com o aviso de
   qual a substituiu.
5. Candidatos que não viraram ADR: tabela com candidato, evidência (hash ou
   rastro, com data), qual dos 3 Es falhou e por quê. Inclua:
   - teste de busca com Scout e Meilisearch (C65)
   - troca do php-cs-fixer pelo Pint (C63)
   - correção do lembrete 3 horas adiantado (C62)
   - ajuste de timeout, tentativas e espera dos jobs (C77)
   - upgrades de Laravel e PHP (C16, C28, C60, C67)
   - remoção do canal de e-mail (C74)
   - Sentry (C14), como caso limítrofe
   - fuso horário por clínica (C07, C10)
   - código dentro da imagem do contêiner (C68)
   - regras da agenda em um serviço único (C34, C79)

OS 3 Es, como o curso define
- Estrutural: afeta como o sistema é construído ou integrado.
- Evidente: outros desenvolvedores precisarão entender o porquê no futuro.
- Estável: tende a durar meses ou anos, não semanas.
Prova de conceito, hotfix, formatador e ajuste operacional não são ADR.

REGRAS
- Cada justificativa diz qual E falhou NESTE caso, com o fato que mostra isso.
  Não repita a definição. Falta de motivo registrado não é falha de nenhum E.
- Nos casos discutíveis (Sentry, fuso, imagem, serviço de agenda), diga também o
  argumento a favor de virar ADR e por que ele não bastou.
- Se achar que algum candidato deveria ser ADR, não o promova: relate.
- Sem afirmação sem fonte. Não altere outros arquivos e não faça commit.
- Entre 80 e 160 linhas.

ANTES DE TERMINAR
- Compare, por script, as setas do diagrama com os metadados das 15 ADRs e a
  tabela com título, data e status de cada uma.
- git cat-file -e em cada hash e git log main --oneline -- <caminho> em cada caminho.
- Relate os casos em que a justificativa pelos 3 Es ficou fraca.
```

## Prompt 2: correção, ao mesmo agente

```text
Corrija docs/adrs/README.md. Altere só o que está abaixo.

1. C62: corrija o fato. Leia o diff de 81c9949: além do cálculo do "agora", a
   seleção passou a ser feita clínica a clínica, com filtro por tenant_id.
   Mantenha a conclusão: é a correção de um defeito, com fila, job e canais
   iguais.
2. Sentry: troque o argumento. "Um só ponto do código" não serve, porque valeria
   também para Twilio e S3, que têm ADR. Use o efeito no sistema: ele só captura
   erros não tratados, o rastreamento vem desligado (SENTRY_TRACES_SAMPLE_RATE=0
   no .env.example) e nenhum fluxo, dado ou contrato depende dele. A favor: o
   curso inclui observabilidade entre os temas de ADR, e ele detectou o incidente
   de 2022.
3. Casos discutíveis: use um só rótulo, "limítrofe", no lugar de "falha fraca" e
   "discutível". Retire "é o caso mais próximo de virar ADR". Em cada um, o
   argumento a favor vem primeiro e a conclusão fecha, em tom firme.
4. Retire do README o que descreve problema do sistema: o "cuidado" sobre a trava
   no painel e a falta de rota de revogação na linha da ADR-008. Isso é do HLD.
5. Seção 4: retire "(não cabe nos quatro assuntos acima)".

Refaça as verificações e liste tudo o que mudou.

Complemento, decidido pelo responsável pela entrega:
6. Fuso por clínica: a conclusão passa a ser que se trata de um requisito não
   funcional: o sistema precisa gravar e comparar horários no fuso de cada
   clínica. É uma condição que qualquer desenho teria de cumprir, e não uma
   escolha entre desenhos; por isso falha no Estrutural. Diga que a regra fica
   descrita no HLD (docs/HLD.md, ainda por escrever: cite sem link). Deixe claro
   que essa classificação é deste README, não de uma fonte da Horalis. Mantenha
   os fatos e o argumento a favor.
```
