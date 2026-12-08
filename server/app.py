from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sys
sys.path.insert(0, '..')
from jobfeed.feed import load, search

jobs = load()

class JobHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/jobs'):
            from urllib.parse import urlparse, parse_qs
            parsed = urlparse(self.path)
            params = parse_qs(parsed.query)

            city = params.get('city', [None])[0]
            q = params.get('q', [None])[0]

            results = search(jobs, city=city, role_contains=q, fresher_only=True)

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(results).encode())
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), JobHandler)
    print('Server running on port 5000')
    server.serve_forever()
