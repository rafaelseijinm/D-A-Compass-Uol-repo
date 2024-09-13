import pandas as pd
import matplotlib.pyplot as plt

# Caminho do arquivo
file_path = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Desafio\googleplaystore.csv'
with open('arquivo_texto.txt', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()
print(conteudo, end='')