# Prompt da Fase 6 (C4)

Copiado como foi aprovado. O gerador de C4 do curso parte de um FDD, que este repositório não tem; no lugar dele, o agente recebeu o HLD, com a ordem de conferir no código. O agente é novo e recebeu antes só as pastas de trabalho e a instrução de usar apenas ferramentas locais.

```text
Escreva os diagramas C4 da Horalis como ela está no HEAD, em português, com
PlantUML e a biblioteca C4 (!include <C4/...>), um arquivo por nível:
- docs/c4/horalis-c1.puml: contexto
- docs/c4/horalis-c2.puml: containers
- docs/c4/horalis-c3.puml: componentes do container da aplicação

BASE: docs/HLD.md, conferido no código. Se o HLD e o código divergirem, vale o
código, e você me avisa. Não use docs/ARQUITETURA.md, o README.md da raiz nem
docs/adrs/mapeamento/.

ORDEM: escreva o C1, compile e só então passe ao C2; compile o C2 antes do C3.
  java -jar /home/claude/plantuml/plantuml.jar -checkonly "docs/c4/*.puml"
Tem de terminar com código 0.

C1, contexto
- Pessoas: equipe da clínica (recepção, profissional e administrador) e paciente.
- Horalis como um só sistema. A descrição diz que ela guarda os anexos no S3.
- Sistemas externos: app do paciente, WhatsApp Cloud API, Twilio e Sentry.
- Mostre que o paciente usa o app e recebe os lembretes.

C2, containers
- Dentro da Horalis: nginx, app, worker, scheduler, PostgreSQL, Redis e S3, com
  tecnologia e papel. Diga na descrição que app, worker e scheduler usam a mesma
  imagem.
- As mesmas pessoas e sistemas externos do C1, com os mesmos nomes.
- TODA relação traz a tecnologia ou o protocolo. Confira cada um no código ou na
  configuração.
- Uma nota diz que os containers são os do docker-compose.yml e o que as fontes
  contam da produção: RDS, ElastiCache e duas instâncias, segundo o postmortem
  de 2022-04-14.

C3, componentes
- Dentro do container app: middlewares de autenticação e de clínica, controllers
  do painel, controllers da API v1, views Blade, isolamento por clínica, regras
  da agenda, anexos, criptografia, models com o evento de status e seus
  listeners, e tratamento de erros.
- Como worker e scheduler rodam o mesmo código, mostre-os em limites próprios:
  o comando que enfileira no scheduler; o job, a interface CanalLembrete, a cadeia
  com fallback e os dois canais no worker.
- Cada componente traz a tecnologia e, na descrição, o caminho no código.
- Só as relações que existem no código: abra os arquivos e confira.

REGRAS
- Nada do que deixou de existir aparece, nem em nota.
- Descreva o que o componente faz: o listener da lista de espera não avisa o
  paciente, só registra.
- Mesmo nome para o mesmo elemento nos três níveis.
- Cada arquivo com título e legenda.
- Não crie outros arquivos no repositório e não faça commit.

ANTES DE TERMINAR
- Gere os PNGs fora do repositório, em /tmp/c4/, abra cada um e corrija texto
  cortado, setas ilegíveis e elementos sobrepostos.
- Compare os containers do C2 com docker-compose.yml e com a tabela do HLD.
- Relate cada relação do C2 com o arquivo que prova o protocolo.
```
