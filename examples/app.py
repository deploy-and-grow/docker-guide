"""Tiny example web app for the Docker guide.

Uses only the Python standard library, so it runs anywhere.
Open http://localhost:8000 after starting the container.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import os


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = os.environ.get("MESSAGE", "Hello from Docker!")
        body = (
            "<h1>🐳 " + message + "</h1>"
            "<p>Your container is running. Build • Deploy • Grow</p>"
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"Listening on port {port}...")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
