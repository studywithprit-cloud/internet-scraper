import unittest
from main import extract_links


class Links(unittest.TestCase):
    def test_invalid_base(self):
        for base in ['http://[', 'https://a:bad', 'https://user@b']:
            html = f'<base href="{base}"><a href="book">Read</a>'
            self.assertEqual(extract_links(html, 'https://example.org/'), ['https://example.org/book'])

    def test_filter(self):
        html = ''.join(f'<a href="https://{host}/">x</a>' for host in
                       ['a:65536', ':dummy@a', 'bad host', 'example.org'])
        self.assertEqual(extract_links(html, ''), ['https://example.org/'])
