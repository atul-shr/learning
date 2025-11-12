import os
import sys

# Automatically find and use Java 17
os.environ['JAVA_HOME'] = '/Library/Java/JavaVirtualMachines/jdk-17.jdk/Contents/Home'

# Workaround for Java + Hadoop compatibility issues
os.environ['USER'] = os.environ.get('USER', 'pyspark_user')
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'

import pyspark
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("MySparkApp") \
    .master("local[1]") \
    .config("spark.sql.shuffle.partitions", "1") \
    .config("spark.driver.memory", "1g") \
    .getOrCreate()

print("✅ Spark session created successfully!")
print(f"Spark version: {spark.version}")