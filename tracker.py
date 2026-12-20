#!/usr/bin/env python3
"""
LeetCode Problem Tracker: local app.

Run:   python3 tracker.py        (on Windows: python tracker.py)
Then:  your browser opens http://localhost:8765. Leave this window open while you use it.
Stop:  Ctrl+C

Your progress is saved to progress.json in this folder (and the previous version to
progress.json.bak), so clearing your browser history never touches it.
Only Python's standard library is used. Nothing to install.
"""
import http.server
import json
import os
import sys
import threading
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "index.html")
DATA = os.path.join(HERE, "progress.json")
PORT = int(os.environ.get("TRACKER_PORT", "8765"))
ALLOWED_ORIGINS = {f"http://localhost:{PORT}", f"http://127.0.0.1:{PORT}"}


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            with open(PAGE, "rb") as f:
                return self.send(200, f.read(), "text/html; charset=utf-8")
        if path == "/api/progress":
            if not os.path.exists(DATA):
                return self.send(200, b"null")
            try:
                with open(DATA, "rb") as f:
                    raw = f.read()
                json.loads(raw)  # make sure it's readable before handing it to the page
                return self.send(200, raw)
            except (OSError, ValueError):
                return self.send(500, b'{"error": "progress.json could not be read. Check it, or restore progress.json.bak."}')
        return self.send(404, b'{"error": "not found"}')

    def do_POST(self):
        if self.path.split("?")[0] != "/api/progress":
            return self.send(404, b'{"error": "not found"}')
        # Only accept saves from the tracker page itself, not from other websites.
        origin = self.headers.get("Origin")
        if origin is not None and origin not in ALLOWED_ORIGINS:
            return self.send(403, b'{"error": "forbidden"}')
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict) or not isinstance(data.get("p"), dict):
                raise ValueError("not tracker data")
        except (ValueError, TypeError):
            return self.send(400, b'{"error": "bad data"}')
        # Write safely: new file first, then swap it in, keeping the previous version as a backup.
        tmp = DATA + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        if os.path.exists(DATA):
            os.replace(DATA, DATA + ".bak")
        os.replace(tmp, DATA)
        return self.send(200, b'{"ok": true}')

    def send(self, code, body, ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # keep the terminal quiet
        pass


def main():
    if not os.path.exists(PAGE):
        sys.exit("index.html must be in the same folder as tracker.py")
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        url = f"http://localhost:{PORT}"
        print(f"Port {PORT} is busy. If the tracker is already running, just open {url}")
        webbrowser.open(url)
        return
    url = f"http://localhost:{PORT}"
    print(f"Tracker running at {url}")
    print(f"Saving to {DATA}")
    print("Leave this window open while you use it. Press Ctrl+C to stop.")
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. Your progress is saved in progress.json.")


if __name__ == "__main__":
    main()
