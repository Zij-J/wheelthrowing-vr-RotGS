import http.server

# Write atomically so a partial JSON upload is never observed by readers.
class H(http.server.BaseHTTPRequestHandler):
    # The Android app scans the LAN and recognises the receiver by this exact body.
    def do_GET(self):
        b = b'rotgs-receiver'
        self.send_response(200)
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)
    def do_POST(self):
        b = self.rfile.read(int(self.headers['Content-Length']))
        open('/shared/rotation.json.tmp', 'wb').write(b)
        import os; os.replace('/shared/rotation.json.tmp', '/shared/rotation.json')
        self.send_response(200); self.end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 8000), H).serve_forever()
