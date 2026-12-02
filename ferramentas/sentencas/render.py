import json, os, sys, fitz
RAIZ = sys.argv[1]
R = json.load(open('manifesto.json', encoding='utf-8'))
BS = chr(92)
n = 0
for r in R:
    if not r.get('escaneado'):
        continue
    p = BS + BS + '?' + BS + os.path.abspath(os.path.join(RAIZ, r['origem'])).replace('/', BS)
    d = fitz.open(p)
    for i, pg in enumerate(d):
        out = f"png/{r['id']}_{i:03d}.png"
        if os.path.exists(out):
            continue
        pg.get_pixmap(dpi=200, colorspace=fitz.csGRAY).save(out)
        n += 1
print(n, 'paginas')
