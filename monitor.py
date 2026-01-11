import requests
import time
from datetime import datetime, timezone
from elasticsearch import Elasticsearch

es = Elasticsearch(["http://localhost:9200"])

def check_website(url):
    try:
        if not es.ping():
            print("Eroare: Nu ma pot conecta la Elasticsearch. Verifica daca ruleaza!")
            return

        start_time = time.time()
        response = requests.get(url, timeout=10)
        response_time = (time.time() - start_time) * 1000 
        
        data = {
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": round(response_time, 2),
            "is_up": response.status_code == 200,
            "@timestamp": datetime.now(timezone.utc).isoformat()
        }
        
        es.index(index="website-monitoring", document=data)
        print(f"Succes: {url} este UP ({data['response_time_ms']}ms)")
        
    except Exception as e:
        print(f"Eroare la verificarea {url}: {e}")

if __name__ == "__main__":
    url_to_monitor = "https://www.google.com"
    print("Pornire monitorizare... Apasa Ctrl+C pentru oprire.")
    while True:
        check_website(url_to_monitor)
        time.sleep(10)