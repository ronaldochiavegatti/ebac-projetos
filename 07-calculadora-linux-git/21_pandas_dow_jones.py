import pandas as pd

df = pd.read_csv('/data/dow_jones_index.csv')

# Filtrar os dados para a empresa Coca-Cola (KO)
df_coke = df[df['stock'] == 'KO']

# Selecionar as colunas de interesse junto com a coluna 'stock'
df_coke = df_coke[['stock', 'open', 'close', 'high', 'low']]

# Remover o caractere $ e converter as colunas de string para float (exceto a coluna 'stock')
df_coke[['open', 'close', 'high', 'low']] = df_coke[['open', 'close', 'high', 'low']].replace({'\$': ''}, regex=True).astype(float)

# O DataFrame final está armazenado em df_coke
