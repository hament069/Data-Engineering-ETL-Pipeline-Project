# Data Engineering ETL Pipeline Project

## Project Overview

This is my first Data Engineering ETL Pipeline project built using Python.

In this project, I created a simple pipeline that:
- Extracts data from an API
- Converts JSON data into a pandas DataFrame
- Cleans and processes the data
- Stores the processed data into an SQL database
- Uses logging to track pipeline execution
- Organizes the project using a proper folder structure

This project helped me understand how real-world data moves from APIs to databases and how data engineers build automated pipelines.

---

## Technologies Used

- Python
- Pandas
- Requests
- SQL
- Logging
- Automation Scripts

---

## Project Structure

```text
project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── pipeline.log
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── config.py
├── logger.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ETL Pipeline Flow

### 1. Extract
- Fetch data from an API
- Save raw data

### 2. Transform
- Convert JSON data into pandas DataFrame
- Clean and process data

### 3. Load
- Store processed data into SQL database

---

## Features

- API Data Extraction
- Data Cleaning and Processing
- SQL Data Storage
- Logging System
- Modular Project Structure
- Automation Ready Pipeline

---

## How to Run the Project

### Clone Repository

```bash
git clone <your-github-repo-link>
```

### Move to Project Folder

```bash
cd project-name
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run Pipeline

```bash
python main.py
```

---

## Example Workflow

```text
API → JSON → Pandas DataFrame → Cleaning → SQL Database
```

---

## Learning Outcomes

Through this project, I learned:
- How ETL pipelines work
- How APIs provide data
- Data transformation using pandas
- Logging in Python
- SQL data storage
- Project organization for data engineering

---

## Future Improvements

- Add AWS Cloud Storage
- Add Apache Airflow Scheduling
- Add Kafka Streaming
- Add Docker Support
- Add Spark Processing
- Create Dashboard Visualization

---

## Author

Shivam Chaudhary

Aspiring Data Engineer and Data Science Student
