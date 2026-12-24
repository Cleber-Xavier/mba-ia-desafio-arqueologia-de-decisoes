# ADR-012: Criptografia de CPF e notas clínicas, com hash para a busca por CPF

- **Status:** Accepted
- **Data:** 2022-05-04
- **Relações:** nenhuma

## Contexto e problema

Em maio de 2022, a equipe avaliava deixar de separar cada clínica no seu espaço do banco e guardar os dados de todas juntos (`contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-03). Rafael Lima e Helena Duarte consultaram a DPO, Paula Mendes. Ela respondeu que a LGPD não proíbe a mudança, mas que ela altera o nível de proteção que vinha da separação (mesmo e-mail, 2022-05-03).

A questão desta ADR é como proteger o CPF e as notas clínicas nesse cenário sem perder a busca por CPF. O modelo de separação das clínicas, decidido depois, está na ADR-013.

## Fatores de decisão

- **Acesso aos dados em texto claro:** com tudo numa base só, qualquer pessoa ou rotina com acesso ao banco, ou uma consulta mal escrita que trouxesse registros de outra clínica, veria os dados sem proteção (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 2, 2022-05-03).
- **Dado sensível:** a DPO classifica as notas clínicas como dado de saúde, "portanto sensível" (mesmo e-mail, item 1, 2022-05-03).
- **Busca por CPF:** a recepção "busca paciente por CPF o tempo todo", e o valor criptografado não pode ser pesquisado diretamente (mesmo e-mail, item 3, 2022-05-03).

## Opções consideradas

### Criptografia campo a campo na aplicação, com hash do CPF para a busca (escolhida)

- Quem olha a tabela vê só "um texto embaralhado", e apenas a aplicação, com a chave, consegue ler (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 1, 2022-05-03).
- O hash com chave dá sempre o mesmo resultado para o mesmo CPF e não permite voltar ao número (mesmo e-mail, item 3, 2022-05-03).

### Só a criptografia em repouso do banco gerenciado

- Já estava ativa na AWS, e a DPO recomendou mantê-la (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 2, 2022-05-03).
- **Descartada como proteção única** porque cobre o roubo do disco ou de um backup, mas não o acesso pela aplicação nem as consultas (mesmo e-mail, item 2, 2022-05-03).

### Unificar os dados e criptografar ao mesmo tempo ou depois

- **Descartada:** a DPO não recomendou nenhuma das duas formas (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 4, 2022-05-03), e Rafael aceitou criptografar "antes de qualquer unificação" (mesmo arquivo, 2022-05-04 09:15).

### Outras formas de busca

- Needs Input: que outras formas de buscar por CPF foram avaliadas? O e-mail de 2022-05-03 só traz o hash com chave.

## Decisão

Criptografar CPF e notas clínicas antes de qualquer unificação, "com o hash para a busca por CPF do jeito que você descreveu" (`contexto/emails/2022-05-03-dpo-criptografia.md`, 2022-05-04 09:15). As chaves da criptografia e do hash devem ficar separadas do banco (mesmo arquivo, item 3, 2022-05-03).

A ata de 2022-05-20 detalha o mecanismo: cast `encrypted` do Laravel nos dois campos e coluna `cpf_hash`, em "HMAC-SHA256 com chave própria" (`contexto/atas/2022-05-20-reuniao-tenancy.md`, "Condição para a migração").

- Needs Input: por que o cast `encrypted` e o HMAC-SHA256 foram escolhidos? A ata descreve o mecanismo, sem o motivo.

A implementação veio em três commits: casts e coluna `cpf` como texto (`1be1d22`, 2022-05-10), hash, chave `CPF_HASH_KEY` e tela de busca (`98ff77d`, 2022-05-12) e comando para os dados já gravados (`1896d92`, 2022-05-17). A ata informa casts e hash em produção "desde 17/05" (`contexto/atas/2022-05-20-reuniao-tenancy.md`, 2022-05-20).

A ata e o código divergem sobre as notas já existentes:

- A ata pede a conversão dos dados existentes de `cpf` e `notas_clinicas` (`contexto/atas/2022-05-20-reuniao-tenancy.md`, "Responsáveis e próximos passos", 2022-05-20).
- No repositório, a coluna existe desde `fb963ec` (2019-04-18), mas o model e o formulário só passaram a gravá-la em `1be1d22` (2022-05-10), já com o cast.
- Needs Input: havia notas clínicas gravadas em produção antes de 2022-05-10 e, se havia, por qual caminho entravam?

A decisão continua em vigor no HEAD (`app/Models/Paciente.php`, `app/Models/Agendamento.php` e `app/Criptografia/HashCpf.php`).

## Consequências

### Positivas

Na data da decisão:

- Quem consultasse a tabela diretamente deixaria de ler CPF e notas em texto claro (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 1, 2022-05-03).

Registradas depois:

- 2022-05-20: a criptografia foi a mitigação adotada para o fim da separação física entre clínicas (`contexto/atas/2022-05-20-reuniao-tenancy.md`, opção d).

### Negativas

Na data da decisão:

- O CPF deixaria de ser pesquisável diretamente, o que exigia guardar um segundo valor ao lado dele (`contexto/emails/2022-05-03-dpo-criptografia.md`, item 3, 2022-05-03).
- A unificação teria de esperar a criptografia em produção e a conversão dos dados existentes (mesmo e-mail, item 4, 2022-05-03).

Registradas depois:

- 2022-05-20: faltava confirmar que a conversão tinha rodado em todos os schemas, tarefa de Juliana Prado com prazo em 2022-05-27 (`contexto/atas/2022-05-20-reuniao-tenancy.md`).
- Needs Input: a conversão foi confirmada em todos os schemas antes da unificação dos dados, relatada em 2022-06-27 (`contexto/slack/arquitetura.md`, 09:10)?

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `fb963ec` (2019-04-18) | Criação da coluna `notas_clinicas`. |
| commit | `1be1d22` (2022-05-10) | Casts `encrypted`, `cpf` como texto e campo de notas no painel. |
| commit | `98ff77d` (2022-05-12) | Classe `HashCpf`, coluna `cpf_hash` com índice e busca por CPF. |
| commit | `1896d92` (2022-05-17) | Comando `pacientes:criptografar`. Não prova que foi executado. |
| commit | `0b019de` (2022-05-24) | Testes da criptografia e do hash. |
| arquivo | `app/Models/Paciente.php` e `app/Models/Agendamento.php` (HEAD) | Casts em vigor. |
| arquivo | `app/Criptografia/HashCpf.php` e `config/app.php` (HEAD) | HMAC-SHA256 com chave lida de variável de ambiente. |
| rastro | `contexto/emails/2022-05-03-dpo-criptografia.md` | Orientação da DPO, opções e aceite de Rafael. |
| rastro | `contexto/atas/2022-05-20-reuniao-tenancy.md` | Mecanismo, entrada em produção e conversão pendente. |
| rastro | `contexto/slack/arquitetura.md` (2022-06-27) | Data do relato da unificação. |
