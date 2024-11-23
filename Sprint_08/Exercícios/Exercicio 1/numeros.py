import random

# Criando uma lista com 250 números inteiros aleatorios de 1 até 1000
lista_int = [random.randint(1, 1000) for _ in range(250)]

# Revertendo a lista
lista_int.reverse()

# Imprimir
print(lista_int)

