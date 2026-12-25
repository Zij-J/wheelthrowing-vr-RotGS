import http.server

# Write atomically so a partial JSON upload is never observed by readers.
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        b = self.rfile.read(int(self.headers['Content-Length']))
        open('/shared/rotation.json.tmp', 'wb').write(b)
        import os; os.replace('/shared/rotation.json.tmp', '/shared/rotation.json')
        self.send_response(200); self.end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 8000), H).serve_forever()
