from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8080

HTML_CONTENT = """<!DOCTYPE html>
<html lang="hu">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CSO-Robotika – Vezérlőközpont</title>
</head>
<body>
    <h1>CSO-Robotika Localhost Szerver</h1>
    <p>A szerver sikeresen elindult!</p>
</body>
</html>
"""

class RobotHTTPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_CONTENT.encode("utf-8"))

def run_server(host: str = HOST, port: int = PORT):
    server = HTTPServer((host, port), RobotHTTPHandler)
    print(f"HTML server started: http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Server...")
        server.server_close()

if __name__ == "__main__":
    run_server()
