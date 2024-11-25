import json
import boto3
import requests
import pandas as pd
from datetime import datetime

# Configurando API e S3
api_key = '5682492bd7f2ac3f31ffcc3281d1c32a'
base_url = 'https://api.themoviedb.org/3/discover/movie'
bucket_name = 'data-lake-do-rafael'

# Inicializa o cliente S3
s3 = boto3.client('s3')

def fetch_movies():
    # Parâmetros para a requisição
    params = {
        'api_key': api_key,
        'sort_by': 'vote_average.asc',  # Ordena por nota (vote average) crescente
        'vote_count.gte': 10,           # Somente filmes com mais de 10 votos
        'page': 1                       # Começa pela primeira página
    }

    movies = []
    while len(movies) < 100: # Limitando a 100
        response = requests.get(base_url, params=params)
        if response.status_code != 200:
            print("Erro na requisição:", response.status_code)
            break

        data = response.json()
        results = data.get('results', [])
        movies.extend(results)
        
        if len(movies) >= 100:
            break
        params['page'] += 1

    # Ordenar pelo "vote_average" e pegar os 100 primeiros
    movies_df = pd.DataFrame(movies).sort_values(by='vote_average').head(100)
    movies_df['vote_average'] = movies_df['vote_average'].round(1)

    # Convertendo o DataFrame para JSON
    movies_json = movies_df[['title', 'vote_average', 'vote_count']].to_dict(orient='records')
    return movies_json

def lambda_handler(event, context):
    # Busca os filmes com as menores notas
    movies_json = fetch_movies()

    # Data atual
    now = datetime.now()
    year = now.strftime("%Y")
    month = now.strftime("%m")
    day = now.strftime("%d")

    # Definir o caminho do arquivo no S3 com o padrão da imagem
    s3_path = f"raw/tmdb/movies/{year}/{month}/{day}/piores_filmes.json"

    # Salvar o JSON no bucket S3 com indentação para maior legibilidade
    formatted_json = json.dumps(movies_json, ensure_ascii=False, indent=4)

    # Salvar o JSON no bucket S3
    s3.put_object(
        Bucket=bucket_name,
        Key=s3_path,
        Body=formatted_json,
        ContentType='application/json'
    )

    return {
        'statusCode': 200,
        'body': json.dumps({'message': 'Arquivo JSON salvo no S3 com sucesso', 's3_path': s3_path})
    }
