#!/usr/bin/env python3
from http.server import *
class H(BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.end_headers(); self.wfile.write(b'Hello from Effective Mobile!')
HTTPServer(('',8080),H).serve_forever()
