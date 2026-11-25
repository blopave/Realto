# Servidor local del preview: como `python3 -m http.server`, pero sin caché (Chrome mostraba versiones viejas).
import http.server, sys, os
class SinCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, max-age=0')
        super().end_headers()
    def log_message(self, *a): pass
os.chdir(sys.argv[1] if len(sys.argv) > 1 else '.')
http.server.ThreadingHTTPServer(('127.0.0.1', 4176), SinCache).serve_forever()
