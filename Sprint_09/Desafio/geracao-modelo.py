import pandas as pd

# Caminho para o arquivo Parquet
file_path = 'Desafio\csv.parquet'

# Lendo o arquivo Parquet
df = pd.read_parquet(file_path)

# Exibindo as primeiras linhas do arquivo para entender os dados
print(df.head())

# Criando o modelo para db.diagram
columns = df.columns
diagram_model = f"""
Table Movies {{
"""

# Adicionando colunas ao modelo
for col in columns:
    diagram_model += f"  {col} string\n"

diagram_model += "}"
print(diagram_model)
