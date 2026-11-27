"""Local preview with Vercel-style clean URLs: python3 scripts/serve.py [port]"""
import http.server, os, sys
ROOT = os.path.join(os.path.dirname(__file__), "..", "site")
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def send_head(self):
        path = self.path.split("?")[0]
        local = os.path.join(ROOT, path.lstrip("/"))
        if not os.path.splitext(path)[1] and not os.path.isdir(local) and os.path.exists(local + ".html"):
            self.path = path + ".html"
        elif not os.path.exists(local) and not os.path.isdir(local):
            self.path = "/404.html"
        return super().send_head()
http.server.ThreadingHTTPServer(("", int(sys.argv[1]) if len(sys.argv) > 1 else 4321), H).serve_forever()
