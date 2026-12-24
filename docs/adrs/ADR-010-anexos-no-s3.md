# ADR-010: Anexos no S3, com download por URL temporária

- **Status:** Accepted
- **Data:** 2021-08-10
- **Relações:** relates to [ADR-011](ADR-011-sessoes-no-redis.md)

## Contexto e problema

Exames e documentos enviados pela recepção ficavam no disco local do servidor, em `storage/app/anexos`, e o download passava pelo Laravel (`33e9bfb`, 2019-06-07; `docs/ARQUITETURA.md`, seção "Anexos", 2019-07-03).

Em 2021-08-10, Thiago Fonseca avisou que tinha posto uma segunda instância da aplicação atrás do balanceador (`contexto/slack/arquitetura.md`, 2021-08-10 09:12). No mesmo dia, a Clínica Movimento reclamou que "o anexo sumiu", e Marcos reproduziu o erro 404 "uma vez sim uma vez não" (mesmo canal, 2021-08-10 10:40–10:42). Juliana explicou a causa: "upload caiu numa instância e o download na outra" (mesmo canal, 2021-08-10 10:45). A segunda instância foi retirada até o problema ser resolvido (mesmo canal, 2021-08-10 10:50–10:51).

A questão era onde guardar os anexos e como entregá-los ao usuário.

## Fatores de decisão

- **Mais de uma instância:** o arquivo gravado por uma instância não existia no disco da outra (`contexto/slack/arquitetura.md`, 2021-08-10 10:45).
- Needs Input: por que o S3 foi o serviço escolhido? O chat só anuncia que "anexos vão pro S3" (`contexto/slack/arquitetura.md`, 2021-08-10 11:05).
- Needs Input: por que o download passou a ser por URL pré-assinada de curta duração? O chat descreve a regra, sem o motivo (`contexto/slack/arquitetura.md`, 2021-08-10 11:05).

## Opções consideradas

### S3, com URL pré-assinada (escolhida)

- Tira os anexos do disco de cada instância, que era a causa do erro (`contexto/slack/arquitetura.md`, 2021-08-10 10:45 e 11:05).

### Continuar no disco local do servidor

- **Descartada** depois do diagnóstico de que upload e download podiam cair em instâncias diferentes (`contexto/slack/arquitetura.md`, 2021-08-10 10:45–11:05).

### Outras opções

- Needs Input: que outras formas de guardar ou entregar os anexos foram avaliadas em 2021-08-10?

## Decisão

Guardar os anexos no S3 e entregar o download por URL pré-assinada, "expirando em poucos minutos. o arquivo nunca fica público" (`contexto/slack/arquitetura.md`, 2021-08-10 11:05).

Na mesma conversa, Thiago ficou de criar o bucket com bloqueio de acesso público e criptografia, e uma role "só com put/get nele" (`contexto/slack/arquitetura.md`, 2021-08-10 11:08). Dois dias depois, avisou que bucket e role estavam prontos em produção (mesmo canal, 2021-08-12 10:15). O repositório não prova essa parte.

A implementação veio em três commits: pacote e variáveis do S3 (`72295a3`, 2021-08-10), upload e download pelo S3, com URL válida por 10 minutos (`1eec607`, 2021-08-11), e comando para copiar os arquivos existentes (`220dd2e`, 2021-08-12).

As fontes divergem sobre a ordem dos fatos em 2021-08-10. No chat, a decisão é das 11:05, e Thiago assume a parte do disco S3 às 11:12 (`contexto/slack/arquitetura.md`). O commit que faz essa parte, porém, tem hora de 10:40 (`72295a3`). A diferença não muda a decisão nem a data desta ADR.

A decisão continua em vigor. No HEAD, `app/Anexos/ArmazenamentoAnexos.php` usa o disco `s3` e mantém os 10 minutos. O disco local `anexos` saiu da configuração em `d7a7363` (2022-08-09).

## Consequências

### Positivas

Na data da decisão:

- O arquivo nunca ficaria público (`contexto/slack/arquitetura.md`, 2021-08-10 11:05).

Registradas depois:

- 2021-08-18: com os anexos copiados e a sessão no Redis (ADR-011), as duas instâncias voltaram ao balanceador (`contexto/slack/arquitetura.md`, 2021-08-18 08:50).
- 2021-08-18: Marcos testou upload e download alternando de instância, "tudo ok" (`contexto/slack/arquitetura.md`, 2021-08-18 10:02).

### Negativas

Na data da decisão:

- Seria preciso um comando para copiar o que já estava no disco local (`contexto/slack/arquitetura.md`, 2021-08-10 11:12).

Registradas depois:

- 2021-08-18: a cópia envolveu "uns 41 mil arquivos" (`contexto/slack/arquitetura.md`, 2021-08-18 08:50), e os locais só foram apagados depois de conferidos (mesmo canal, 2021-08-19 11:40).

## Evidências

| Tipo | Referência | O que prova |
|---|---|---|
| commit | `33e9bfb` (2019-06-07) | Armazenamento anterior, no disco local. |
| commit | `72295a3` (2021-08-10) | Pacote do S3 e variáveis de ambiente. |
| commit | `1eec607` (2021-08-11) | Upload no S3 e download por redirecionamento para URL temporária. |
| commit | `220dd2e` (2021-08-12) | Comando de cópia dos anexos antigos. |
| commit | `d7a7363` (2022-08-09) | Remoção do comando já executado e do disco local. |
| arquivo | `app/Anexos/ArmazenamentoAnexos.php` (HEAD) | Disco `s3` e validade de 10 minutos. |
| arquivo | `app/Http/Controllers/AnexoController.php` (HEAD) | O download redireciona para a URL temporária. |
| arquivo | `config/filesystems.php` (HEAD) | Disco `s3`, sem o disco `anexos`. |
| arquivo | `app/Console/Commands/MigrarAnexosParaS3.php`, só no histórico (removido em `d7a7363`) | Comando usado na migração. |
| rastro | `contexto/slack/arquitetura.md` (2021-08-10 a 2021-08-19) | Problema, decisão, bucket, cópia e volta das duas instâncias. |
| rastro | `docs/ARQUITETURA.md` (2019-07-03) | Anexos no disco e download pelo Laravel. |
