# ADR-013: Schema único com `tenant_id` e escopo global na aplicação

- **Status:** Accepted
- **Data:** 2022-05-20
- **Relações:**
  - supersedes [ADR-003](ADR-003-um-schema-por-clinica.md)
  - depends on [ADR-012](ADR-012-criptografia-de-cpf-e-notas-clinicas.md)

## Contexto e problema

Cada clínica tinha um schema próprio no banco (ADR-003). Em 2022-04-12, uma migration levou cerca de 5h30 para passar por 380 schemas, e as clínicas ainda não migradas receberam erro 500 (`docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14). Uma das ações do postmortem foi avaliar o modelo de multi-tenancy, com prazo em 2022-05-20 (mesmo documento, "Ações").

A reunião desse dia tratou de como separar os dados das clínicas sem repetir o problema (`contexto/atas/2022-05-20-reuniao-tenancy.md`, "Contexto", 2022-05-20). A criptografia pedida pela DPO está na ADR-012.

## Fatores de decisão

- **Tempo de migration:** crescia com o número de clínicas, que eram 380, com previsão de passar de 600 até o fim de 2023 (`contexto/atas/2022-05-20-reuniao-tenancy.md`, "Contexto", 2022-05-20).
- **Estado misto no deploy:** parte das clínicas ficava no schema novo e parte no antigo (mesma ata, "Contexto", 2022-05-20).

As fontes divergem sobre o motivo da mudança:

- A ata diz que a economia no RDS "Não foi motivo da escolha", "porque o motivo é o deploy" (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d, 2022-05-20).
- Helena Duarte escreveu que "a unificação do banco foi pra economizar no RDS", e Thiago Fonseca respondeu "sim, a conta caiu bastante depois disso" (`contexto/slack/geral.md`, 2023-10-17 15:00–15:04).

Esta ADR adota a versão da ata: ela é o registro da própria reunião, trata da economia de forma explícita e coincide com o postmortem de 2022-04-14. A mensagem é de mais de um ano depois, e Helena não está na lista de participantes da reunião. Thiago está: a ata registra que ele citou a provável instância menor de RDS como "efeito colateral bem-vindo" (opção d, 2022-05-20). A resposta dele em 2023 começa com "sim", mas o que confirma de forma expressa é a queda da conta depois da unificação (`contexto/slack/geral.md`, 2023-10-17 15:04).

## Opções consideradas

### (d) Schema único com `tenant_id` e escopo global na aplicação (escolhida)

- A migration roda uma vez só, "independentemente do número de clínicas", e o deploy deixa de ter estado misto (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d, 2022-05-20).

### (a) Um schema por clínica, com migrations em paralelo

- No protótipo de Juliana Prado, 8 processos baixariam o tempo de 5h30 para perto de 50 minutos (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção a, 2022-05-20).
- **Descartada** porque o tempo continuaria a crescer, o estado misto continuaria e o paralelismo ficaria limitado pela carga do banco; índices em paralelo em tabelas grandes poderiam derrubar o desempenho para todos (mesma ata, opção a, 2022-05-20).

### (b) Um banco por clínica

- **Descartada** porque seriam 380 bancos para migrar, cada um com conexão separada, com mais custo e gestão de conexões; o limite do RDS já preocupava (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção b, 2022-05-20).

### (c) Schema único com Row Level Security (RLS) do Postgres

- **Descartada** por dois motivos: com o pool de conexões, uma requisição poderia herdar a clínica da anterior, e "ninguém do time domina RLS" (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção c, 2022-05-20).
- Rafael registrou que a ideia pode ser revisitada se o time ganhar experiência (mesma ata, opção c, 2022-05-20).

## Decisão

Guardar todas as clínicas nas mesmas tabelas, com a coluna `tenant_id`. A trait `BelongsToTenant` filtra as consultas e preenche o campo na criação; um middleware identifica a clínica pelo usuário logado ou, na API, pelo token; e o `tenants:migrate` deixa de existir (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d, 2022-05-20). A unificação só começaria com a criptografia da ADR-012 em produção e os dados existentes convertidos (mesma ata, "Condição para a migração"); a lacuna sobre essa conversão está na ADR-012.

A implementação veio em etapas: trait e escopo (`396964c`, 2022-06-07), middleware (`e75b0d0`, 2022-06-08), coluna em sete tabelas (`08fab1a`, 2022-06-09), comando de cópia (`f60eb60`, 2022-06-14), testes de isolamento (`f61f605`, 2022-06-21) e remoção do modelo antigo (`827b1b7`, 2022-06-28). A cópia em produção foi relatada em 2022-06-27: "janela de sábado concluída, contagens batendo em todas as tabelas" (`contexto/slack/arquitetura.md`, 09:10). O comando saiu em `d7a7363` (2022-08-09).

A ata e o código divergem em dois pontos:

- **Clínica na API:** a ata prevê identificá-la pelo token (opção d, 2022-05-20). O código manteve o header `X-Clinica` em `827b1b7` (2022-06-28) e só passou ao dono do token em `9356b12` (2022-07-12).
- **Jobs:** a ata diz que eles "carregam o `tenant_id` no payload" (opção d, 2022-05-20). O commit `827b1b7` (2022-06-28) tirou a clínica do job de lembrete, que no HEAD recebe só o id do agendamento (`app/Jobs/EnviarLembreteAgendamento.php`). A ata também pede testes de isolamento para jobs ("Responsáveis e próximos passos"), e os do HEAD não cobrem nenhum (`tests/Feature/Tenancy/IsolamentoEntreClinicasTest.php`).

A decisão continua em vigor: no HEAD, nove models usam a trait `app/Tenancy/BelongsToTenant.php`.

## Consequências

### Positivas

Na data da decisão:

- Cada migration rodaria uma vez, sem estado misto entre clínicas (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d, 2022-05-20).
- Efeito colateral previsto por Thiago: menos conexões e metadados e, provavelmente, uma instância menor de RDS (mesma ata, opção d, 2022-05-20).

Registradas depois:

- 2023-10-17: Thiago confirmou que a conta "caiu bastante" depois da unificação (`contexto/slack/geral.md`, 15:04).

### Negativas

Na data da decisão:

- Uma consulta fora do escopo global poderia trazer dados de outra clínica; a mitigação seriam testes de isolamento e revisão obrigatória (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d, 2022-05-20).
- A separação física deixaria de existir, o que aumentava o peso dos dados sensíveis em texto claro; a mitigação é a ADR-012 (mesma ata, opção d, 2022-05-20).

Visíveis no código a partir da implementação:

- 2022-06-14: os tokens do app não foram incluídos na cópia, e o comando avisa que os pacientes "vão precisar entrar de novo" (`f60eb60`).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `396964c`, `e75b0d0`, `08fab1a`, `f61f605` | Escopo, middleware, coluna `tenant_id` e testes de isolamento. |
| commit | `f60eb60` (2022-06-14), `d7a7363` (2022-08-09) | Criação e remoção do comando de cópia. |
| commit | `827b1b7` (2022-06-28), `9356b12` (2022-07-12) | Fim do modelo por schema e, depois, do header na API. |
| arquivo | `app/Tenancy/TenantScope.php`, `app/Http/Middleware/IdentificarTenant.php` e `routes/api.php` (HEAD) | Filtro e identificação da clínica em vigor, no painel e na API. |
| rastro | `contexto/atas/2022-05-20-reuniao-tenancy.md` | Motivo, quatro opções, decisão, riscos e condição. |
| rastro | `docs/postmortems/2022-04-12-deploy-travado.md` | Incidente que originou a avaliação. |
| rastro | `contexto/slack/arquitetura.md` (2022-06-27) | Conclusão da janela. |
| rastro | `contexto/slack/geral.md` (2023-10-17) | Outra versão do motivo e queda da conta. |
