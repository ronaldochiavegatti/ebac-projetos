# Módulo 35 - Configuração AWS S3 e AWS Athena

## Descrição da Atividade

Configuração e teste dos serviços **AWS S3** e **AWS Athena** para uso durante o curso de Analista de Dados da EBAC.

Dataset base: [Heart Attack Analysis & Prediction Dataset](https://www.kaggle.com/rashikrahmanpritom/heart-attack-analysis-prediction-dataset)

---

## O que foi feito

### 1. Configuração do AWS S3

- Criado bucket: `modulo7-<seu-nome>-ebac`
- Criadas duas pastas dentro do bucket:
  - `cliente/`
  - `transacoes/`
- Carregados os arquivos:
  - `cliente.csv` → pasta `cliente/`
  - `transacoes.csv` → pasta `transacoes/`

> Os arquivos `cliente.csv` e `transacoes.csv` foram obtidos na plataforma da EBAC.
> A tabela de clientes é diferente da utilizada no módulo 6 (lojas alteradas para melhorar os exemplos).

---

### 2. Criação de Tabelas no AWS Athena

- Executada a query de criação de tabela no console do AWS Athena, substituindo `<seu-nome>` no campo `LOCATION` pelo primeiro nome.
- Verificados os resultados esperados no painel de resultados.

---

### 3. Subqueries

#### Query 1
- Executada no console do AWS Athena.
- Resultado conferido no painel de resultados.
- Resultado exportado para arquivo CSV via botão de download.
- Arquivo nomeado como `1.csv`.

---

### 4. Particionamento

#### Configuração

- Criado novo bucket: `transacoes-partition-<seu-nome>`
- Criadas pastas com partições por loja:
  - `id_loja=magalu/`
  - `id_loja=giraffas/`
  - `id_loja=postoshell/`
  - `id_loja=subway/`
  - `id_loja=seveneleven/`
  - `id_loja=extra/`
  - `id_loja=shopee/`
- Carregado o arquivo CSV correspondente a cada loja em sua respectiva pasta.
- Criada a tabela particionada no Athena.
- Partições carregadas.

#### Query 2
- Executada no console do AWS Athena.
- Comparado o tamanho do **data scanned** com a seleção sem particionamento.
- Entrega não obrigatória para esta query.

---

### 5. Visões (Views)

#### Query 3
- Executada no console do AWS Athena.
- Resultado exportado para envio da atividade.

#### Query 4
- Executada no console do AWS Athena.
- Resultado exportado para envio da atividade.

---

## Entrega

Atividade enviada para a equipe de tutoria da EBAC via compartilhamento pelo **Google Colab** (arquivo notebook "Profissão Analista de dados M35 Material de apoio").

---

## Arquivos Entregues

| Arquivo | Descrição |
|--------|-----------|
| `1.csv` | Resultado da Query 1 (Subquery) |
| Resultado Query 3 | Exportado via Athena |
| Resultado Query 4 | Exportado via Athena |
