# Módulo 6 - Configuração e Uso de AWS S3 e AWS Athena

## Objetivo

Configurar e testar os serviços **AWS S3** e **AWS Athena** para utilização durante o curso de Analista de Dados da EBAC.

Dataset base: [Heart Attack Analysis & Prediction Dataset](https://www.kaggle.com/rashikrahmanpritom/heart-attack-analysis-prediction-dataset)

---

## Etapas Realizadas

### 1. Configuração do AWS S3

- Acesso ao console do **AWS S3**
- Criação do bucket: `modulo6-<seu-nome>-ebac`
- Criação de duas pastas dentro do bucket:
  - `cliente`
  - `transacoes`
- Upload dos arquivos CSV:
  - `cliente.csv` → pasta `modulo6-<seu-nome>-ebac/cliente/`
  - `transacoes.csv` → pasta `modulo6-<seu-nome>-ebac/transacoes/`

---

### 2. Criação das Tabelas no AWS Athena

- Acesso ao console do **AWS Athena**
- Execução das queries de criação de tabelas conforme o material de apoio
- No campo `LOCATION`, o `<seu-nome>` foi substituído pelo primeiro nome do aluno
- Verificação dos resultados no painel de resultados do Athena

---

### 3. Queries Executadas

#### Função UNION

**Query 1**
- Execução da query com função `UNION` no Athena
- Verificação do resultado no painel
- Exportação do resultado para arquivo CSV (`1.csv`)

---

#### Junções INNER / CROSS JOIN

**Query 2**
- Execução da query com `INNER JOIN`
- Verificação do resultado no painel
- Exportação do resultado para arquivo CSV (`2.csv`)

**Query 3**
- Execução da query com `CROSS JOIN`
- Verificação parcial do resultado no painel
- Exportação do resultado para arquivo CSV (`3.csv`)

---

#### Junções LEFT / RIGHT JOIN

**Query 4**
- Execução da query com `LEFT JOIN`
- Verificação parcial do resultado no painel
- Exportação do resultado para arquivo CSV (`4.csv`)

**Query 5**
- Execução da query com `RIGHT JOIN`
- Verificação parcial do resultado no painel
- Exportação do resultado para arquivo CSV (`5.csv`)

---

## Arquivos Gerados

| Arquivo       | Conteúdo                          |
|---------------|-----------------------------------|
| `1.csv`       | Resultado da Query 1 (UNION)      |
| `2.csv`       | Resultado da Query 2 (INNER JOIN) |
| `3.csv`       | Resultado da Query 3 (CROSS JOIN) |
| `4.csv`       | Resultado da Query 4 (LEFT JOIN)  |
| `5.csv`       | Resultado da Query 5 (RIGHT JOIN) |

---

## Entrega

Atividade enviada para a equipe de tutoria da EBAC via compartilhamento pelo **Google Colab**, conforme orientação do material de apoio "Profissão Analista de Dados M34 Material de apoio".

---

*Tempo estimado para resolução: 2 horas*
