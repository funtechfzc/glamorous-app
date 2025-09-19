#!/usr/bin/env python3
"""
Simple HTTP server to preview the Glamorous onboarding splash screen
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)

def main():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"🌟 Glamorous Preview Server")
        print(f"📱 Serving at: http://localhost:{PORT}")
        print(f"🎨 Open your browser to view the splash screen")
        print(f"⏹️  Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Server stopped")

if __name__ == "__main__":
    main()
