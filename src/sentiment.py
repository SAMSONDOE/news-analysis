from textblob import TextBlob

def analyze_sentiment(text):
    if not text:
        return 0
    return TextBlob(text).sentiment.polarity


if __name__ == "__main__":
    text = "This is a great product and I love it"
    score = analyze_sentiment(text)

    print("Input:", text)
    print("Sentiment score:", score)