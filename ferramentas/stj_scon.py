# Troca, na base do pacote, a linha CONSULTA dos julgados do STJ pelo endereço da pesquisa de jurisprudência (SCON) com o número a pesquisar.
import sys, os, re, glob
base = sys.argv[1]
def curto(ident):
    m = re.match(r'\s*(.+?)\s+n\.\s*([\d.\-/]+)', ident)
    if not m: return ''
    classe = re.split(r'\s+(?:no|nos|na|nas)\s+', m.group(1))[-1].strip()
    return classe + ' ' + re.sub(r'\D', '', m.group(2))
n = 0
for f in glob.glob(os.path.join(base, '**', '*.txt'), recursive=True):
    s = open(f, encoding='utf-8').read()
    if 'processo.stj.jus.br' not in s: continue
    blocos = s.split('==================== JULGADO ')
    for i, b in enumerate(blocos):
        if 'processo.stj.jus.br' not in b: continue
        mi = re.search(r'^IDENTIFICAÇÃO:\s*([^|\n]+)', b, re.M)
        q = curto(mi.group(1)) if mi else ''
        novo = 'CONSULTA: https://scon.stj.jus.br/SCON/' + (' · pesquisar: ' + q if q else '')
        b2, k = re.subn(r'^CONSULTA:\s*https://processo\.stj\.jus\.br/\S*', novo, b, flags=re.M)
        blocos[i] = b2; n += k
    open(f, 'w', encoding='utf-8').write('==================== JULGADO '.join(blocos))
print('linhas trocadas', n)
