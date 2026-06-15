import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="news_db",
        user="postgres",
        password="newsdb54321",
        host="news-db.cdaq2meuckkq.ap-south-1.rds.amazonaws.com",
        port="5432",
        sslmode="require"
    )

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id SERIAL PRIMARY KEY,
            title TEXT,
            description TEXT,
            sentiment FLOAT,
            published_at TIMESTAMP
        )
    """)

    conn.commit()
    cur.close()
    conn.close()

def insert_news(title, desc, sentiment, published_at):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO news (
            title,
            description,
            sentiment,
            published_at
        )
        VALUES (%s, %s, %s, %s)
    """, (title, desc, sentiment, published_at))

    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    create_table()
    print("Table created successfully")
