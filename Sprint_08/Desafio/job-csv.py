import sys
from pyspark.context import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from datetime import datetime
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

# Parâmetros
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'input_movies', 'input_series', 'output_path'])
input_movies = args['input_movies']
input_series = args['input_series']
output_path = args['output_path']

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Data Atual
current_date = datetime.now()
year = current_date.strftime("%Y")
month = current_date.strftime("%m")
day = current_date.strftime("%d")

# Tratamento do DF
def process_dataframe(df):
    # Remove duplicatas
    df = df.dropDuplicates()
    # Remove linhas onde todos os valores são nulos
    df = df.dropna(how="all")
    # Remove colunas onde todos os valores são nulos
    non_empty_columns = [col for col in df.columns if not df.select(F.col(col)).dropna().rdd.isEmpty()]
    df = df.select(*non_empty_columns)
    return df

# Lendo os dados de filmes da camada RAW (CSV)
df_movies = spark.read.format("csv") \
    .option("delimiter", "|") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(input_movies)


# Salvando os dados de filmes na camada Trusted
df_movies.write.mode("overwrite") \
    .format("parquet") \
    .save(f"{output_path}/Local/Movies/{year}/{month}/{day}")

# Lendo os dados de séries da camada RAW (CSV)
df_series = spark.read.format("csv") \
    .option("delimiter", "|") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(input_series)


# Salvando os dados de séries na camada Trusted
df_series.write.mode("overwrite") \
    .format("parquet") \
    .save(f"{output_path}/Local/Series/{year}/{month}/{day}")

job.commit()
