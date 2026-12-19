"""Optional loopback-only preview using the Python standard library."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import webbrowser

INDEX = Path(__file__).with_name("index.html").read_bytes()

class Dashboard(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path not in ("/", "/index.html"):
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(INDEX)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(INDEX)

if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Dashboard) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print("ScamShield:", url, "  Press Ctrl+C to stop.", flush=True)
        webbrowser.open_new_tab(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
