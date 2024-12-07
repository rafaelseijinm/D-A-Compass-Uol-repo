import sys
from pyspark.context import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from datetime import datetime
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

# Parâmetros do Job
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'trusted_path', 'refined_path'])
trusted_path = args['trusted_path']
refined_path = args['refined_path']

# Criar o contexto Spark e Glue
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Lendo os dados da camada Trusted
trusted_data = spark.read.format("parquet").load(trusted_path)

# Criando a dimensão 'dim_movies'
dim_movies = trusted_data.select(
    F.col("original_title").alias("original_title"),  # Título original do filme
    F.col("title").alias("title"),                  # Título traduzido/alternativo
    F.col("release_date").alias("release_date"),    # Data de lançamento
    F.col("genre").alias("genre"),                  # Gênero traduzido
    F.col("genre_ids").alias("genre_ids")           # Lista de IDs de gênero (rastreamento)
).dropDuplicates()

# Adicionando um ID único para os filmes
dim_movies = dim_movies.withColumn("id_movie", F.monotonically_increasing_id())

# Criando a tabela fato 'fact_movie_metrics'
fact_movie_metrics = trusted_data.select(
    F.col("original_title").alias("original_title"),  # Para associação com a dimensão
    F.col("popularity").alias("popularity"),          # Popularidade do filme
    F.col("vote_average").alias("vote_average"),      # Nota média
    F.col("vote_count").alias("vote_count")           # Contagem de votos
)

# Associando IDs da dimensão com a tabela fato
fact_movie_metrics = fact_movie_metrics.join(
    dim_movies, on="original_title", how="inner"
).select(
    F.col("id_movie"),         # Referência para a dimensão
    F.col("popularity"),
    F.col("vote_average"),
    F.col("vote_count")
)

# Salvando a dimensão 'dim_movies'
dim_movies.write.mode("overwrite").format("parquet").save(f"{refined_path}/dim_movies/")

# Salvando a tabela fato 'fact_movie_metrics'
fact_movie_metrics.write.mode("overwrite").format("parquet").save(f"{refined_path}/fact_movie_metrics/")

# Finalizando o Job
job.commit()

print("Dados transformados e salvos na camada Refined com sucesso.")
