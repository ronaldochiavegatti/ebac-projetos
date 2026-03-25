import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Carregar os dados do arquivo CSV
df_coke = pd.read_csv('/data/df_coke.csv', index_col=0)

# Verificar se há uma coluna de datas ou outro identificador
# Supondo que não exista, criaremos uma nova coluna para o eixo x começando de zero
df_coke['x_axis'] = range(len(df_coke))

# Criar uma figura e eixos para o gráfico
fig, axs = plt.subplots(1, figsize=(8, 8))

# Criar o gráfico de linha usando seaborn
plot = sns.lineplot(data=df_coke, x='x_axis', y='open', ax=axs)

# Exibir o gráfico
plt.show()
