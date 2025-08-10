import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = "."

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.path

        # If URL doesn't have an extension (no dot after last slash)
        if not os.path.splitext(path)[1]:
            # Try adding .html and check if file exists
            potential_path = path + ".html"
            if os.path.exists(os.path.join(DIRECTORY, potential_path.lstrip("/"))):
                self.path = potential_path
        
        # Continue with normal handling
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

if __name__ == "__main__":
    os.chdir(DIRECTORY)
    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        httpd.serve_forever()
