# Page Link Extractor

Enter a page URL and inspect the links found in its markup.

**Python · HTTP · HTML parsing**

## How it works

The command-line script reads one URL and parses the returned document. It provides a small example of separating retrieval from link extraction.

## Run locally

Use an activated Python virtual environment.

```powershell
python -m pip install -r requirements.txt
python main.py
```

## What to check

Enter `https://example.com` when prompted and compare the output with the page source.

## Scope and limitations

Links created after page load by JavaScript may be absent. Use pages you are allowed to retrieve.
