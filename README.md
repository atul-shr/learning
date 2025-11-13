# PySpark + Jupyter Lab Development Environment

A complete, production-ready Docker-based development environment for PySpark data processing with integrated Jupyter Lab, VS Code Server, and PostgreSQL/MySQL databases.

## 🎯 Features

### 🚀 Core Technologies
- **PySpark 3.5.1** — Distributed data processing and analytics
- **Jupyter Lab** — Interactive notebook environment for exploratory analysis
- **Code-server** — Web-based VS Code for editing and development
- **PostgreSQL 15** — Primary relational database with sample data
- **MySQL 8.0** — Alternative database option
- **pgAdmin 4** — PostgreSQL web management interface

### 💻 Development Tools
- **Python 3.9** — Optimized for PySpark compatibility
- **Java 21** — Required for Spark execution engine
- **Pre-installed Extensions** — SQL Tools, Python support in code-server
- **JDBC Drivers** — PostgreSQL (42.7.2) auto-loaded via Spark packages
- **Data Persistence** — /workspace/data for outputs, mounts for code

### 🔌 Connectivity
- PySpark configured to access PostgreSQL via JDBC
- Environment variables pre-populated for database connectivity
- SQLTools in code-server for SQL query development
- pgAdmin for visual database management

## 📊 Benefits

### ✅ For Data Engineers & Scientists
- **No Local Setup Required** — Everything runs in Docker (no Java/Spark conflicts)
- **Interactive Development** — Jupyter Lab for iterative analysis and visualization
- **SQL Integration** — Write SQL queries and execute PySpark in the same notebook
- **Reproducible Environment** — Same setup across dev, test, and production
- **Easy File Processing** — Mount local directories into /workspace/code and /workspace/data

### ✅ For DevOps & Infrastructure
- **Single Docker Image** — All tools bundled; no dependency hell
- **Health Checks** — Built-in health checks for PostgreSQL/MySQL
- **Volume Persistence** — Database data persists across container restarts
- **Network Isolation** — Services run on a dedicated Docker network
- **Multi-Database Support** — PostgreSQL + MySQL side-by-side for testing

### ✅ For Teams
- **Version Controlled** — Dockerfile and docker-compose.yml in git
- **Scalable** — Easy to add new services (Redis, Kafka, etc.)
- **Documentation** — Pre-configured with sample data and example scripts
- **Consistent Credentials** — Pre-set (dev only; use secrets for production)

## 🌐 Access Points

| Service | URL | Authentication | Purpose |
|---------|-----|-----------------|---------|
| **Jupyter Lab** | http://localhost:8889 | None (dev mode) | Interactive PySpark + SQL |
| **VS Code (code-server)** | http://localhost:8443 | See `docker-compose.yml` | Code editing + SQL extensions |
| **Spark UI** | http://localhost:4040 | None | Job monitoring & logs |
| **pgAdmin** | http://localhost:5050 | See `docker-compose.yml` | PostgreSQL GUI |
| **PostgreSQL** | localhost:5432 | See `docker-compose.yml` | Direct DB connection |
| **MySQL** | localhost:3306 | See `docker-compose.yml` | Alternative DB |

## 🚀 Quick Start

### Prerequisites
- Docker Desktop installed ([download](https://www.docker.com/products/docker-desktop))
- 4GB+ free disk space
- No local Java/Spark installation needed

### Step 1: Clone or Navigate to Project
```bash
cd /Users/atulsharma/PycharmProjects/learning
```

### Step 2: Start the Environment
```bash
docker-compose up -d
```

**Wait 10-15 seconds for services to start**, then verify:
```bash
docker-compose ps
```

### Step 3: Open Jupyter Lab
Navigate to **http://localhost:8889** in your browser and create a new Python 3 notebook.

### Step 4: Run Your First PySpark Query
Paste this in a Jupyter cell and run (update credentials from `docker-compose.yml` if changed):

```python
from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("QuickStart") \
    .master("local[*]") \
    .config("spark.jars.packages", "org.postgresql:postgresql:42.7.2") \
    .getOrCreate()

# Read from PostgreSQL
# Update host, database, user, password as needed from docker-compose.yml
df = spark.read.format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/spark_db") \
    .option("dbtable", "employees") \
    .option("user", "spark_user") \
    .option("password", "spark_password") \
    .option("driver", "org.postgresql.Driver") \
    .load()

# Display results
df.show()
```

## 📁 Project Structure

```
learning/
├── Dockerfile                      # Docker image definition
├── docker-compose.yml              # Service orchestration
├── README.md                       # This file
│
├── src/                            # PySpark Python scripts
│   ├── pyspark_postgres_example.py
│   ├── pyspark_mysql_example.py
│   └── [your-scripts].py
│
├── scripts/                        # Helper & startup scripts
│   ├── start.sh                    # Launches code-server + Jupyter Lab
│   ├── run_pyspark.sh             # Helper to run scripts in container
│   └── docker_setup.sh            # Interactive setup menu
│
├── sql/                            # Database initialization
│   ├── init-db.sql                # PostgreSQL schema + sample data
│   └── init-db-mysql.sql          # MySQL schema + sample data
│
├── data/                           # Output/data persistence (mounted)
│   └── [outputs].csv/.parquet
│
├── docs/                           # Documentation
│   └── README_DOCKER.md
│
└── legacy/                         # Deprecated wrappers (for reference)
```

## 📝 Common Workflows

### Workflow 1: Exploratory Data Analysis (EDA)
```python
# In Jupyter Lab:
import pandas as pd
import matplotlib.pyplot as plt
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("EDA").master("local[*]").getOrCreate()

# Load and explore data
df = spark.read.format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/spark_db") \
    .option("dbtable", "sales") \
    .option("user", "spark_user") \
    .option("password", "spark_password") \
    .load()

# Analyze
df.describe().show()
df.filter(df.price > 100).count()

# Visualize
df_pd = df.toPandas()
plt.hist(df_pd['price'], bins=30)
plt.show()
```

### Workflow 2: ETL Pipeline
Create a Python script in `src/my_etl.py`:
```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, upper, to_date

spark = SparkSession.builder.appName("ETL").master("local[*]").getOrCreate()

# Extract
raw_df = spark.read.csv("/workspace/data/input.csv", header=True)

# Transform
clean_df = raw_df \
    .withColumn("name", upper(col("name"))) \
    .withColumn("created_at", to_date(col("created_at")))

# Load to PostgreSQL
clean_df.write.format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/spark_db") \
    .option("dbtable", "processed_data") \
    .option("user", "spark_user") \
    .option("password", "spark_password") \
    .mode("overwrite") \
    .save()

print("✅ ETL complete!")
```

Run it:
```bash
docker-compose exec pyspark python /workspace/code/my_etl.py
```

### Workflow 3: SQL Development
Use **code-server** (http://localhost:8443):
1. Open SQLTools from the sidebar
2. Add a new connection:
   - Driver: PostgreSQL
   - Host: postgres (or localhost)
   - Port: 5432
   - User: spark_user
   - Password: spark_password
   - Database: spark_db
3. Write and execute SQL queries directly

## 🛠️ Management Commands

### View Logs
```bash
docker-compose logs -f pyspark     # Follow PySpark app logs
docker-compose logs postgres        # PostgreSQL logs
```

### Shell Access
```bash
docker-compose exec pyspark bash    # Interactive shell in container
```

### Run a Specific Script
```bash
docker-compose exec pyspark python /workspace/code/pyspark_postgres_example.py
```

### Stop Services (Keep Data)
```bash
docker-compose stop
```

### Full Cleanup (Remove Containers & Volumes)
```bash
docker-compose down -v              # ⚠️ Deletes all data
```

### Rebuild After Code Changes
```bash
docker-compose build --no-cache
docker-compose up -d
```

## 📦 Pre-Installed Python Packages

| Package | Version | Purpose |
|---------|---------|---------|
| pyspark | 3.5.1 | Distributed data processing |
| pandas | Latest | Data manipulation |
| numpy | Latest | Numerical computing |
| jupyter | Latest | Notebooks |
| jupyterlab | Latest | Advanced notebook UI |
| sqlalchemy | Latest | ORM + database toolkit |
| psycopg2-binary | Latest | PostgreSQL adapter |
| pymysql | Latest | MySQL adapter |
| matplotlib | Latest | (via dependencies) Plotting |

## 🔐 Security Notes

### For Development (Current Setup)
- ✅ Pre-set credentials are fine for local development
- ✅ No authentication on Jupyter Lab (local use only)
- ✅ Ports exposed to localhost only (by default)

### For Production
- ⚠️ Use strong, unique passwords
- ⚠️ Store credentials in environment variables or secrets management (Docker Secrets, Vault, etc.)
- ⚠️ Disable Jupyter token-less access
- ⚠️ Enable SSL/TLS for code-server and Jupyter Lab
- ⚠️ Use firewall rules to restrict port access
- ⚠️ Run containers with minimal privileges

Example for production secrets in docker-compose.yml:
```yaml
environment:
  DB_PASSWORD: ${POSTGRES_PASSWORD}  # Load from .env file
  PASSWORD: ${VS_CODE_PASSWORD}
```

Create `.env` (do NOT commit):
```
POSTGRES_PASSWORD=your-secure-password-here
VS_CODE_PASSWORD=your-secure-vs-code-password
```

## 🐛 Troubleshooting

### Containers Won't Start
```bash
docker-compose logs pyspark        # Check error messages
docker-compose build --no-cache    # Rebuild from scratch
```

### Jupyter Lab Not Accessible
```bash
docker-compose ps                  # Verify pyspark_app is running
netstat -tlnp | grep 8889          # Check if port 8889 is listening
```

### PostgreSQL Connection Fails
```bash
# Verify PostgreSQL is healthy:
docker-compose ps postgres

# Test connection from container:
docker-compose exec pyspark psql -h postgres -U spark_user -d spark_db
```

### Out of Memory
Edit `docker-compose.yml` and increase Spark memory:
```yaml
environment:
  SPARK_DRIVER_MEMORY: "4g"
  SPARK_EXECUTOR_MEMORY: "4g"
```

## 📚 Sample Data

### Employees Table
| id | name | department | salary | hire_date |
|----|------|-----------|--------|-----------|
| 1 | John Doe | Sales | 75000 | 2022-01-15 |
| 2 | Jane Smith | Engineering | 95000 | 2021-06-20 |
| ... | ... | ... | ... | ... |

### Sales Table
| id | employee_id | product_name | quantity | price | sale_date |
|----|-------------|--------------|----------|-------|-----------|
| 1 | 1 | Laptop | 2 | 1200 | 2025-01-10 |
| 2 | 1 | Mouse | 5 | 25 | 2025-01-12 |
| ... | ... | ... | ... | ... | ... |

Query these directly in Jupyter Lab or via pgAdmin.

## 🚀 Advanced Usage

### Adding New Python Packages
1. Edit `Dockerfile` and add to pip install
2. Rebuild: `docker-compose build --no-cache`

### Mounting Local Data
```bash
# Add to docker-compose.yml pyspark volumes:
volumes:
  - ./my_data:/workspace/external_data

# Access in Jupyter:
df = spark.read.csv("/workspace/external_data/file.csv", header=True)
```

### Using MySQL Instead of PostgreSQL
```python
df = spark.read.format("jdbc") \
    .option("url", "jdbc:mysql://mysql:3306/spark_db") \
    .option("dbtable", "employees") \
    .option("user", "spark_user") \
    .option("password", "spark_password") \
    .option("driver", "com.mysql.cj.jdbc.Driver") \
    .config("spark.jars.packages", "mysql:mysql-connector-java:8.0.33") \
    .load()
```

### Exporting Results
```python
# To CSV in persistent storage
df.write.csv("/workspace/data/output.csv", header=True)

# To Parquet (recommended for big data)
df.write.parquet("/workspace/data/output.parquet")

# Back to PostgreSQL
df.write.format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/spark_db") \
    .option("dbtable", "results") \
    .option("user", "spark_user") \
    .option("password", "spark_password") \
    .mode("overwrite") \
    .save()
```

## 📖 Documentation

- **Docker Setup**: See `docs/README_DOCKER.md` for detailed Docker instructions
- **PySpark Examples**: Check `src/pyspark_postgres_example.py` and `src/pyspark_mysql_example.py`
- **Official Resources**:
  - [PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
  - [Jupyter Lab Docs](https://jupyterlab.readthedocs.io/)
  - [PostgreSQL JDBC](https://jdbc.postgresql.org/)

## 🤝 Contributing

To extend this environment:

1. **Add new services** to `docker-compose.yml` (Redis, Kafka, etc.)
2. **Update Dockerfile** with additional packages
3. **Add example scripts** to `src/`
4. **Document changes** in `docs/`

## 📄 License

MIT License — Feel free to use, modify, and distribute.

## 🎓 Learning Resources

This setup is ideal for learning:
- **PySpark** — Distributed computing fundamentals
- **SQL** — Database queries and transactions
- **ETL Pipelines** — Extract, Transform, Load workflows
- **Jupyter Notebooks** — Data storytelling and reproducible research
- **Docker** — Containerization and DevOps practices

Start with `src/pyspark_postgres_example.py` to understand the basics, then modify it for your own datasets!

---

**Last Updated**: November 13, 2025  
**Environment**: Docker, PySpark 3.5.1, Python 3.9, PostgreSQL 15, Jupyter Lab, code-server
