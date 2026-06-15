# AWS News Sentiment Analysis Pipeline

## Overview

This project is an end-to-end data engineering pipeline that automatically fetches news articles, performs sentiment analysis, stores raw and processed data, and visualizes insights through an interactive dashboard.

The pipeline runs automatically using AWS EventBridge and AWS Lambda.

## Architecture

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

## Technologies Used

* Python
* AWS Lambda
* Amazon RDS (PostgreSQL)
* Amazon S3
* Amazon EventBridge Scheduler
* Docker
* TextBlob
* Streamlit
* Pandas
* Psycopg2

## Features

* Automated news ingestion from NewsAPI
* Scheduled execution using EventBridge
* Sentiment analysis using TextBlob
* Raw data storage in Amazon S3
* Processed data storage in PostgreSQL
* Interactive Streamlit dashboard
* Auto-refreshing visualizations
* Positive, Negative, and Neutral sentiment tracking

## Project Structure

news_pipeline/

├── dashboard/
│   └── app.py

├── src/
│   ├── ingestion.py
│   ├── sentiment.py
│   ├── db.py
│   └── scheduler.py

├── lambda_function.py

├── requirements.txt

├── requirements_lambda.txt

├── Dockerfile

├── Dockerfile.lambda

└── README.md

## Dashboard Features

* Total News Count
* Positive News Count
* Negative News Count
* Neutral News Count
* Sentiment Distribution Chart
* Sentiment Trend Visualization
* Real-Time Auto Refresh

## AWS Services Used

### AWS Lambda

Runs the news ingestion and sentiment analysis workflow.

### Amazon S3

Stores raw JSON responses from NewsAPI.

### Amazon RDS PostgreSQL

Stores processed news articles and sentiment scores.

### Amazon EventBridge Scheduler

Triggers Lambda automatically at fixed intervals.

## Future Improvements

* Deploy Streamlit Dashboard to EC2
* Add news category filtering
* Add keyword search
* Add historical trend analytics
* Add user authentication

## Author

Samson Simon
