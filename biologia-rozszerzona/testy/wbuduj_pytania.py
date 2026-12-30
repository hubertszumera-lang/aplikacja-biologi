# Wbudowuje pytania testów tematów (testy/p1.txt–p4.txt) do index.html jako window.PYTANIA.
# Format: "# id tematu", "? pytanie", "+ poprawna", trzy razy "- błędna", "! wyjaśnienie".
# Nowe pytania dopisuj NA KOŃCU tematu: zapisany postęp wskazuje pytania po pozycji.
import json, re, pathlib
here = pathlib.Path(__file__).parent
P, t, q = {}, None, None
for n in range(1, 5):
    for nr, l in enumerate((here / f'p{n}.txt').read_text(encoding='utf-8').splitlines(), 1):
        if not l.strip(): continue
        z, x = l[0], l[2:].strip(); gdzie = f'p{n}.txt:{nr}'
        if z == '#': t = P.setdefault(x, [])
        elif z == '?': q = {'q': x, 'o': [], 'e': ''}; t.append(q)
        elif z == '+': assert not q['o'], gdzie; q['o'].append(x)
        elif z == '-': assert q['o'], gdzie; q['o'].append(x)
        elif z == '!': q['e'] = x
        else: raise SystemExit(f'{gdzie}: nieznana linia')
zle = 0
for k, Q in P.items():
    assert len({x['q'] for x in Q}) == len(Q), k
    for x in Q: assert len(set(x['o'])) == 4 and x['e'], (k, x['q'])
w = [x for Q in P.values() for x in Q]
naj = [x for x in w if len(x['o'][0]) > max(map(len, x['o'][1:]))]
js = json.dumps(P, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
tag = f'<script id="pytania">window.PYTANIA={js};</script>'
f = here.parent / 'index.html'; s = f.read_text(encoding='utf-8')
if '<script id="pytania">' in s: s = re.sub(r'<script id="pytania">.*?</script>', lambda m: tag, s, flags=re.S)
else: i = s.index('<script id="matura">'); s = s[:i] + tag + '\n' + s[i:]
f.write_text(s, encoding='utf-8')
print(len(P), 'tematów,', len(w), 'pytań; poprawna najdłuższa w', f'{len(naj)/len(w):.0%}')
if __import__('sys').argv[1:] == ['-v']:
    for x in naj:
        d = len(x['o'][0]) - max(map(len, x['o'][1:]))
        if d >= 6: print(d, x['q'][:70], '|', x['o'][0])
