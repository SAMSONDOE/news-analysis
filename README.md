# AWS News Sentiment Analysis Pipeline

## Overview

This project is an end-to-end cloud-based data engineering pipeline that automatically fetches news articles, performs sentiment analysis, stores raw and processed data, and visualizes insights through an interactive dashboard.

The pipeline uses AWS serverless and containerized services to automate data ingestion, processing, storage, and visualization.

---

## Architecture Diagram

![AWS News Sentiment Pipeline Architecture](images/architecture.png)
---

## Architecture

```text
NewsAPI
   ↓
AWS Lambda
   ↓
TextBlob Sentiment Analysis
   ↓
Amazon S3 (Raw JSON Storage)
   ↓
Amazon RDS PostgreSQL
   ↓
Streamlit Dashboard
   ↓
Docker
   ↓
Amazon ECR
   ↓
Amazon ECS Fargate
```

---

## Technologies Used

### Programming & Libraries

* Python
* Pandas
* TextBlob
* Requests
* Psycopg2
* Streamlit

### AWS Services

* AWS Lambda
* Amazon S3
* Amazon RDS PostgreSQL
* Amazon EventBridge Scheduler
* Amazon ECR
* Amazon ECS Fargate
* Amazon CloudWatch

### DevOps & Deployment

* Docker
* Git
* GitHub

---

## Features

* Automated news ingestion from NewsAPI
* Scheduled execution using EventBridge Scheduler
* Serverless processing using AWS Lambda
* Sentiment analysis using TextBlob
* Raw data storage in Amazon S3
* Processed data storage in PostgreSQL
* Interactive Streamlit dashboard
* Dockerized deployment
* ECS Fargate hosting
* Real-time dashboard auto-refresh
* Positive, Negative, and Neutral sentiment tracking

---

## Project Workflow

### 1. News Collection

AWS Lambda fetches the latest news articles from NewsAPI.

### 2. Sentiment Analysis

TextBlob analyzes article content and generates sentiment scores.

### 3. Raw Data Storage

Original JSON responses are stored in Amazon S3 for archival purposes.

### 4. Processed Data Storage

Processed news articles and sentiment scores are stored in Amazon RDS PostgreSQL.

### 5. Automated Scheduling

Amazon EventBridge Scheduler automatically triggers the Lambda function at fixed intervals.

### 6. Visualization

Streamlit reads data from PostgreSQL and displays real-time sentiment insights.

### 7. Containerized Deployment

The Streamlit dashboard is packaged with Docker, stored in Amazon ECR, and deployed using Amazon ECS Fargate.

---

## Project Structure

```text
news_pipeline/

├── config/

├── dashboard/
│   └── app.py

├── src/
│   ├── ingestion.py
│   ├── sentiment.py
│   ├── db.py
│   └── scheduler.py

├── docker/
│   ├── Dockerfile
│   ├── Dockerfile.lambda
│   └── .dockerignore

├── lambda_function.py

├── main.py

├── requirements.txt

├── requirements_lambda.txt

└── README.md
```

---

## Dashboard Features

* Total News Count
* Positive News Count
* Negative News Count
* Neutral News Count
* Sentiment Distribution Visualization
* News Sentiment Table
* Real-Time Auto Refresh
* Trend Monitoring

---

## AWS Services Used

### AWS Lambda

Executes the news ingestion and sentiment analysis workflow without managing servers.

### Amazon EventBridge Scheduler

Automatically triggers the Lambda function on a fixed schedule.

### Amazon S3

Stores raw JSON responses from NewsAPI.

### Amazon RDS PostgreSQL

Stores processed news articles and sentiment scores.

### Amazon ECR

Stores Docker container images used for deployment.

### Amazon ECS Fargate

Runs the Streamlit dashboard container without requiring server management.

### Amazon CloudWatch

Monitors Lambda executions, logs, and application metrics.

---

## Skills Demonstrated

* Data Engineering
* ETL Pipeline Development
* Cloud Computing (AWS)
* Serverless Architecture
* Event-Driven Processing
* PostgreSQL Database Integration
* Data Visualization
* Containerization with Docker
* Cloud Deployment
* Natural Language Processing (NLP)
* Git Version Control
* CI/CD Readiness

---

## Deployment Summary

### Data Pipeline

NewsAPI → Lambda → TextBlob → S3 → PostgreSQL

### Dashboard Deployment

Streamlit → Docker → Amazon ECR → Amazon ECS Fargate

---

## Future Improvements

* Implement CI/CD using GitHub Actions
* Add historical sentiment analytics
* Add category-based news filtering
* Add keyword search functionality
* Add user authentication and authorization
* Integrate advanced machine learning sentiment models
* Add dashboard alerting and reporting

---

## Author

**Samson Simon**

AWS News Sentiment Analysis Pipeline Project
