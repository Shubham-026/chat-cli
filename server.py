import json
from http.server import BaseHTTPRequestHandler, HTTPServer

msg = []


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/messages":
            self.send_json(200, msg)
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/send":
            l = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(l) or b"{}")
            msg.append(data)
            self.send_json(200, {"ok": True})
        else:
            self.send_response(404)
            self.end_headers()

    def send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # keep terminal quiet


HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()