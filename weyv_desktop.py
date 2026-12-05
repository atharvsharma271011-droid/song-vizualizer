import http.server
import os
import socketserver
import sys
import threading
import webbrowser

try:
    import webview
    HAS_WEBVIEW = True
except ImportError:
    HAS_WEBVIEW = False

def get_resource_dir():
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=get_resource_dir(), **kwargs)
    def log_message(self, format, *args):
        pass

def start_local_server():
    server = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return port

if __name__ == "__main__":
    port = start_local_server()
    url = f"http://127.0.0.1:{port}/index.html"
    if HAS_WEBVIEW:
        webview.create_window("Weyv Desktop", url, width=1180, height=760, background_color="#07090f")
        webview.start()
    else:
        webbrowser.open(url)
        input("Weyv Desktop running at " + url + " — press Enter to quit...")
