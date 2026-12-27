#!/usr/bin/env python3
"""Local preview server with clean URLs, /home redirect, and the custom 404 page."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse
import os

ROOT = Path(__file__).resolve().parents[1]
PORT = int(os.environ.get("PORT", "4173"))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        if path in ("/home", "/home/"):
            self.send_response(301)
            self.send_header("Location", "/")
            self.end_headers()
            return

        candidate = self._resolve(path)
        if candidate is None:
            self._send_404()
            return

        self.path = "/" + str(candidate.relative_to(ROOT)).replace(os.sep, "/")
        if parsed.query:
            self.path += "?" + parsed.query
        if self.command == "HEAD":
            return super().do_HEAD()
        return super().do_GET()

    def do_HEAD(self):
        parsed = urlparse(self.path)
        path = unquote(parsed.path)
        if path in ("/home", "/home/"):
            self.send_response(301)
            self.send_header("Location", "/")
            self.end_headers()
            return
        candidate = self._resolve(path)
        if candidate is None:
            self._send_404()
            return
        self.path = "/" + str(candidate.relative_to(ROOT)).replace(os.sep, "/")
        return SimpleHTTPRequestHandler.do_HEAD(self)

    def _resolve(self, path):
        rel = path.lstrip("/")
        direct = (ROOT / rel).resolve()
        if not str(direct).startswith(str(ROOT)):
            return None
        if direct.is_file():
            return direct
        if path.endswith("/") or path == "/":
            index = (ROOT / rel / "index.html").resolve()
            if index.is_file():
                return index
        folder_index = (ROOT / rel / "index.html").resolve()
        if folder_index.is_file():
            return folder_index
        html_file = (ROOT / (rel + ".html")).resolve()
        if html_file.is_file():
            return html_file
        return None

    def _send_404(self):
        body = (ROOT / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("[%s] %s" % (self.log_date_time_string(), fmt % args))


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Serving {ROOT} at http://127.0.0.1:{PORT}")
    server.serve_forever()
