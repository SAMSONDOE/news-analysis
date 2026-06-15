import streamlit as st
from streamlit_autorefresh import st_autorefresh
import pandas as pd
import psycopg2
import plotly.express as px

# --------------------------------------------------

# PAGE CONFIG

# --------------------------------------------------

st.set_page_config(
page_title="News Sentiment Dashboard",
page_icon="📰",
layout="wide"
)

# --------------------------------------------------

# AUTO REFRESH EVERY 10 SECONDS

# --------------------------------------------------

st_autorefresh(interval=10000, key="refresh")

# --------------------------------------------------

# DATABASE CONNECTION

# --------------------------------------------------

conn = psycopg2.connect(
dbname="news_db",
user="postgres",
password="newsdb54321",
host="news-db.cdaq2meuckkq.ap-south-1.rds.amazonaws.com",
port="5432",
sslmode="require"
)

query = """
SELECT *
FROM news
ORDER BY published_at DESC
"""

df = pd.read_sql(query, conn)
conn.close()

# --------------------------------------------------

# SIGNAL COLUMN

# --------------------------------------------------

def get_signal(score):
    if score > 0:
        return "🟢 Positive"
    elif score < 0:
        return "🔴 Negative"
    else:
        return "⚪ Neutral"

df["Signal"] = df["sentiment"].apply(get_signal)

# --------------------------------------------------

# COUNTS

# --------------------------------------------------

positive_count = len(df[df["sentiment"] > 0])
negative_count = len(df[df["sentiment"] < 0])
neutral_count = len(df[df["sentiment"] == 0])

# --------------------------------------------------

# TITLE

# --------------------------------------------------

st.title("📰 News Sentiment Dashboard")

# --------------------------------------------------

# METRICS

# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric("📰 Total News", len(df))
col2.metric("🟢 Positive", positive_count)
col3.metric("🔴 Negative", negative_count)
col4.metric("⚪ Neutral", neutral_count)

# --------------------------------------------------

# DONUT CHART

# --------------------------------------------------

st.subheader("📊 News Sentiment Distribution")

pie_data = pd.DataFrame({
"Category": ["Positive", "Negative", "Neutral"],
"Count": [positive_count, negative_count, neutral_count]
})

fig = px.pie(
pie_data,
names="Category",
values="Count",
hole=0.55,
color="Category",
color_discrete_map={
"Positive": "#22c55e",
"Negative": "#ef4444",
"Neutral": "#9ca3af"
}
)

fig.update_traces(
textposition="inside",
textinfo="percent+label"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------

# SENTIMENT TREND

# --------------------------------------------------

st.subheader("📈 Sentiment Trend")

trend_df = df.sort_values("published_at")

st.line_chart(
trend_df.set_index("published_at")["sentiment"]
)

# --------------------------------------------------

# NEWS TABLE

# --------------------------------------------------

st.subheader("📰 Latest News")

display_df = df[
[
"title",
"sentiment",
"Signal",
"published_at"
]
]

st.dataframe(
display_df,
use_container_width=True,
height=600
)
