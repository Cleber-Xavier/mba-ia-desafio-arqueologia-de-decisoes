# ADR-002: Monólito Laravel com telas em Blade

- **Status:** Accepted
- **Data:** 2019-04-02
- **Relações:** nenhuma

## Contexto e problema

O MVP precisava entregar agenda, cadastro de pacientes, marcação, lembrete por e-mail e um relatório simples para três clínicas parceiras (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 1, 2019-04-02). O prazo era de três meses, tratado como inegociável porque a primeira mensalidade das parceiras começava a contar em julho (mesma ata, seção 1, 2019-04-02).

A questão era com que stack, e em quantos projetos, construir esse MVP. App para o paciente estava fora do escopo (mesma ata, seção 1, 2019-04-02).

## Fatores de decisão

- **Domínio do time:** Rafael e Juliana dominavam PHP e Laravel e já tinham entregado projetos assim (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02).
- **Prazo:** em três meses não havia espaço para aprender stack nova "nem para manter dois projetos (API + front)" (mesma ata, seção 2, 2019-04-02).
- **Tipo de tela:** formulários e listagens, "sem necessidade de interface muito dinâmica" (mesma ata, seção 2, 2019-04-02).

## Opções consideradas

### Monólito em PHP com Laravel e telas em Blade (escolhida)

- Atende aos três fatores acima, que a ata apresenta como motivos da decisão (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02).

### Back-end em Node com uma SPA em React

- **Descartada** porque ninguém do time tinha experiência real com a combinação e o prazo do MVP "não comporta a curva de aprendizado" (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02).

### Outras opções

- Needs Input: que outras opções, além de Node com React, foram avaliadas? A ata de 2019-04-02 só cita essa alternativa.

## Decisão

Construir um monólito em PHP com Laravel, com telas renderizadas no servidor em Blade e sem front-end separado (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02).

O repositório já seguia esse caminho um dia antes: o projeto Laravel 5.8 foi criado em `c5c258b` (2019-04-01), e o front-end do esqueleto saiu em `92b00f0` (2019-04-01). A ata, porém, ainda lista a criação do repositório e do projeto como tarefa até 05/04 (seção 5, 2019-04-02). Esta ADR adota a data da ata, porque é nela que aparecem a decisão, os motivos e a alternativa.

A decisão continua em vigor. No HEAD, `composer.json` pede Laravel ^10.10 e PHP ^8.2, valores que vieram em `40d1dc9` (2023-07-11).

## Consequências

### Positivas

Na data da decisão:

- Um só projeto para manter durante o MVP, em vez de API e front (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02).

Registradas depois:

- 2019-07-03: o painel funcionava sem build de JavaScript, com cada tela como uma view Blade (`docs/ARQUITETURA.md`, 2019-07-03).

### Negativas

Na data da decisão:

- Rafael reconheceu que a escolha poderia precisar de revisão "se houver app ou front mais rico" (`contexto/atas/2019-04-02-kickoff-tecnico.md`, seção 2, 2019-04-02).

Registradas depois:

- 2021-02-17: o app do paciente exigiu criar uma API, pois até ali o sistema só tinha telas Blade; ela ficou no mesmo monólito, em `routes/api.php` (`contexto/slack/arquitetura.md`, 2021-02-17 10:02–10:03).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `c5c258b` (2019-04-01) | Criação de um único projeto Laravel 5.8. |
| commit | `92b00f0` (2019-04-01) | Remoção de Vue, Sass, `package.json` e `webpack.mix.js`. |
| commit | `5a498bb` (2019-04-04) | Primeiro layout Blade do painel e seu CSS. |
| commit | `40d1dc9` (2023-07-11) | Mesma stack, em Laravel 10 e PHP 8.2. |
| arquivo | `composer.json` (HEAD) | Versões atuais de Laravel e PHP. |
| arquivo | `resources/views/layouts/painel.blade.php` (HEAD) | Telas continuam em Blade. |
| arquivo | `routes/web.php` e `routes/api.php` (HEAD) | Painel e API no mesmo projeto. |
| arquivo | `package.json` e `webpack.mix.js`, só no histórico (removidos em `92b00f0`) | O build de front-end do esqueleto existiu e saiu no mesmo dia. |
| rastro | `contexto/atas/2019-04-02-kickoff-tecnico.md`, seções 1, 2 e 5 | Decisão, motivos, alternativa e prazo. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | Descrição do monólito, sem front-end separado nem build de JavaScript. |
| rastro | `contexto/slack/arquitetura.md` (2021-02-17) | Criação da API no mesmo monólito. |
