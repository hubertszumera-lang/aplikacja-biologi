# Wbudowuje notatki (pliki notatki/<id>.md) do index.html jako window.NOTATKI.
# Uruchom z folderu biologia-rozszerzona:  python3 notatki/wbuduj.py
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
notes = {p.stem: p.read_text(encoding='utf-8').strip() for p in sorted((root / 'notatki').glob('*.md'))}
block = '<script id="notatki">window.NOTATKI=' + json.dumps(notes, ensure_ascii=False).replace('</', '<\\/') + ';</script>'
html = (root / 'index.html').read_text(encoding='utf-8')
if '<script id="notatki">' in html:
    html = re.sub(r'<script id="notatki">.*?;</script>', lambda m: block, html, count=1, flags=re.S)
else:
    i = html.index('window.KURS')
    j = html.index('</script>', i) + len('</script>')
    html = html[:j] + '\n' + block + html[j:]
(root / 'index.html').write_text(html, encoding='utf-8')
print('Notatki:', ', '.join(notes) or 'brak')
