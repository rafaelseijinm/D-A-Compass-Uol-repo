from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Check Hadoop Version") \
    .getOrCreate()

print("Spark version:", spark.version)
