FROM apache/airflow:2.7.1-python3.8

# Set working directory
WORKDIR /opt/airflow

# Copy requirements
COPY requirements.txt /tmp/requirements.txt

# Install Python packages as airflow user
USER airflow
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Copy DAGs and scripts
COPY dags/ /opt/airflow/dags/
COPY scripts/ /opt/airflow/scripts/
