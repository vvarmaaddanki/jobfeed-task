import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import sys
import os

# Load jobs from data directory relative to jobfeed/feed.py
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from jobfeed.feed import load, search

jobs = load()

class JobHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/jobs'):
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

def handler(event, context):
    """Vercel Python Serverless Function entry point"""
    import io
    
    class MockRequest:
        def __init__(self, path):
            self.path = path
            self.rfile = io.BytesIO()
            self.wfile = io.BytesIO()
            self.headers = {}
            
        def makefile(self, mode, bufsize=-1):
            if 'r' in mode:
                return io.BytesIO((self.path + '\n').encode())
            return io.BytesIO()
    
    # Simple response
    path = event.get('path', '/jobs')
    query = event.get('query', {})
    
    city = query.get('city', [None])[0] if isinstance(query.get('city'), list) else query.get('city')
    q = query.get('q', [None])[0] if isinstance(query.get('q'), list) else query.get('q')
    
    results = search(jobs, city=city, role_contains=q, fresher_only=True)
    
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(results)
    }

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), JobHandler)
    print('Server running on port 5000')
    server.serve_forever()
