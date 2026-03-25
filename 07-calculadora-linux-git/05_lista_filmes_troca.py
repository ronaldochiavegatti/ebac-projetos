# Lista inicial com os 10 primeiros filmes mais bem avaliados no IMDB
filmes = [
    "The Shawshank Redemption",
    "The Godfather",
    "The Dark Knight",
    "The Godfather Part II",
    "12 Angry Men",
    "Schindler's List",
    "The Lord of the Rings: The Return of the King",
    "Pulp Fiction",
    "The Good, the Bad and the Ugly",
    "The Lord of the Rings: The Fellowship of the Ring"
]

# Imprime a lista original
print("Lista original:", filmes)

# Troca a posição do primeiro e do segundo filme da lista
primeiro_filme = filmes.pop(0)
filmes.insert(1, primeiro_filme)

# Imprime a lista após a troca
print("Lista após a troca:", filmes)
