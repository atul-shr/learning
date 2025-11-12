"""
PySpark PostgreSQL Example
Connect to PostgreSQL database and perform operations
"""

import os
from pyspark.sql import SparkSession

def create_spark_session():
    """Create a Spark session"""
    spark = SparkSession.builder \
        .appName("PySpark-PostgreSQL") \
        .master("local[*]") \
        .config("spark.driver.memory", "2g") \
        .config("spark.executor.memory", "2g") \
        .config("spark.jars.packages", "org.postgresql:postgresql:42.7.2") \
        .getOrCreate()
    
    return spark

def connect_to_postgresql(spark):
    """
    Connect to PostgreSQL database and read data
    """
    
    # Database configuration
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_port = os.environ.get('DB_PORT', '5432')
    db_user = os.environ.get('DB_USER', 'spark_user')
    db_password = os.environ.get('DB_PASSWORD', 'spark_password')
    db_name = os.environ.get('DB_NAME', 'spark_db')
    
    jdbc_url = f"jdbc:postgresql://{db_host}:{db_port}/{db_name}"
    
    properties = {
        "user": db_user,
        "password": db_password,
        "driver": "org.postgresql.Driver"
    }
    
    print(f"📌 Connecting to PostgreSQL: {jdbc_url}")
    
    try:
        # Read employees table
        employees_df = spark.read \
            .format("jdbc") \
            .option("url", jdbc_url) \
            .option("dbtable", "employees") \
            .option("user", db_user) \
            .option("password", db_password) \
            .option("driver", "org.postgresql.Driver") \
            .load()
        
        print("\n✅ Successfully connected to PostgreSQL!")
        print("\n📊 Employees Table:")
        employees_df.show()
        
        # Read sales table
        sales_df = spark.read \
            .format("jdbc") \
            .option("url", jdbc_url) \
            .option("dbtable", "sales") \
            .option("user", db_user) \
            .option("password", db_password) \
            .option("driver", "org.postgresql.Driver") \
            .load()
        
        print("\n📊 Sales Table:")
        sales_df.show()
        
        # Perform analytics
        print("\n📈 Sales Analytics:")
        sales_df.createOrReplaceTempView("sales")
        employees_df.createOrReplaceTempView("employees")
        
        # Join and aggregate
        result = spark.sql("""
            SELECT 
                e.name,
                e.department,
                COUNT(s.id) as total_sales,
                SUM(s.quantity * s.price) as total_revenue
            FROM employees e
            LEFT JOIN sales s ON e.id = s.employee_id
            GROUP BY e.id, e.name, e.department
            ORDER BY total_revenue DESC
        """)
        
        print("\n💰 Sales by Employee:")
        result.show()
        
        return employees_df, sales_df, result
        
    except Exception as e:
        print(f"❌ Error connecting to PostgreSQL: {str(e)}")
        print("\nMake sure:")
        print("  - PostgreSQL container is running")
        print("  - Database credentials are correct")
        print("  - JDBC driver is available")
        raise

def write_to_postgresql(spark, data_df):
    """
    Write data back to PostgreSQL
    """
    
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_port = os.environ.get('DB_PORT', '5432')
    db_user = os.environ.get('DB_USER', 'spark_user')
    db_password = os.environ.get('DB_PASSWORD', 'spark_password')
    db_name = os.environ.get('DB_NAME', 'spark_db')
    
    jdbc_url = f"jdbc:postgresql://{db_host}:{db_port}/{db_name}"
    
    try:
        data_df.write \
            .format("jdbc") \
            .option("url", jdbc_url) \
            .option("dbtable", "analytics_results") \
            .option("user", db_user) \
            .option("password", db_password) \
            .option("driver", "org.postgresql.Driver") \
            .mode("overwrite") \
            .save()
        
        print("\n✅ Data written to PostgreSQL successfully!")
        
    except Exception as e:
        print(f"❌ Error writing to PostgreSQL: {str(e)}")

if __name__ == "__main__":
    # Create Spark session
    spark = create_spark_session()
    
    # Connect to PostgreSQL
    employees_df, sales_df, result_df = connect_to_postgresql(spark)
    
    # Write results back (optional)
    # write_to_postgresql(spark, result_df)
    
    print("\n✨ Example completed successfully!")
    spark.stop()
