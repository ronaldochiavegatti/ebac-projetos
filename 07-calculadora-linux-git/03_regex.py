noticia = 'Selic vai a 2,75% e supera expectativas é a primeira alta em 6 anos.'
import re

# Padrão para encontrar a taxa Selic (número seguido por %)
padrao_selic = r'\d+,\d+%'

# Padrão para encontrar o ano (número seguido por "anos")
padrao_ano = r'\d+\sano'

# Encontrar a taxa Selic na string
selic = re.search(padrao_selic, noticia).group()

# Encontrar o ano na string
ano = re.search(padrao_ano, noticia).group()

# Remove o texto "ano" para deixar somente o número
ano = ano.split()[0]

# Imprimir os valores encontrados
print("Taxa Selic:", selic)
print("Ano:", ano)
