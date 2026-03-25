import os

def extrai_linha_txt(nome_arquivo: str, numero_linha: int):
    palavras_linha = []

    # O caminho para o arquivo deve começar com "../../data/"
    caminho_arquivo = os.path.join('../../data/', nome_arquivo)
    with open(caminho_arquivo, mode='r', encoding='utf8') as arquivo:
        # Itera sobre as linhas do arquivo
        for i, linha in enumerate(arquivo, start=1):
            if i == numero_linha:
                # Quebra a linha em palavras com o comando split, usando o espaço ' ' como separador
                palavras_linha = linha.split(' ')
                break

    return palavras_linha

# Exemplo de uso da função
linha10 = extrai_linha_txt(nome_arquivo='musica.txt', numero_linha=10)
print(linha10)
