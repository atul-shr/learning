# VS Code + PySpark + Database Development Setup

This guide shows how to access VS Code Server and database management tools from your browser.

## 🌐 Access Points

### 1. **VS Code Server (Web IDE)**
- **URL:** http://localhost:8443
- **Password:** `spark123`
- **Features:**
  - Full VS Code editor in browser
  - Edit PySpark scripts in `/workspace/code`
  - Terminal access
  - Python debugging
  - Integrated file explorer

### 2. **pgAdmin (PostgreSQL GUI)**
- **URL:** http://localhost:5050
- **Email:** admin@example.com
- **Password:** admin
- **Features:**
  - Visual database browser
  - SQL query editor
  - Database statistics
  - User management
  - Backup/restore tools

### 3. **Spark UI**
- **URL:** http://localhost:4040
- **Features:**
  - Jobs monitoring
  - Stages visualization
  - Task details
  - Storage information
  - Environment settings

### 4. **Jupyter Notebook**
- **URL:** http://localhost:8888
- **Features:**
  - Interactive notebooks
  - PySpark integration
  - Data visualization

---

## 🚀 Getting Started

### Start the Stack
```bash
cd /Users/atulsharma/PycharmProjects/learning
docker-compose up -d
```

### Access VS Code in Browser
1. Open http://localhost:8443
2. Enter password: `spark123`
3. You'll see your `/workspace` directory with:
   - `code/` - Your PySpark scripts
   - `data/` - Your data files
   - `init-db.sql` - Database schema

---

## 💻 VS Code Development Workflow

### Create a New PySpark Script
1. In VS Code, right-click on `code/` folder
2. Select "New File"
3. Name it `my_analysis.py`
4. Paste the template below

### Template: PySpark + PostgreSQL
```python
from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("MyAnalysis") \
    .master("local[*]") \
    .config("spark.jars.packages", "org.postgresql:postgresql:42.7.2") \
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
print("Employees from PostgreSQL:")
df.show()

# SQL Analysis
df.createOrReplaceTempView("employees")
result = spark.sql("SELECT department, COUNT(*) as count FROM employees GROUP BY department")
print("Employees by Department:")
result.show()

spark.stop()
```

### Run Your Script in VS Code Terminal
1. Open the integrated terminal (Ctrl + `)
2. Run: `python /workspace/code/my_analysis.py`

---

## 🐘 PostgreSQL Management with pgAdmin

### Connect to PostgreSQL
1. Open http://localhost:5050
2. In pgAdmin, click "Servers" → "Register" → "Server"
3. Fill in:
   - **Name:** spark_db
   - **Host:** postgres
   - **Port:** 5432
   - **Username:** spark_user
   - **Password:** spark_password

4. Click "Save"

### Query Database
1. Click on your server
2. Right-click on `spark_db` database
3. Select "Query Tool"
4. Write SQL:
```sql
SELECT * FROM employees;
SELECT department, COUNT(*) FROM employees GROUP BY department;
SELECT * FROM sales WHERE quantity > 1;
```

---

## 🔧 Advanced: VS Code Extensions for SQL

### Installed Extensions
You can add these extensions for better SQL development:

1. **SQLTools** - SQL IDE extension
2. **MySQL Client** - MySQL management
3. **PostgreSQL Client** - PostgreSQL management
4. **Thunder Client** - REST API testing

### Install in VS Code Server
1. Click Extensions icon (left sidebar)
2. Search for extension name
3. Click Install

### Database Connection Strings

**PostgreSQL:**
```
postgres://spark_user:spark_password@postgres:5432/spark_db
```

**MySQL:**
```
mysql://spark_user:spark_password@mysql:3306/spark_db
```

---

## 📊 Sample Workflow

### Step 1: Explore Data in pgAdmin
```sql
-- Check employees
SELECT * FROM employees WHERE salary > 70000;

-- Check sales
SELECT e.name, COUNT(s.id) as sales_count
FROM employees e
LEFT JOIN sales s ON e.id = s.employee_id
GROUP BY e.id, e.name;
```

### Step 2: Create PySpark Analysis
Create `code/sales_analysis.py`:
```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SalesAnalysis") \
    .master("local[*]") \
    .config("spark.jars.packages", "org.postgresql:postgresql:42.7.2") \
    .getOrCreate()

# Read data
employees = spark.read.jdbc(
    "jdbc:postgresql://postgres:5432/spark_db",
    "employees",
    {"user": "spark_user", "password": "spark_password", "driver": "org.postgresql.Driver"}
)

sales = spark.read.jdbc(
    "jdbc:postgresql://postgres:5432/spark_db",
    "sales",
    {"user": "spark_user", "password": "spark_password", "driver": "org.postgresql.Driver"}
)

# Join and analyze
employees.createOrReplaceTempView("employees")
sales.createOrReplaceTempView("sales")

analysis = spark.sql("""
    SELECT 
        e.name,
        e.department,
        SUM(s.quantity * s.price) as revenue,
        COUNT(s.id) as transactions,
        AVG(s.quantity * s.price) as avg_transaction
    FROM employees e
    LEFT JOIN sales s ON e.id = s.employee_id
    GROUP BY e.id, e.name, e.department
    ORDER BY revenue DESC
""")

print("Sales Analysis by Employee:")
analysis.show(truncate=False)

spark.stop()
```

### Step 3: Run in VS Code Terminal
```bash
python /workspace/code/sales_analysis.py
```

---

## 🔐 Environment Variables

### Access in VS Code Terminal
```bash
# Check environment
echo $SPARK_HOME
echo $JAVA_HOME
echo $PATH

# PySpark is available
python -c "import pyspark; print(pyspark.__version__)"

# Database connectivity
psql -h postgres -U spark_user -d spark_db -c "SELECT COUNT(*) FROM employees;"
```

---

## 🛠️ Useful Commands in VS Code Terminal

```bash
# List containers
docker-compose ps

# View logs
docker-compose logs pyspark
docker-compose logs postgres

# Stop all services
docker-compose stop

# Restart services
docker-compose restart

# Access PostgreSQL CLI directly
psql -h postgres -U spark_user -d spark_db

# Access MySQL CLI
mysql -h mysql -u spark_user -p spark_db

# Run PySpark shell
pyspark

# Run Spark job
spark-submit /workspace/code/my_script.py
```

---

## 📝 Tips & Tricks

### Tip 1: Save Database Credentials
Create `~/.pgpassfile`:
```
postgres:5432:spark_db:spark_user:spark_password
```

### Tip 2: Create SQL Snippets in VS Code
1. File → Preferences → User Snippets → sql
2. Add custom SQL templates

### Tip 3: Version Control Your Scripts
```bash
# Inside the container
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
cd /workspace
git init
git add code/
git commit -m "Initial PySpark scripts"
```

### Tip 4: Monitor Jobs in Spark UI
- Open http://localhost:4040 while running jobs
- Watch real-time progress
- See failed tasks and debug info

### Tip 5: Use Jupyter for Exploration
```bash
# Start Jupyter
jupyter notebook --ip=0.0.0.0 --no-browser
# Access at http://localhost:8888
```

---

## 🔗 Port Reference

| Service | Port | URL | Purpose |
|---------|------|-----|---------|
| VS Code | 8443 | http://localhost:8443 | Code Editor |
| Spark UI | 4040 | http://localhost:4040 | Job Monitoring |
| Jupyter | 8888 | http://localhost:8888 | Notebooks |
| pgAdmin | 5050 | http://localhost:5050 | PostgreSQL GUI |
| PostgreSQL | 5432 | localhost:5432 | Database |
| MySQL | 3306 | localhost:3306 | Database |

---

## 🐛 Troubleshooting

### Issue: Can't connect to VS Code
**Solution:**
```bash
# Check if container is running
docker-compose ps

# View logs
docker-compose logs pyspark

# Restart
docker-compose restart pyspark
```

### Issue: pgAdmin not loading
**Solution:**
```bash
# Restart pgAdmin
docker-compose restart pgadmin

# Wait a few seconds and try again
sleep 5
# Open http://localhost:5050
```

### Issue: Database connection fails
**Solution:**
```bash
# Check database is running
docker-compose ps postgres

# Test connection from container
docker-compose exec pyspark psql -h postgres -U spark_user -d spark_db -c "SELECT 1"
```

---

## 📚 Learning Resources

- **PySpark:** https://spark.apache.org/docs/latest/api/python/
- **PostgreSQL:** https://www.postgresql.org/docs/
- **pgAdmin:** https://www.pgadmin.org/docs/
- **VS Code:** https://code.visualstudio.com/docs
- **Docker:** https://docs.docker.com/

---

**Happy Coding! 🚀**

Your complete web-based development environment is ready to use!
Access VS Code at http://localhost:8443 and start building PySpark pipelines.
