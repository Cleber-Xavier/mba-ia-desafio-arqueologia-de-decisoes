# Diário do processo

## Fase 1: inventário de evidências (2026-12-23)

**Como foi:** agente sem contexto, em clone isolado, sem ver a análise prévia. A revisão usou scripts próprios (hashes, caminhos, datas e citações) e leitura contra as fontes.

**Arquivos:** `inventario-v1.md` (primeira saída), `inventario.md` (corrigido), `prompts-fase-1.md`.

### Erros da IA na v1

| Nº | Erro | Evidência que denunciou | Correção |
|---|---|---|---|
| 1 | Definiu "evidente" como "está escrita em alguma fonte além do commit" | Aula 8 do capítulo 5: evidente é o que outros desenvolvedores precisarão entender. O evento de status (`8aad4ed`) caiu para limítrofe por falta de rastro | Definição do curso no prompt 2; falta de motivo vira Needs Input |
| 2 | Datas que nenhuma fonte traz: 2021-06-04 e 2021-08-09 | Script: não existem em commit nem em rastro. Deduzidas de "terminou na sexta" e "subi ontem" | Data da mensagem: 2021-06-07 e 2021-08-10 |
| 3 | 33 candidatos a ADR para um limite de 16 | WhatsApp, fallback e Cloud API em três ADRs | Seção E, com agrupamento |
| 4 | Meilisearch como limítrofe | `contexto/slack/geral.md`, 2023-05-09: "é teste. duas semanas" | NÃO ADR |
| 5 | Motivo do fallback para SMS deduzido | O Slack de 2023-09-12 descreve a regra, não o porquê | Needs Input |

Os erros 1 e 3 vieram em parte do prompt 1: citou os 3 Es sem definir e pediu separação sem limite.

### O que restou na v2

- C05 (VPS) e C12 (disco local) falham em "evidente" por terem sido substituídas, mas C06 (schema por clínica) também foi e passou. O critério não foi aplicado por igual. Não muda o conjunto final.
- A seção E é a proposta do agente, não a lista final.
