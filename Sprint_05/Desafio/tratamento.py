import pandas as pd

caminho_csv = 'convenios-itr.csv'
df = pd.read_csv(caminho_csv, delimiter=';')

df['NomeColuna'] = df['NomeColuna'].astype('Tipo')

print(df['NomeColuna'].dtype)


