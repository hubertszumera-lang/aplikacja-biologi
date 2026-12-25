# Wbudowuje testy maturalne (testy/t1.py–t4.py) do index.html jako window.MATURA
import json, re, runpy, pathlib
here = pathlib.Path(__file__).parent
data = []
for n in range(1, 5):
    Z = runpy.run_path(str(here / f't{n}.py'))['Z']
    for z in Z:
        for p in z['p']:
            assert p['t'] in ('pf', 'abc', 'dob', 'otw'), p
            if p['t'] == 'dob': assert len(p['a']) == len(p['l']) and max(p['a']) < len(p['r']), p['q']
            if p['t'] == 'abc': assert p['a'] < len(p['o'])
    data.append(Z)
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
tag = f'<script id="matura">window.MATURA={js};</script>'
f = here.parent / 'index.html'
s = f.read_text(encoding='utf-8')
if '<script id="matura">' in s:
    s = re.sub(r'<script id="matura">.*?</script>', lambda m: tag, s, flags=re.S)
else:
    i = s.index('<script id="notatki">')
    s = s[:i] + tag + '\n' + s[i:]
f.write_text(s, encoding='utf-8')
print('Testy:', [len(z) for z in data], 'zadań; pkt:', [sum(p['pk'] for z in Z for p in z['p']) for Z in data])
