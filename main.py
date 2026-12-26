"""List unique web links from one local document or one HTTP response."""
import argparse
from pathlib import Path
from urllib.parse import urljoin, urldefrag, urlsplit

import requests
from bs4 import BeautifulSoup


def extract_links(html, base):
    soup = BeautifulSoup(html, "html.parser")
    tag = soup.find("base", href=True)
    if tag:
        try:
            candidate = urljoin(base, tag["href"])
            parsed = urlsplit(candidate)
            if (parsed.scheme in ("http", "https") and parsed.hostname
                    and parsed.username is None and parsed.port != 0):
                base = candidate
        except ValueError:
            pass  # Ignore malformed base tags and keep the document URL.
    links = {}
    for anchor in soup.find_all("a", href=True):
        href = anchor["href"].strip()
        if not href or href.startswith("#"):
            continue
        try:
            url = urldefrag(urljoin(base, href)).url
            parts = urlsplit(url)
            if parts.scheme in ("http", "https") and parts.hostname and parts.username is None and parts.port != 0 and not any(c.isspace() for c in parts.netloc):
                links[url] = None
        except ValueError:
            continue
    return list(links)


def scrape_website(url):
    with requests.get(url, timeout=(5, 10), stream=True) as response:
        response.raise_for_status()
        if "html" not in response.headers.get("Content-Type", "").lower():
            raise ValueError("Expected an HTML page.")
        body = bytearray()
        for chunk in response.iter_content(65536):
            if len(body) + len(chunk) > 2_000_000:
                raise ValueError("Page exceeds 2 MB.")
            body.extend(chunk)
        return extract_links(bytes(body), response.url)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="HTML file or HTTP(S) URL")
    parser.add_argument("--base", default="", help="Base URL for local relative links")
    args = parser.parse_args()
    try:
        if args.source.startswith(("http://", "https://")):
            links = scrape_website(args.source)
        else:
            links = extract_links(Path(args.source).read_bytes(), args.base)
    except (OSError, ValueError, requests.RequestException) as exc:
        parser.error(str(exc))
    for link in links:
        print(link)


if __name__ == "__main__":
    main()
