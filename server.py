#!/usr/bin/env python3
"""
Tickr local server.

Serves index.html on http://localhost:8765 and relays a small, fixed set of
Yahoo Finance requests so the page can show live quotes without browser CORS
problems. It listens on 127.0.0.1 only (this computer), keeps no data and uses
no API key.

    python3 server.py            # then open http://localhost:8765
    PORT=9000 python3 server.py  # custom port

Yahoo's public endpoints are unofficial and may change, rate-limit or be
restricted by their terms. This is meant for personal use.
"""
import http.server
import os
import re
import socketserver
import urllib.parse
import urllib.request

PORT = int(os.environ.get("PORT", "8765"))
ROOT = os.path.dirname(os.path.abspath(__file__))
UPSTREAM = "https://query1.finance.yahoo.com"

# Only these exact request shapes are relayed.
ALLOWED = [
    re.compile(r"^/v8/finance/chart/[A-Za-z0-9.%\-]{1,24}\?[A-Za-z0-9=&.%_\-]{0,80}$"),
    re.compile(r"^/v1/finance/search\?[A-Za-z0-9=&.%_\-]{0,120}$"),
]


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "Tickr/1.0"

    def _send(self, code, body, ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urllib.parse.urlsplit(self.path)
        if url.path == "/api/ping":
            return self._send(200, b"ok")
        if url.path == "/api/yahoo":
            path = (urllib.parse.parse_qs(url.query).get("path") or [""])[0]
            if not any(p.match(path) for p in ALLOWED):
                return self._send(400, b"bad request")
            req = urllib.request.Request(UPSTREAM + path, headers={"User-Agent": "Mozilla/5.0"})
            try:
                with urllib.request.urlopen(req, timeout=15) as r:
                    return self._send(200, r.read(), "application/json")
            except Exception as e:  # network error, rate limit, etc.
                return self._send(502, ("upstream error: %s" % e).encode()[:200])
        if url.path in ("/", "/index.html"):
            with open(os.path.join(ROOT, "index.html"), "rb") as f:
                return self._send(200, f.read(), "text/html; charset=utf-8")
        return self._send(404, b"not found")

    def log_message(self, fmt, *args):
        pass


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == "__main__":
    with Server(("127.0.0.1", PORT), Handler) as srv:
        print("Tickr running at http://localhost:%d  (Ctrl+C to stop)" % PORT)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")
