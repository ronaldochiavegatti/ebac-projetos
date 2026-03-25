filmes = [
    'The Shawshank Redemption',
    'The Godfather',
    'The Dark Knight',
    'The Godfather Part II',
    'The Godfather',
    '12 Angry Men',
    'Schindler\'s List',
    'The Lord of the Rings: The Return of the King',
    'Pulp Fiction',
    'The Shawshank Redemption',
    'The Lord of the Rings: The Fellowship of the Ring',
    'The Good, the Bad and the Ugly',
    'Pulp Fiction'
]

# Imprime a lista original
print("Lista original:", filmes)

# Troca a posição do primeiro e do segundo filme da lista
primeiro_filme = filmes.pop(0)
filmes.insert(1, primeiro_filme)

# Imprime a lista após a troca
print("Lista após a troca:", filmes)

# Remove duplicados convertendo para conjunto e depois de volta para lista
filmes = list(set(filmes))

# Imprime a lista sem duplicados
print("Lista sem duplicados:", filmes)
