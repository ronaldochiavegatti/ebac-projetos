from functools import reduce
import math

emprestimos = []
with open(file='../../data/credito.csv', mode='r', encoding='utf8') as fp:
    fp.readline()  # cabeçalho
    linha = fp.readline()
    while linha:
        linha_emprestimo = {}
        linha_elementos = linha.strip().split(sep=',')
        linha_emprestimo['id_vendedor'] = linha_elementos[0]
        linha_emprestimo['valor_emprestimos'] = linha_elementos[1]
        linha_emprestimo['quantidade_emprestimos'] = linha_elementos[2]
        linha_emprestimo['data'] = linha_elementos[3]
        emprestimos.append(linha_emprestimo)
        linha = fp.readline()

valor_emprestimos_lista = list(map(lambda x: float(x['valor_emprestimos']), emprestimos))
valor_emprestimos_filtrado = list(filter(lambda x: x > 0, valor_emprestimos_lista))
media_aritmetica = reduce(lambda x, y: x + y, valor_emprestimos_filtrado) / len(valor_emprestimos_filtrado)

# Calcula a média aritmética dos valores filtrados
media_valor_emprestimos = reduce(lambda x, y: x + y, valor_emprestimos_filtrado) / len(valor_emprestimos_filtrado)

# Passo 2: Calcula o quadrado das diferenças usando map (sem converter para lista)
quadrado_diferencas = map(lambda x: (x - media_valor_emprestimos) ** 2, valor_emprestimos_filtrado)

# Passo 3: Calcula a soma dos quadrados das diferenças usando reduce
soma_quadrado_diferencas = reduce(lambda x, y: x + y, quadrado_diferencas)

# Passo 4: Calcula o desvio padrão amostral
desvio_padrao_emprestimos = math.sqrt(soma_quadrado_diferencas / (len(valor_emprestimos_filtrado) - 1))

print(desvio_padrao_emprestimos)
