import os

def extrai_coluna_csv(nome_arquivo: str, indice_coluna: int, tipo_dado: str):
    coluna = []
    # O caminho para o arquivo deve começar com '../../data/'
    caminho_arquivo = os.path.join('../../data/', nome_arquivo)
    with open(caminho_arquivo, mode='r', encoding='utf8') as arquivo:
        # lê o cabeçalho
        header = arquivo.readline()
        # lê a primeira linha
        linha = arquivo.readline()
        while linha:
            # quebra a string nas virgulas e salva os resultados em uma lista
            valores = linha.strip().split(',')
            # seleciona o elemento da lista pelo índice fornecido
            valor = valores[indice_coluna]
            # usa a estrutura de decisão para converter o tipo de dado
            if tipo_dado == 'int':
                valor = int(valor)
            elif tipo_dado == 'str':
                valor = str(valor)
            else:
                raise ValueError("tipo_dado deve ser 'str' ou 'int'")
            # salva o valor na lista de coluna
            coluna.append(valor)
            # lê uma nova linha
            linha = arquivo.readline()
    return coluna

# Exemplo de uso da função
valor_manutencao = extrai_coluna_csv(nome_arquivo='carros.csv', indice_coluna=2, tipo_dado='str')
print(valor_manutencao)
