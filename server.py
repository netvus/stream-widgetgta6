import http.server
import socketserver
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 8766
state = {
    "game": "gta6",
    "title": "СЮЖЕТ",
    "percent": 53,
    "visible": True,
    "accent": "auto"
}

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_GET(self):
        if self.path.startswith('/state'):
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(state).encode('utf-8'))
        else:
            super().do_GET()

    def do_POST(self):
        global state
        if self.path.startswith('/state'):
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode('utf-8')
            state.update(json.loads(body))
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(state).encode('utf-8'))

    def log_message(self, format, *args):
        pass

print(f"Сервер запущен на порту {PORT}!")
print(f"Оверлей для OBS: http://localhost:{PORT}/overlay.html")
print(f"Пульт управления: http://localhost:{PORT}/control.html")

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    httpd.serve_forever()