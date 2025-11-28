from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Server OK")

server = HTTPServer(("localhost", 8000), SimpleHandler)
print("Server started on http://localhost:8000")
server.serve_forever()
