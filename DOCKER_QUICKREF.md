# Docker PySpark Setup - Quick Reference

## 📦 Files Created

### Core Docker Files
- **`Dockerfile`** - PySpark image with Java 17, Python 3.9, and required packages
- **`docker-compose.yml`** - Services definition (PySpark, PostgreSQL, MySQL)
- **`init-db.sql`** - PostgreSQL database initialization with sample data
- **`init-db-mysql.sql`** - MySQL database initialization with sample data

### Python Scripts
- **`code/pyspark_postgres_example.py`** - Example script to connect to PostgreSQL
- **`code/pyspark_mysql_example.py`** - Example script to connect to MySQL

### Helper Scripts
- **`docker_setup.sh`** - Interactive menu-driven setup script
- **`run_pyspark.sh`** - Helper to run PySpark scripts

### Documentation
- **`README_DOCKER.md`** - Comprehensive guide with examples

---

## 🚀 Getting Started (3 Steps)

### Step 1: Build and Start
```bash
cd /Users/atulsharma/PycharmProjects/learning
./docker_setup.sh
# Select option 1
```

### Step 2: Run Examples
```bash
# Option A: Using setup script
./docker_setup.sh
# Select option 5 (PostgreSQL) or 6 (MySQL)

# Option B: Direct command
docker-compose exec pyspark python /workspace/code/pyspark_postgres_example.py
```

### Step 3: Write Your Code
Create new Python files in `code/` directory and run them:
```bash
./run_pyspark.sh your_script.py
```

---

## 🗂️ Directory Structure
```
learning/
├── Dockerfile                      # Docker image definition
├── docker-compose.yml              # Services configuration
├── init-db.sql                     # PostgreSQL setup
├── init-db-mysql.sql              # MySQL setup
├── docker_setup.sh                 # Interactive setup helper
├── run_pyspark.sh                  # Script runner helper
├── README_DOCKER.md                # Full documentation
├── code/                           # Your Python scripts
│   ├── pyspark_postgres_example.py
│   └── pyspark_mysql_example.py
└── data/                           # Data files directory
```

---

## 💻 Common Commands

### Start/Stop Services
```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose stop

# Remove all services (keeps data)
docker-compose down

# Remove everything including data
docker-compose down -v
```

### Run Python Scripts
```bash
# Using helper script
./run_pyspark.sh pyspark_postgres_example.py

# Direct command
docker-compose exec pyspark python /workspace/code/pyspark_postgres_example.py

# Interactive shell
docker-compose exec pyspark bash
```

### Database Access (from your machine)
```bash
# PostgreSQL
psql -h localhost -p 5432 -U spark_user -d spark_db

# MySQL
mysql -h localhost -p 3306 -u spark_user -p spark_db
```

### Check Status
```bash
# Container status
docker-compose ps

# Service logs
docker-compose logs -f pyspark

# Specific container logs
docker-compose logs postgres
docker-compose logs mysql
```

---

## 🔐 Database Credentials

| Service | Host | Port | User | Password | Database |
|---------|------|------|------|----------|----------|
| PostgreSQL | postgres (internal) / localhost (external) | 5432 | spark_user | spark_password | spark_db |
| MySQL | mysql (internal) / localhost (external) | 3306 | spark_user | spark_password | spark_db |

---

## 📊 Sample Tables

Both databases are pre-populated with:

### Employees Table
```
id    | name          | department   | salary    | hire_date
------+---------------+--------------+-----------+----------
1     | John Doe      | Sales        | 75000.00  | 2022-01-15
2     | Jane Smith    | Engineering  | 95000.00  | 2021-06-20
3     | Bob Johnson   | Sales        | 70000.00  | 2023-02-10
4     | Alice Brown   | Engineering  | 98000.00  | 2020-11-05
5     | Charlie Wilson| HR           | 65000.00  | 2023-05-12
```

### Sales Table
```
id | employee_id | product_name | quantity | price    | sale_date
---+-------------+--------------+----------+----------+----------
1  | 1           | Laptop       | 2        | 1200.00  | 2025-01-10
2  | 1           | Mouse        | 5        | 25.00    | 2025-01-12
3  | 2           | Keyboard     | 3        | 75.00    | 2025-01-15
4  | 3           | Monitor      | 1        | 350.00   | 2025-01-18
5  | 4           | Laptop       | 1        | 1200.00  | 2025-01-20
6  | 3           | USB Cable    | 10       | 5.00     | 2025-01-22
```

---

## 🎯 What's Included

✅ **PySpark 3.5.1** - Latest stable version
✅ **Java 17 LTS** - Compatible with PySpark and modern systems
✅ **Python 3.9** - Standard data science Python version
✅ **PostgreSQL 15** - Production-ready relational database
✅ **MySQL 8.0** - Alternative database option
✅ **Pandas, NumPy** - Data manipulation libraries
✅ **Jupyter & Notebook** - For interactive analysis
✅ **JDBC Drivers** - For database connectivity
✅ **SQLAlchemy** - ORM for database operations

---

## 📝 Creating Your First PySpark Script

Create `code/my_analysis.py`:
```python
from pyspark.sql import SparkSession

# Create session
spark = SparkSession.builder \
    .appName("MyAnalysis") \
    .master("local[*]") \
    .getOrCreate()

# Connect to PostgreSQL
df = spark.read \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/spark_db") \
    .option("dbtable", "employees") \
    .option("user", "spark_user") \
    .option("password", "spark_password") \
    .option("driver", "org.postgresql.Driver") \
    .load()

# Show data
df.show()

# Perform analysis
df.filter(df.department == "Engineering").show()

spark.stop()
```

Run it:
```bash
./run_pyspark.sh my_analysis.py
```

---

## 🔧 Troubleshooting

**Issue: Containers won't start**
- Check: `docker-compose logs` to see error messages
- Solution: `docker-compose build --no-cache` then `docker-compose up -d`

**Issue: Database connection fails**
- Check: Containers are running with `docker-compose ps`
- Wait: Databases take 10-15 seconds to initialize
- Solution: Run example again after waiting

**Issue: Out of memory**
- Solution: Increase memory in `docker-compose.yml` under pyspark service
- Edit: `spark.driver.memory` and `spark.executor.memory` values

**Issue: Can't connect from external tool**
- Check: Port mapping in `docker-compose.yml`
- PostgreSQL should be `localhost:5432`
- MySQL should be `localhost:3306`

---

## 📚 Next Steps

1. **Modify init-db.sql** - Add your own tables
2. **Create new scripts** - Add Python scripts in `code/` directory
3. **Experiment** - Use `docker_setup.sh` option 7 to open interactive shell
4. **Scale up** - Add more workers in `docker-compose.yml`
5. **Integrate** - Connect with your CI/CD pipeline

---

## 🆘 Need Help?

Useful resources:
- **PySpark Docs:** https://spark.apache.org/docs/latest/api/python/
- **Docker Docs:** https://docs.docker.com/
- **PostgreSQL:** https://www.postgresql.org/docs/
- **MySQL:** https://dev.mysql.com/doc/

---

## ⚡ Pro Tips

1. **Keep volumes persistent:** Use `docker-compose stop` instead of `down` when you want to keep data
2. **Multiple scripts:** Switch between different scripts without restarting containers
3. **Resource limits:** Adjust memory/CPU in `docker-compose.yml` for your hardware
4. **Add services:** Modify `docker-compose.yml` to add Redis, Kafka, etc.
5. **Networking:** Services can reach each other by hostname (e.g., `postgres:5432`)

---

Created with ❤️ for PySpark learners!
