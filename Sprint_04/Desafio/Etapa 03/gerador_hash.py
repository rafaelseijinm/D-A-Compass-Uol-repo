import hashlib

entrada = input("Digite uma string: ")

hash_sha1 = hashlib.sha1(entrada.encode())

print(f"O hash SHA-1 da string é: {hash_sha1.hexdigest()}")
