
from http.server import BaseHTTPRequestHandler, HTTPServer
import platform

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        html = f"""
        <html>
        <head>
            <title>Simple Webserver</title>
        </head>
        <body>
            <h1>Windows Specifications</h1>

            <h3>Name: THIRUMURUGAN</h3>
            <h3>Register Number: 26012968</h3>

            <p>Operating System: {platform.system()}</p>
            <p>Windows Release: {platform.release()}</p>
            <p>Version: {platform.version()}</p>
            <p>Processor: {platform.processor()}</p>
            <p>Architecture: {platform.machine()}</p>

            <h2>TCP/IP Protocol Suite</h2>
            <p>Application Layer: HTTP, HTTPS, FTP, DNS, SMTP</p>
            <p>Transport Layer: TCP, UDP</p>
            <p>Internet Layer: IP, ICMP</p>
            <p>Network Access Layer: ARP, Ethernet</p>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

server = HTTPServer(("127.0.0.1", 8000), MyHandler)
print("Server running at http://127.0.0.1:8000")
server.serve_forever()
