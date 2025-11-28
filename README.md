# 🔐 DDoS Explained + Safe Load Test Example

A beginner‑friendly explanation of DDoS attacks with a legal and safe
localhost load‑test demo in Python.

------------------------------------------------------------------------

## ⚠️ What is a DDoS Attack?

**DDoS (Distributed Denial of Service)** is when a huge number of
devices send a massive amount of requests to a server at the same time
to overload it, making a website or service unavailable to real users.

-   Many devices → many requests → sent simultaneously\
-   Server runs out of resources → slows or crashes → service becomes
    unreachable\
-   **Real DDoS attacks are illegal and harmful**

This repository contains a **non‑malicious overload simulation**,
running only on a **server you host locally (`localhost`)**, to safely
demonstrate the principle for learning.

------------------------------------------------------------------------

## ✅ Why This Example Is Safe and Legal

✔ All traffic is sent to `localhost` (your machine only)\
✔ No real sites or public servers are targeted\
✔ Helps understand server load behavior\
✔ Can be used to test your own applications responsibly

------------------------------------------------------------------------

## 🚀 How to Run the Demo

### 1. Start the Local Test Server

``` py
from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Server OK")

server = HTTPServer(("localhost", 8000), SimpleHandler)
print("Server started on http://localhost:8000")
server.serve_forever()
```

### 2. Run the Load Generator (DDoS Principle Simulation)

``` py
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
for i in range(50):  # 50 virtual clients
    t = threading.Thread(target=send_requests)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Load test completed")
```

------------------------------------------------------------------------

## 🛡 How Real Services Mitigate DDoS

In production, teams use:

-   **Rate limiting**
-   **CDN** providers (Cloudflare, AWS, Fastly, etc.)
-   **Bot filtering**
-   **Firewalls and traffic analysis**
-   **Auto‑scaling infrastructure**

------------------------------------------------------------------------

## 📌 Repository Purpose

-   Learn how **traffic floods** work\
-   Understand why **servers crash under overload**\
-   See a **responsible, educational load‑test demo**\
-   Build cybersecurity awareness and knowledge

------------------------------------------------------------------------

## 📄 License

Created for **educational use only**.\
Use knowledge responsibly 🧠💙
