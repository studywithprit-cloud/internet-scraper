# HTML Link Extractor

List unique HTTP and HTTPS destinations in document order. The parser resolves relative links and HTML base tags, removes fragments and skips mail links. It never follows extracted links.

## Offline example

~~~sh
python -m pip install -r requirements.txt
python main.py example.html --base https://example.org/a/
python -m unittest -v
~~~

Expect /docs and /a/help on example.org. Without a base URL only absolute links resolve, unless the page defines its own base.

## One online page

Pass a permitted public HTTP(S) URL instead of the filename. The client follows redirects, applies connection and read timeouts, and limits downloaded HTML to 2 MB. JavaScript is not executed. Use only pages you have permission to read. The tests run offline.

## Try the new behavior

Malformed base URLs fall back to the document URL. Links containing credentials or invalid ports are skipped. Run python -m unittest to verify the local examples.
