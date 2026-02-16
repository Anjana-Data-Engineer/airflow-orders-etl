\# 🚀 Automated Sales ETL: Airflow \& Docker Pipeline



An end-to-end data pipeline that automates the extraction, cleaning, and loading of sales data from Excel into a PostgreSQL data warehouse.



\## 🏗️ Architecture

This project is fully containerized using \*\*Docker Compose\*\*. It orchestrates three primary tasks:

1\. \*\*Extract\*\*: Reads raw sales data from an Excel source.

2\. \*\*Transform\*\*: Uses Pandas to clean headers and remove non-essential columns.

3\. \*\*Load\*\*: Syncs the cleaned data into a PostgreSQL table.



\## 🛠️ Tech Stack

\* \*\*Orchestration:\*\* Apache Airflow

\* \*\*Infrastructure:\*\* Docker \& Docker Compose

\* \*\*Data Processing:\*\* Python (Pandas, SQLAlchemy)

\* \*\*Database:\*\* PostgreSQL


\## 🔧 Troubleshooting \& Challenges

Building this pipeline in a containerised environment presented several real-world challenges. Here is how I resolved them:



\### 1. Port Conflict (8080 vs 8082)

\* \*\*The Problem:\*\* Upon launching, the Airflow Webserver failed to connect because Port 8080 was already occupied by a local instance of PostgreSQL (EDB).

\* \*\*The Fix:\*\* Updated the `docker-compose.yml` port mapping to `- "8082:8080"`, allowing the Airflow UI to run safely on port 8082.



\### 2. File Path \& Volume Mapping

\* \*\*The Problem:\*\* Airflow tasks failed with `FileNotFoundError` when trying to access the Windows "C:\\" drive directly.

\* \*\*The Fix:\*\* Configured Docker Volumes to map the local `dags/` folder to `/opt/airflow/dags/` inside the container and updated the Python code to use the Linux-based container path.



\### 3. Log Viewing (403 Forbidden Error)

\* \*\*The Problem:\*\* The Webserver couldn't read logs from the Scheduler, making it hard to debug task status.

\* \*\*The Fix:\*\* Synchronized the `AIRFLOW\_\_WEBSERVER\_\_SECRET\_KEY` environment variable across all service containers to ensure secure communication between components.


\## 🚀 Quick Start

1\. Ensure Docker Desktop is running.

2\. Run `docker-compose up -d`.

3\. Access Airflow at `http://localhost:8082`.

