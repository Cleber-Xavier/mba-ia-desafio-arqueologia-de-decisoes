# Prompts da Fase 5 (HLD)

Copiados como foram aprovados. O prompt do curso para HLD é uma entrevista; aqui as seções dele foram mantidas, e as respostas vêm do código. O agente é novo e recebeu antes só a pasta de trabalho e a instrução de usar apenas ferramentas locais.

## Prompt 1: HLD

```text
Escreva docs/HLD.md, em português: o High-Level Design da Horalis como ela está
no HEAD deste repositório. O leitor é um desenvolvedor novo ou um agente de IA
que vai mexer no sistema e precisa saber o que existe hoje.

BASE, nesta ordem de confiança:
1. O código e a configuração no HEAD: abra os arquivos, não deduza pelo nome.
2. docs/adrs/ (índice e 15 ADRs), para o motivo das escolhas.
3. contexto/ e docs/postmortems/, só para a produção, que o repositório não mostra.
docs/ARQUITETURA.md é de 2019 e está desatualizado: não o use para descrever o
presente. Não use o README.md da raiz nem o conteúdo de docs/adrs/mapeamento/.

SEÇÕES, nesta ordem e com estes nomes
1. Objetivo técnico
2. Arquitetura geral: estilo, tecnologias com versão e uma tabela dos containers
   (nome, tecnologia, papel). Separe o que o docker-compose.yml mostra
   (desenvolvimento) do que as fontes contam sobre a produção.
3. Componentes: as partes da aplicação e a responsabilidade de cada uma, com o
   caminho do código. Inclua o que roda no worker e no agendador.
4. Fluxo de requisição: passo a passo de (a) uma tela do painel, (b) uma chamada
   da API e (c) um lembrete, do agendador ao envio com fallback.
5. Modelo de dados: entidades, relações, o papel do tenant_id, os campos
   criptografados e como os horários são gravados.
6. Interfaces públicas: rotas do painel, da API v1 e de saúde (método, caminho,
   autenticação), comandos do console e integrações de saída.
7. Escalabilidade
8. Segurança
9. Observabilidade
10. Requisitos não funcionais: só os que o código ou uma fonte sustenta. Inclua
    a regra de gravar e comparar horários no fuso de cada clínica, dizendo como o
    código a cumpre e que os horários ficam gravados sem fuso.
11. Riscos: tabela com risco, evidência (arquivo ou fonte), impacto e o que
    reduziria o risco. Procure no código: isolamento entre clínicas, tokens,
    concorrência, filas, dados sensíveis, diferença entre o que as fontes
    prometeram e o que existe. Só risco com prova.
12. ADRs relacionadas: tabela de assunto e ADR vigente.

REGRAS
- Nada que deixou de existir aparece como atual: schema por clínica, header
  X-Clinica, e-mail nos lembretes, anexos em disco, sessão em arquivo, VPS,
  cron, Meilisearch, MailHog. Não faça lista do que saiu; o histórico está nas
  ADRs.
- Ao descrever uma escolha que tem ADR vigente, ponha o link nesse ponto
  (caminho relativo, adrs/ADR-NNN-....md). Não linke a ADR-003 como vigente.
- Fato sobre a produção vem com a fonte e a data. O que nenhuma fonte diz fica
  como "Não documentado".
- Não invente metas, números, SLOs, métricas nem alertas. Se não há métricas ou
  tracing, diga isso.
- Descreva o que o código faz, mesmo quando o nome sugere outra coisa.
- Não repita os motivos das ADRs: uma frase e o link bastam.
- Um diagrama Mermaid simples da arquitetura é permitido, só com o que existe.
- Sem trechos de código. Entre 200 e 350 linhas.
- Não altere outros arquivos e não faça commit.

ANTES DE TERMINAR
- Confira cada rota contra routes/, cada container contra docker-compose.yml,
  cada versão contra composer.json, Dockerfile e compose, e cada tabela contra
  as migrations.
- Verifique que todo caminho citado existe no HEAD e que todo link funciona.
- Relate: riscos achados, pontos sem documentação e qualquer erro nas ADRs.
```

## Prompt 2: correção, ao mesmo agente

```text
Corrija docs/HLD.md. Altere só o que está abaixo.

1. Diagrama da seção 2: acrescente o Sentry, ligado ao que envia erros.
2. Riscos: acrescente que a conversão dos dados antigos para a criptografia não
   tem confirmação. Evidência: contexto/atas/2022-05-20-reuniao-tenancy.md deixa
   a tarefa pendente, e nenhuma fonte posterior a dá como concluída. Não afirme
   que a conversão não foi feita.
3. Risco do proxy: acrescente à evidência que 69b2887 (2021-05-11) definiu
   $proxies = '*' e 40d1dc9 (2023-07-11) voltou a deixar sem valor.
4. Riscos: divida a tabela em três grupos, do mais grave ao menos grave, e diga
   em uma frase o critério: exposição de dados de saúde ou acesso indevido;
   lembrete ou agenda errados; operação e manutenção.
5. Riscos: junte os que têm a mesma causa ou a mesma correção, sem perder
   evidência, até no máximo 17 linhas. Por exemplo: CPF na URL com dados
   sensíveis na sessão; os dois de isolamento, se ficar claro.
6. Mantenha o documento com até 340 linhas, sem cortar as outras seções.

Depois, em docs/adrs/README.md, troque "(docs/HLD.md, ainda por escrever)" por um
link para o HLD (../HLD.md). Não mude mais nada nesse arquivo.

Refaça as verificações de caminho e link e liste tudo o que mudou.
```
