# Módulo 33 — Configuração e Testes: AWS S3 e AWS Athena

## Objetivo

Configurar e testar os serviços **AWS S3** e **AWS Athena** para utilização ao longo do curso de Analista de Dados da EBAC, utilizando o dataset `heart_disease_dataset_completo.csv`.

---

## Etapas Realizadas

### 1. Preparação

- Acesso ao Google Colab e download do notebook de apoio: **"Profissão Analista de dados M33 Material de apoio"**.
- Dataset utilizado: `heart_disease_dataset_completo.csv` / `heart.csv`.

---

### 2. Configuração do AWS S3

- Acesso ao console do **AWS S3**.
- Criação do bucket: `heart-attack-<seu-nome>-ebac`.
- Upload do arquivo `heart.csv` no bucket criado.

---

### 3. Criação da Tabela no AWS Athena

- Acesso ao console do **AWS Athena**.
- Execução da query de criação de tabela conforme indicado no material de apoio.
- No campo `LOCATION`, o `<seu-nome>` foi substituído pelo primeiro nome do aluno.
- Verificação do resultado esperado no painel de resultados.

---

### 4. Queries — Função COUNT e GROUP BY

| Query | Descrição | Arquivo de Saída |
|-------|-----------|-----------------|
| Query 1 | Consulta inicial com COUNT e GROUP BY | `query1.csv` |
| Query 2 | Contagem total de linhas da tabela com COUNT | `query2.csv` |
| Query 3 | Agrupamento de dados com GROUP BY | `query3.csv` |

- Resultados exportados via botão de download do Athena e nomeados conforme o número da query.

---

### 5. Queries — Funções MIN / MAX / SUM / AVG

| Query | Descrição | Arquivo de Saída |
|-------|-----------|-----------------|
| Query 4 | Uso de funções de agregação (MIN, MAX, SUM, AVG) com GROUP BY | `query4.csv` |
| Query 5 | Variação das funções de agregação — observação das diferenças em relação à Query 4 | `query5.csv` |

---

### 6. Query — Função HAVING

| Query | Descrição | Arquivo de Saída |
|-------|-----------|-----------------|
| Query 6 | Filtragem de grupos com a cláusula HAVING | `query6.csv` |

---

## Entrega

- Resultados das queries exportados em arquivos `.csv` nomeados por número (`query1.csv` a `query6.csv`).
- Notebook compartilhado com a equipe de tutoria da EBAC via Google Colab.

---

## Serviços AWS Utilizados

- **AWS S3** — armazenamento do dataset em bucket dedicado.
- **AWS Athena** — execução de queries SQL sobre os dados armazenados no S3.

---

## Dataset

- **Arquivo:** `heart.csv`
- **Tema:** Doenças cardíacas (`heart disease dataset`)
