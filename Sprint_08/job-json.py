import sys
from pyspark.context import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from datetime import datetime
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

# Parâmetros
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'input_data', 'output_data'])
input_movies = args['input_data']
output_path = args['output_data']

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

# Lendo os dados de filmes da camada RAW (JSON)
df_movies = spark.read.format("json") \
    .option("inferSchema", "true") \
    .option("multiline", "true") \
    .load(input_movies)


# Salvando os dados de filmes na camada Trusted
df_movies.write.mode("overwrite") \
    .format("parquet") \
    .save(f"{output_path}/TMDB/{year}/{month}/{day}")


job.commit()
