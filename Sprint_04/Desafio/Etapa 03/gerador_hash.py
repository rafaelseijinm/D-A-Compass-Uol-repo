import hashlib

while True:
    entrada = input("Digite uma string (ou 'sair' para encerrar): ")

    if entrada.lower() == 'sair':
        print("Encerrando o programa...")
        break

    hash_sha1 = hashlib.sha1(entrada.encode())

    print(f"O hash SHA-1 da string é: {hash_sha1.hexdigest()}")
