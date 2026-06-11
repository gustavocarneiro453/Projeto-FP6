"""
Servidor local para a Central de Privacidade Renner
Execute: python server.py
Acesse:  http://localhost:8000
"""
import http.server
import socketserver
import os
import webbrowser
from threading import Timer

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, format, *args):
        print(f"  {self.address_string()} → {format % args}")


def open_browser():
    webbrowser.open(f"http://localhost:{PORT}/index.html")


if __name__ == "__main__":
    os.chdir(DIRECTORY)
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("=" * 55)
        print("  Central de Privacidade Renner — Servidor Local")
        print("=" * 55)
        print(f"  URL: http://localhost:{PORT}/index.html")
        print("  Pressione Ctrl+C para encerrar.")
        print("=" * 55)
        Timer(1.0, open_browser).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n  Servidor encerrado.")
