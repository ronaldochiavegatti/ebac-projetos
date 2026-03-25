valor_venda = []

with open(file='../../data/carros.csv', mode='r', encoding='utf8') as arquivo:
    # lê o cabeçalho
    header = arquivo.readline()
    # lê a primeira linha
    linha = arquivo.readline()
    while linha:
        # quebra a string nas virgulas e salva os resultados em uma lista
        valores = linha.strip().split(',')
        # seleciona o segundo elemento da lista
        valor = valores[1]
        # salva o valor na lista de valor_venda
        valor_venda.append(valor)
        # lê uma nova linha
        linha = arquivo.readline()

print(valor_venda)
