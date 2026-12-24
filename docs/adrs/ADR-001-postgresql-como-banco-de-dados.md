# ADR-001: PostgreSQL como banco de dados

- **Status:** Accepted
- **Data:** 2019-04-01
- **Relações:** nenhuma

## Contexto e problema

O Horalis precisava de um banco para agenda, cadastro de pacientes e marcação, que são o escopo do MVP (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 1, 2019-04-02).

A escolha é anterior à reunião de kickoff. O projeto nasceu com PostgreSQL configurado em 2019-04-01 (`c5c258b`), e a ata do dia seguinte só registra o fato: "Banco: Postgres (o Rafael já deixou configurado)" (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02). Por isso, a data desta ADR é a do commit, não a da ata.

## Fatores de decisão

- Needs Input: quais critérios levaram Rafael Lima a configurar PostgreSQL em 2019-04-01? A ata de 2019-04-02 lista motivos para Laravel e Blade, mas nenhum para o banco.

## Opções consideradas

### PostgreSQL (escolhida)

- É o banco do primeiro commit (`c5c258b`, 2019-04-01) e o que a ata registra (`contexto/atas/2019-04-02-kickoff-tecnico.md`, 2019-04-02).

### Outros bancos

- Needs Input: algum outro banco foi avaliado antes de 2019-04-01 e, se foi, por que foi descartado?

## Decisão

Usar PostgreSQL como banco de dados do sistema. O commit `c5c258b` (2019-04-01) define `pgsql` como conexão padrão em `config/database.php` e no `.env.example`, e cria o serviço `postgres:11` no `docker-compose.yml`.

A decisão continua em vigor. O padrão no HEAD ainda é `pgsql`, e a imagem do ambiente de desenvolvimento passou para a versão 13 (`ea99585`, 2022-01-18), 15 (`3962b4f`, 2023-04-11) e 16 (`c83bd4a`, 2024-05-14).

## Consequências

### Positivas

Na data da decisão:

- Needs Input: que benefícios eram esperados do PostgreSQL em 2019-04-01?

Registradas depois:

- 2019-07-03: o isolamento das clínicas usava schemas dentro do mesmo banco PostgreSQL (`docs/ARQUITETURA.md`, 2019-07-03), com troca do `search_path` da conexão (`7a4da6a`, 2019-05-08).

### Negativas

Na data da decisão:

- Needs Input: que limitações ou custos do PostgreSQL eram conhecidos em 2019-04-01?

Registradas depois:

- Needs Input: que consequências negativas da escolha do PostgreSQL foram observadas depois de 2019-04-01?

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `c5c258b` (2019-04-01) | Primeira configuração: conexão padrão `pgsql` e serviço `postgres:11`. Não traz motivo. |
| commit | `7a4da6a` (2019-05-08) | Uso do `search_path` para trocar de schema. |
| commit | `ea99585`, `3962b4f`, `c83bd4a` | Versões 13, 15 e 16 no ambiente de desenvolvimento. |
| arquivo | `config/database.php` (HEAD) | `pgsql` continua como padrão. |
| arquivo | `.env.example` (HEAD) | `DB_CONNECTION=pgsql`. |
| arquivo | `docker-compose.yml` (HEAD) | Serviço `postgres:16.15-alpine`. |
| rastro | `contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2 | O banco já estava configurado na reunião; nenhum motivo ou alternativa registrado. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | "O banco é PostgreSQL", sem motivo da escolha, e um schema por clínica dentro dele. |
