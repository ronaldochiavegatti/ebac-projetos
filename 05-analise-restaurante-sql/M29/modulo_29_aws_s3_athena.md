# Módulo 29 - Configuração e Uso de AWS S3 e AWS Athena

## Objetivo

Configurar e testar os serviços **AWS S3** e **AWS Athena** para análise de dados em nuvem.

---

## 1. Configuração da Conta AWS

- Acessar a plataforma da AWS e criar uma nova conta
- Seguir as etapas de criação (requer cartão de crédito)
- Acessar o console com as credenciais criadas

---

## 2. AWS S3 - Criação de Buckets

Dois buckets foram criados:

| Bucket | Finalidade |
|---|---|
| `ebac-<nome>-modulo_1` | Armazenamento dos dados brutos |
| `ebac-<nome>-query-results` | Resultados das consultas do AWS Athena |

- Upload do arquivo `credito-aula.csv` no bucket de dados (`ebac-<nome>-modulo_1`)

---

## 3. AWS Athena - Configuração

- Acessar AWS Athena > **Settings**
- Preencher o campo **Query result location** com o bucket:
  `s3://ebac-<nome>-query-results/`
- Salvar configuração

---

## 4. Criação da Tabela

Query DDL executada no console do AWS Athena:

```sql
CREATE EXTERNAL TABLE IF NOT EXISTS clientes (
    id             BIGINT,
    idade          INT,
    sexo           STRING,
    dependentes    INT,
    escolaridade   STRING,
    estado_civil   STRING,
    salario_anual  STRING,
    tipo_cartao    STRING,
    meses_de_relacionamento INT,
    qtd_produtos   BIGINT,
    iteracoes_12m  INT,
    meses_inativo_12m INT,
    limite_credito FLOAT,
    valor_transacoes_12m FLOAT,
    qtd_transacoes_12m INT
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
    'separatorChar' = ',',
    'quoteChar'     = '"',
    'escapeChar'    = '\\'
)
STORED AS TEXTFILE
LOCATION 's3://ebac-<nome>-modulo_1/'
TBLPROPERTIES ('skip.header.line.count' = '1');
```

**Resultado esperado:** `Query successful`

> Substituir `<nome>` pelo primeiro nome, ex: `ebac-andreperez-modulo_1`

---

## 5. Queries de Exploração

### Query 1 — Todos os registros

```sql
SELECT * FROM clientes;
```

- Exportar resultado como `query_1.csv`

---

### Query 2 — Filtro por clientes específicos

```sql
SELECT id, idade, limite_credito
FROM clientes
WHERE id IN (713982108, 768805383);
```

**Resultado esperado:**

| id | idade | limite_credito |
|---|---|---|
| 713982108 | 51 | 3418.56 |
| 768805383 | 45 | 12691.51 |

- Exportar resultado como `query_2.csv`

---

### Query 3 — Média de idade por sexo (filtrado)

```sql
SELECT sexo, ROUND(AVG(idade)) AS media_idade_por_sexo
FROM clientes
GROUP BY sexo
HAVING AVG(idade) < 50;
```

**Resultado esperado:**

| sexo | media_idade_por_sexo |
|---|---|
| F | 49 |

- Exportar resultado como `query_3.csv`

---

## 6. Entrega

- Arquivos `query_1.csv`, `query_2.csv` e `query_3.csv` enviados para a equipe de tutoria da EBAC via Google Colab.

---

## Observações

- O notebook de apoio está disponível no Google Colab: **"Profissão Analista de dados M29 Material de apoio"**
- Tempo estimado para resolução: **90 minutos**
- As queries exatas de criação de tabela e filtros podem variar conforme o notebook oficial da EBAC
