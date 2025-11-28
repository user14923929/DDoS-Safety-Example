import requests
import threading

def send_requests():
    for i in range(100):
        try:
            r = requests.get("http://localhost:8000")
            print("Status:", r.status_code)
        except:
            print("Request failed")

threads = []
for i in range(50):  # 50 «devices» for example
    t = threading.Thread(target=send_requests)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Load test completed")
