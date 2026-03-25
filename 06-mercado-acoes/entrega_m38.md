# Módulo 38 — Pipeline de Dados na AWS: B3 via Lambda, Step Functions e EventBridge

## Visão Geral

Nesta atividade foi construído um pipeline de dados serverless na AWS para extrair, transformar e disponibilizar dados da B3 (Bolsa de Valores do Brasil) via API. A arquitetura segue o padrão de camadas **Bronze / Silver** e é orquestrada pelo Step Functions com agendamento automático via EventBridge.

---

## Aula 1 — AWS Lambda e S3

### Buckets S3 criados

| Bucket | Camada | Finalidade |
|--------|--------|------------|
| `b3-data-bronze-[ACCOUNT-ID]` | Bronze | Armazena o dado bruto extraído da API da B3 (formato JSON) |
| `b3-data-silver-[ACCOUNT-ID]` | Silver | Armazena o dado transformado (formato CSV) e os resultados do Athena |

**Objetos presentes no bucket Bronze:**
- `b3_data_20260312_040833.json`
- `b3_data_20260312_041610.json`

**Objetos presentes no bucket Silver:**
- `b3_transformed_20260312_041653.csv`
- Pasta `athena-results/` com os arquivos de resultado das queries do Athena

### Funções Lambda criadas

Foram criadas **3 funções Lambda** em Python 3.14, todas implantadas via pacote ZIP:

| Função | Responsabilidade |
|--------|-----------------|
| `b3-extract-data` | Extrai os dados brutos da API da B3 e salva no bucket Bronze (JSON) |
| `b3-transform-data` | Lê o JSON do bucket Bronze, transforma e salva o CSV no bucket Silver |
| `b3-create-athena-table` | Cria (ou atualiza) uma tabela externa no AWS Athena apontando para o bucket Silver |

**Detalhes da função `b3-extract-data`:**
- Faz requisição HTTP à API da B3
- Gera o nome do arquivo com timestamp (`b3_data_YYYYMMDD_HHMMSS.json`)
- Salva o JSON no bucket `b3-data-bronze-*`
- Timeout: 60 segundos

**Detalhes da função `b3-transform-data`:**
- Lê o objeto JSON mais recente do bucket Bronze via S3
- Transforma os dados (normalização/flatten)
- Salva CSV no bucket `b3-data-silver-*`
- Timeout: 60 segundos

**Detalhes da função `b3-create-athena-table`:**
- Cria tabela `CREATE EXTERNAL TABLE IF NOT EXISTS` no Athena
- Aponta para o prefixo S3 do bucket Silver
- Usa `time.sleep()` para aguardar a conclusão da query
- Timeout: 60 segundos

---

## Aula 2 — AWS Step Functions

### State Machine criada

| Atributo | Valor |
|----------|-------|
| Nome | `b3-data-pipeline` |
| Tipo | Padrão (Standard) |
| Status | Ativo |
| Data de criação | 11 de março de 2026, 17:07:08 (UTC-03:00) |

### Definição da State Machine

A máquina de estados encadeia as três funções Lambda em sequência:

```json
{
  "Comment": "B3 Data Pipeline - Extract, Transform, Create Athena Table",
  "StartAt": "ExtractData",
  "States": {
    "ExtractData": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-2:[ACCOUNT-ID]:function:b3-extract-data",
      "Next": "TransformData"
    },
    "TransformData": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-2:[ACCOUNT-ID]:function:b3-transform-data",
      "Next": "CreateAthenaTable"
    },
    "CreateAthenaTable": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-2:[ACCOUNT-ID]:function:b3-create-athena-table",
      "End": true
    }
  }
}
```

**Fluxo visual:**
```
Start → [ExtractData] → [TransformData] → [CreateAthenaTable] → End
```

---

## Aula 3 — AWS EventBridge

### Regra de agendamento criada

| Atributo | Valor |
|----------|-------|
| Nome | `schedule-b3-pipeline` |
| Status | Habilitado |
| Tipo | Padrão programado (Scheduled Rule) |
| Barramento de eventos | `default` |
| Expressão cron | `0 9 * * ? *` (todo dia às 09:00 UTC) |
| Descrição | Agendamento diário da pipeline de extração de dados da B3 |

### Destino da regra

| Campo | Valor |
|-------|-------|
| Destino | Máquina de estado do Step Functions `b3-data-pipeline` |
| Tipo de entrada | Evento correspondente |
| Role IAM | `Amazon_EventBridge_Invoke_Step_Functions_*` |

**Próximas datas de disparo (UTC):**
- Thu, 12 Mar 2026 09:00:00 UTC
- Fri, 13 Mar 2026 09:00:00 UTC
- Sat, 14 Mar 2026 09:00:00 UTC
- *(e assim por diante, diariamente)*

---

## Arquitetura Resumida

```
EventBridge (cron diário 09:00 UTC)
        │
        ▼
Step Functions — b3-data-pipeline
        │
        ├─► Lambda: b3-extract-data
        │       └─► S3 Bronze (JSON bruto)
        │
        ├─► Lambda: b3-transform-data
        │       └─► S3 Silver (CSV transformado)
        │
        └─► Lambda: b3-create-athena-table
                └─► Athena (tabela externa → S3 Silver)
```

---

## Prints de Evidência

| # | Recurso | Descrição |
|---|---------|-----------|
| 1 | S3 — Listagem de buckets | Dois buckets criados: `b3-data-bronze-*` e `b3-data-silver-*` |
| 2 | S3 — Bucket Bronze | 2 arquivos JSON extraídos da B3 |
| 3 | S3 — Bucket Silver | CSV transformado + pasta `athena-results/` |
| 4 | S3 — athena-results | Arquivos de resultado das queries do Athena |
| 5 | Lambda — Listagem de funções | 3 funções: `b3-extract-data`, `b3-transform-data`, `b3-create-athena-table` |
| 6 | Lambda — b3-transform-data | Código-fonte e configurações da função |
| 7 | Lambda — b3-create-athena-table | Código-fonte e configurações da função |
| 8 | Lambda — b3-extract-data | Código-fonte e configurações da função |
| 9 | Step Functions — Listagem | State machine `b3-data-pipeline` ativa |
| 10 | Step Functions — Definição | JSON da state machine e diagrama visual |
| 11 | EventBridge — Listagem de regras | Regra `schedule-b3-pipeline` habilitada |
| 12 | EventBridge — Detalhes / Programação | Cron `0 9 * * ? *`, próximas execuções |
| 13 | EventBridge — Destinos | Step Functions `b3-data-pipeline` como destino |
