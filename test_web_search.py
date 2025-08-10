# test_web_search.py

from data.web_search import search_legal_web

topic = "arbitration clause in contract"
results = search_legal_web(topic, max_results=5)

print(f"\n🔎 Top 5 Web Results for: {topic.upper()}\n")
for res in results:
    print(f"📌 {res['title']}\n🔗 {res['href']}\n📝 {res['body']}\n---")
