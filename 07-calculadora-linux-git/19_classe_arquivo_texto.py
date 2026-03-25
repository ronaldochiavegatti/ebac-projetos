class ArquivoTexto(object):
    def __init__(self, arquivo: str):
        # Define o caminho do arquivo
        self.arquivo = f"/data/{arquivo}"
        self.conteudo = []
        # Extrai o conteúdo do arquivo
        self.extrair_conteudo()

    def extrair_conteudo(self):
        try:
            # Abre o arquivo e lê todas as linhas
            with open(self.arquivo, 'r', encoding='utf-8') as f:
                self.conteudo = f.readlines()
        except FileNotFoundError:
            # Captura e exibe erro se o arquivo não for encontrado
            print(f"Arquivo '{self.arquivo}' não encontrado.")
        except Exception as e:
            # Captura e exibe outros erros que possam ocorrer durante a leitura
            print(f"Ocorreu um erro ao ler o arquivo: {e}")

    def extrair_linha(self, numero_linha: int):
        # Verifica se o número da linha está dentro do intervalo válido
        if numero_linha < 1 or numero_linha > len(self.conteudo):
            return "Número da linha fora do intervalo."
        # Retorna a linha especificada sem espaços em branco nas extremidades
        return self.conteudo[numero_linha - 1].strip()


# Exemplo de uso
musica = ArquivoTexto('musica.txt')
# Imprime o conteúdo completo do arquivo
print(musica.conteudo)

# Testando o método extrair_linha
# Deve imprimir a terceira linha do arquivo
print(musica.extrair_linha(3))
# Deve imprimir "Número da linha fora do intervalo." se a linha não existir
print(musica.extrair_linha(100))
