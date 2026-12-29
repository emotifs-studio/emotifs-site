# emotifs-site

The website at https://emotifs.com.

- `index.html`: the page
- `privacy/`: the privacy page
- `fr/`, `es/`, `pt/`, `it/`, `el/`, `ja/`: generated language versions, never edited by hand
- `tools/`: `languages.py` holds all translations, `build.py` generates every page
- `emotifs/`: video loops, music, images and fonts

The server checks this repository every 15 minutes and publishes changes to these files. Files removed here are not removed from the server.

## Changing text or adding a scene

1. Edit the English page (`index.html` or `privacy/index.html`).
2. Add or update the same text in `tools/languages.py` for every other language, German included.
3. Run `python3 tools/build.py`. It stops if a known English line has changed or a translation is missing. New lines must be added to `languages.py`, or they stay in English.
4. Add the YouTube title and description in the same languages, plus German (YouTube only; it links to the English site).
