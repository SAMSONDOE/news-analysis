from src.ingestion import fetch_news
from src.sentiment import analyze_sentiment
from src.db import insert_news, create_table
from datetime import datetime

def run_pipeline():
    articles = fetch_news()

    for article in articles:
        title = article.get('title') or ""
        desc = article.get('description') or ""
        published_at = article.get('publishedAt')

        sentiment = analyze_sentiment(desc)

        insert_news(title, desc, sentiment, published_at)

    print(f"Inserted {len(articles)} articles into DB")


if __name__ == "__main__":
    create_table()
    run_pipeline()