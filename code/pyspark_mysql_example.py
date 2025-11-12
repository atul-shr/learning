"""
PySpark MySQL Example
Connect to MySQL database and perform operations
"""

import os
from pyspark.sql import SparkSession

def create_spark_session():
    """Create a Spark session"""
    spark = SparkSession.builder \
        .appName("PySpark-MySQL") \
        .master("local[*]") \
        .config("spark.driver.memory", "2g") \
        .config("spark.executor.memory", "2g") \
        .config("spark.jars.packages", "mysql:mysql-connector-java:8.0.33") \
        .getOrCreate()
    
    return spark

def connect_to_mysql(spark):
    """
    Connect to MySQL database and read data
    """
    
    # Database configuration
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_port = os.environ.get('DB_PORT', '3306')
    db_user = os.environ.get('DB_USER', 'spark_user')
    db_password = os.environ.get('DB_PASSWORD', 'spark_password')
    db_name = os.environ.get('DB_NAME', 'spark_db')
    
    jdbc_url = f"jdbc:mysql://{db_host}:{db_port}/{db_name}"
    
    print(f"📌 Connecting to MySQL: {jdbc_url}")
    
    try:
        # Read employees table
        employees_df = spark.read \
            .format("jdbc") \
            .option("url", jdbc_url) \
            .option("dbtable", "employees") \
            .option("user", db_user) \
            .option("password", db_password) \
            .option("driver", "com.mysql.cj.jdbc.Driver") \
            .load()
        
        print("\n✅ Successfully connected to MySQL!")
        print("\n📊 Employees Table:")
        employees_df.show()
        
        # Read sales table
        sales_df = spark.read \
            .format("jdbc") \
            .option("url", jdbc_url) \
            .option("dbtable", "sales") \
            .option("user", db_user) \
            .option("password", db_password) \
            .option("driver", "com.mysql.cj.jdbc.Driver") \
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
        print(f"❌ Error connecting to MySQL: {str(e)}")
        print("\nMake sure:")
        print("  - MySQL container is running")
        print("  - Database credentials are correct")
        print("  - JDBC driver is available")
        raise

def write_to_mysql(spark, data_df):
    """
    Write data back to MySQL
    """
    
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_port = os.environ.get('DB_PORT', '3306')
    db_user = os.environ.get('DB_USER', 'spark_user')
    db_password = os.environ.get('DB_PASSWORD', 'spark_password')
    db_name = os.environ.get('DB_NAME', 'spark_db')
    
    jdbc_url = f"jdbc:mysql://{db_host}:{db_port}/{db_name}"
    
    try:
        data_df.write \
            .format("jdbc") \
            .option("url", jdbc_url) \
            .option("dbtable", "analytics_results") \
            .option("user", db_user) \
            .option("password", db_password) \
            .option("driver", "com.mysql.cj.jdbc.Driver") \
            .mode("overwrite") \
            .save()
        
        print("\n✅ Data written to MySQL successfully!")
        
    except Exception as e:
        print(f"❌ Error writing to MySQL: {str(e)}")

if __name__ == "__main__":
    # Create Spark session
    spark = create_spark_session()
    
    # Connect to MySQL
    employees_df, sales_df, result_df = connect_to_mysql(spark)
    
    # Write results back (optional)
    # write_to_mysql(spark, result_df)
    
    print("\n✨ Example completed successfully!")
    spark.stop()
