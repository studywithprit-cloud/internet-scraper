import unittest
from pathlib import Path
from unittest.mock import patch
from main import extract_links, scrape_website


class LinkTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(extract_links(Path("example.html").read_bytes(), "https://example.org/a/"),
                         ["https://example.org/docs", "https://example.org/a/help"])

    def test_base_and_invalid(self):
        html = '<base href="/guide/"><a href="next"><a href="#x"><a href="https://["><a href="javascript:void(0)">'
        self.assertEqual(extract_links(html, "https://example.org"), ["https://example.org/guide/next"])

    @patch("main.requests.get")
    def test_limits(self, get):
        response = get.return_value.__enter__.return_value
        response.headers = {"Content-Type":"image/png"}
        with self.assertRaises(ValueError):
            scrape_website("https://example.org")
        response.headers = {"Content-Type":"text/html"}
        response.iter_content.return_value = [b"x" * 2000001]
        with self.assertRaises(ValueError):
            scrape_website("https://example.org")

    def test_local_http(self):
        from http.server import BaseHTTPRequestHandler, HTTPServer
        from threading import Thread

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
                self.end_headers()
                self.wfile.write(b'<a href="guide">Docs</a>')

            def log_message(self, *args):
                pass

        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            base = "http://127.0.0.1:" + str(server.server_port)
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                self.assertEqual(scrape_website(base + "/docs/index.html"), [base + "/docs/guide"])
            finally:
                server.shutdown()
                thread.join()
