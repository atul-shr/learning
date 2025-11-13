# Use official Python runtime as base image
FROM python:3.9-slim

# Set working directory
WORKDIR /workspace

# Install Java 17 (required for PySpark)
RUN apt-get update --fix-missing && \
    apt-get install -y --no-install-recommends \
    default-jdk \
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set JAVA_HOME - Create symlink for compatibility
RUN ln -s /usr/lib/jvm/java-21-openjdk-arm64 /usr/lib/jvm/java-17-openjdk-amd64 || true

ENV JAVA_HOME=/usr/lib/jvm/java-21-openjdk-arm64
ENV PATH=$PATH:$JAVA_HOME/bin

# Install Python packages
RUN pip install --no-cache-dir \
    pyspark==3.5.1 \
    pandas \
    numpy \
    psycopg2-binary \
    pymysql \
    sqlalchemy \
    jupyter \
    jupyterlab \
    notebook \
    pyspark-stubs

# Install code-server for web-based VS Code (official installer)
RUN curl -fsSL https://code-server.dev/install.sh | sh

# Install code-server system dependencies (dumb-init helps PID 1 signal handling)
RUN apt-get update && apt-get install -y --no-install-recommends \
    dumb-init \
    && rm -rf /var/lib/apt/lists/*

# Pre-install useful VS Code extensions (SQL + Python + SQLTools drivers)
# - ms-python.python : Python language support
# - mtxr.sqltools : SQLTools core
# - mtxr.sqltools-driver-pg : PostgreSQL driver for SQLTools
# - mtxr.sqltools-driver-mysql : MySQL driver for SQLTools
# - cweijan.vscode-database-client : Alternative DB client UI
RUN code-server --install-extension ms-python.python \
 && code-server --install-extension mtxr.sqltools \
 && code-server --install-extension mtxr.sqltools-driver-pg \
 && code-server --install-extension mtxr.sqltools-driver-mysql \
 && code-server --install-extension cweijan.vscode-database-client || true

# Set PySpark to use PysparK with JDBC support
ENV SPARK_SUBMIT_OPTS="-Dcom.sun.management.jmxremote -Dcom.sun.management.jmxremote.ssl=false -Dcom.sun.management.jmxremote.authenticate=false -Djava.rmi.server.hostname=127.0.0.1"

# Create directories for code and data
RUN mkdir -p /workspace/code /workspace/data

# Expose Jupyter port
EXPOSE 8888

# Expose Jupyter Lab port
EXPOSE 8889

# Expose Spark UI port
EXPOSE 4040

# Expose code-server port
EXPOSE 8443

# Expose alternative ports
EXPOSE 3000
EXPOSE 5050

# Copy startup script
COPY scripts/start.sh /usr/local/bin/start.sh
RUN chmod +x /usr/local/bin/start.sh

# Set VS Code Server password environment variable
ENV PASSWORD=spark123

# Set default command to bash
CMD ["/bin/bash"]
