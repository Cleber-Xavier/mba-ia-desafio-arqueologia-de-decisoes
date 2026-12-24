# ADR-003: Um schema do banco por clínica

- **Status:** Superseded
- **Data:** 2019-04-02
- **Relações:**
  - depends on [ADR-001](ADR-001-postgresql-como-banco-de-dados.md)
  - superseded by [ADR-013](ADR-013-schema-unico-com-tenant-id.md)

## Contexto e problema

O sistema guardaria dados de saúde de pacientes de várias clínicas, que a LGPD trata como sensíveis (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02). Era preciso definir como separar os dados de uma clínica dos de outra, para que um erro de programação não expusesse pacientes (mesma ata, seção 3, 2019-04-02).

## Fatores de decisão

- **Orientação jurídica:** o advogado da empresa recomendou isolar os dados de cada clínica "da forma mais forte que for viável" (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02).
- **Proteção contra falha de código:** com schemas separados, "uma consulta esquecida não enxerga outra clínica" (mesma ata, seção 3, 2019-04-02).

As fontes divergem sobre o que o advogado pediu:

- A ata de 2019-04-02 diz que ele recomendou o isolamento mais forte que fosse viável; os schemas aparecem como decisão da reunião (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3).
- O documento de arquitetura descreve o isolamento por schema e conclui: "Essa foi a orientação do advogado da empresa" (`docs/ARQUITETURA.md`, 2019-07-03).

Esta ADR adota a versão da ata, porque foi escrita no dia da reunião e separa a recomendação da escolha técnica.

## Opções consideradas

### Um schema por clínica (escolhida)

- Impede que uma consulta sem filtro alcance outra clínica (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02).

### Banco único com coluna `clinica_id` em cada tabela

- **Descartada** pelo risco de vazamento: "basta uma consulta sem o filtro para mostrar dados de outra clínica" (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02).

### Outras opções

- Needs Input: que outras opções foram avaliadas em 2019? A ata de 2019-04-02 só cita a coluna `clinica_id`; a ideia de um banco por clínica aparece apenas na reunião de 2022 (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção b, 2022-05-20).

## Decisão

Dar a cada clínica um schema próprio, `clinica_<slug>`, com as mesmas tabelas. A aplicação identifica a clínica pelo usuário logado e aponta para o schema certo em cada requisição (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02).

A implementação veio em maio de 2019: criação dos schemas (`3b304c1`, 2019-05-06), troca do `search_path` por middleware (`7a4da6a`, 2019-05-08), `tenants:migrate` (`797ec44`, 2019-05-10) e `tenants:criar` (`47031f4`, 2019-05-17).

A decisão foi substituída na reunião de 2022-05-20, que escolheu o schema único com `tenant_id` (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d). O código do modelo antigo saiu em `827b1b7` (2022-06-28).

## Consequências

### Positivas

Na data da decisão:

- Um filtro esquecido deixaria de expor dados de outra clínica (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02).

Registradas depois:

- 2022-05-03: a DPO reconheceu que a separação dava um nível de proteção "de graça" do ponto de vista da LGPD (`contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03).

### Negativas

Na data da decisão:

- Seria preciso um meio de rodar as migrations em todos os schemas e de criar o schema de cada clínica nova, como observou Rafael (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3, 2019-04-02).

Registradas depois:

- 2020-02-12: surgiu a dúvida sobre em qual schema ficaria uma tabela de jobs (`contexto/slack/arquitetura.md`, 2020-02-12 10:16).
- 2021-02-18: a mesma dúvida apareceu para os tokens do app, já que o paciente faz login antes de a clínica ser conhecida (`contexto/slack/arquitetura.md`, 2021-02-18 15:12).
- 2022-04-12: uma migration levou cerca de 5h30 para passar por 380 schemas, e clínicas ainda não migradas receberam erro 500 (`docs/postmortems/2022-04-12-deploy-travado.md`, 2022-04-14).
- 2022-05-20: o time registrou que o tempo de migration crescia com o número de clínicas e que o deploy tinha um estado misto (`contexto/atas/2022-05-20-reuniao-tenancy.md`, "Contexto", 2022-05-20).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `3b304c1`, `7a4da6a`, `797ec44`, `47031f4` | Implementação em maio de 2019. |
| commit | `827b1b7` (2022-06-28) | Remoção do código do modelo por schema. |
| arquivo | `app/Tenancy/GerenciadorSchemas.php`, só no histórico (removido em `827b1b7`) | Criação de schemas e troca do `search_path`. |
| arquivo | `app/Http/Middleware/DefinirSchemaTenant.php`, só no histórico (removido em `827b1b7`) | Escolha do schema pelo usuário logado e, desde `e75f608` (2021-03-04), também pelo header `X-Clinica`. |
| arquivo | `app/Console/Commands/TenantsMigrate.php`, só no histórico (removido em `827b1b7`) | Migrations rodadas schema por schema. |
| arquivo | `app/Console/Commands/CriarTenant.php`, só no histórico (removido em `827b1b7`) | Criação da clínica com seu schema. |
| rastro | `contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 3 | Decisão, motivo e alternativa descartada. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | Modelo em uso e a outra versão sobre o advogado. |
| rastro | `contexto/slack/arquitetura.md` (2020-02-12 e 2021-02-18) | Dúvidas sobre tabelas fora do modelo. |
| rastro | `docs/postmortems/2022-04-12-deploy-travado.md` | Efeito do modelo com 380 clínicas. |
| rastro | `contexto/emails/2022-05-03-dpo-criptografia.md` | Avaliação da DPO sobre a separação. |
| rastro | `contexto/atas/2022-05-20-reuniao-tenancy.md` | Substituição pelo schema único. |
