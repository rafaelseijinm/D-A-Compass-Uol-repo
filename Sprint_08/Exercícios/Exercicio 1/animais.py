# Lista contendo 20 nomes de animais
animais = [
    "Cachorro", "Gato", "Leopardo", "Tigre", "Elefante", 
    "Girafa", "Zebra", "Cavalo", "Cobra", "Gaivota",
    "Urso", "Lobo", "Coelho", "Jaguatirica", "Tartaruga",
    "Golfinho", "Lula", "Lagartixa", "Baleia", "Raposa"
]

# Ordenar a lista em ordem crescente
animais_ord = sorted(animais)

# Iterar sobre os itens da lista e imprimir um a um
[print(animal) for animal in animais_ord]

# Armazenar em um arquivo CSV, um item por linha
with open("animais.csv", "w") as arquivo:
    for animal in animais_ord:
        arquivo.write(f"{animal}\n")

print("Arquivo 'animais.csv' criado com sucesso.")
