"""Local-only HTTP server. No pip dependencies."""
import getpass
import json
import os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import urllib.error
import webbrowser
from agent import run_agent

ROOT = Path(__file__).parent
class Handler(BaseHTTPRequestHandler):
    def send_data(self, status, data, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def reply(self, status, obj):
        self.send_data(status, json.dumps(obj, ensure_ascii=False).encode(), "application/json; charset=utf-8")
    def do_GET(self):
        if self.path == "/":
            self.send_data(200, (ROOT / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/status":
            self.reply(200, {"available": bool(os.getenv("OPENAI_API_KEY"))})
        else:
            self.reply(404, {"error": "Not found"})
    def do_POST(self):
        if self.path != "/api/analyze":
            return self.reply(404, {"error": "Not found"})
        if self.headers.get("Origin") != "http://127.0.0.1:8765":
            return self.reply(403, {"error": "Open the local app at http://127.0.0.1:8765"})
        try:
            if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
                return self.reply(415, {"error": "Expected JSON"})
            n = int(self.headers.get("Content-Length", "0"))
            if not 0 < n <= 20000:
                return self.reply(400, {"error": "Invalid request size"})
            body = json.loads(self.rfile.read(n))
            req = body.get("requirement")
            if not isinstance(req, str) or not 0 < len(req.strip()) <= 4000:
                return self.reply(400, {"error": "Enter a requirement (1–4000 characters)"})
            self.reply(200, run_agent(req))
        except urllib.error.HTTPError as e:
            self.reply(502, {"error": f"OpenAI API: HTTP {e.code}. Check your key, model access and credits."})
        except Exception:
            self.reply(502, {"error": "Agent failed. Check your connection, API configuration and try again."})

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        key = getpass.getpass("OpenAI API key (Enter for offline demo): ").strip()
        if key:
            os.environ["OPENAI_API_KEY"] = key
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("Open http://127.0.0.1:8765 — Ctrl+C to stop.")
    webbrowser.open("http://127.0.0.1:8765")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
