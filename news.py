import requests

API_KEY = "YOUR_API_KEY"

def get_news():

    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"

    response = requests.get(url)
    news = response.json()

    headlines = []

    for article in news["articles"][:5]:
        headlines.append(article["title"])

    return headlines