import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Carregando o arquivo nomes.csv do S3
caminho_entrada = "s3://data-lake-do-rafael/lab-glue/input/nomes.csv"
df_nomes = spark.read.csv(caminho_entrada, header=True, inferSchema=True)

# Passo 1 - Imprimindo o schema
df_nomes.printSchema()

# Passo 2 - Convertendo a coluna 'nome' para uppercase (maiúsculo)
df_nomes = df_nomes.selectExpr("upper(nome) as nome", "ano", "sexo")  # Usa expressão SQL para uppercase

# Passo 3 - Imprimindo a contagem de linhas no DataFrame
print("Contagem de linhas:", df_nomes.count())

# Passo 4 - Agrupando por 'ano' e 'sexo', contando registros e imprimindo
contagem_nomes = df_nomes.groupBy("ano", "sexo").count()
contagem_nomes.show()

# Passo 5 - Ordenando o DataFrame pelo 'ano' (recente primeiro)
df_nomes = df_nomes.sort(df_nomes["ano"].desc())

# Passo 6 - Encontrando o nome feminino com mais registros e o ano correspondente
nome_fem = df_nomes.filter(df_nomes["sexo"] == "F") \
                   .groupBy("nome", "ano") \
                   .count() \
                   .sort("count", ascending=False) \
                   .first()
if nome_fem:
    print(f"Nome feminino mais comum: {nome_fem['nome']} no ano {nome_fem['ano']}")

# Passo 7 - Encontrando o nome masculino com mais registros e o ano correspondente
nome_masc = df_nomes.filter(df_nomes["sexo"] == "M") \
                    .groupBy("nome", "ano") \
                    .count() \
                    .sort("count", ascending=False) \
                    .first()
if nome_masc:
    print(f"Nome masculino mais comum: {nome_masc['nome']} no ano {nome_masc['ano']}")

# Passo 8 - Total de registros por ano
total_registros_ano = df_nomes.groupBy("ano").count().sort("ano")
total_registros_ano.show(10)

# Passo 9 - Registrando o resultado no S3 particionado como foi requisitado
caminho_saida = "s3://data-lake-do-rafael/lab-glue/frequencia_registro_nomes_eua"
df_nomes.write.mode("overwrite").format("json").partitionBy("sexo", "ano").save(caminho_saida)

job.commit()
