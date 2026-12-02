"""Gera, a partir de org/, os arquivos do site (modelos/sentencas, dados/) e a pasta de sentenças do pacote (pkg/).
Uso: python publicar.py <repo> <pasta_saida_pacote>"""
import json, os, re, sys, shutil, collections, unicodedata, builtins
_abre = builtins.open
def open(f, m='r', **k):
    if 'w' in m and 'b' not in m: k.setdefault('newline', chr(10))
    return _abre(f, m, **k)
REPO, PKG = sys.argv[1], sys.argv[2]
R = json.load(open('org/registros.json', encoding='utf-8'))
TEMA = {'presc_penal': 'Prescrição e extinção da punibilidade', 'edital366': 'Citação por edital e art. 366 do CPP', 'insignif': 'Insignificância e tipicidade',
        'pj': 'Responsabilidade penal da pessoa jurídica', 'comp_penal': 'Competência em crime ambiental', 'garimpo': 'Garimpo e mineração',
        'indigena': 'Povos indígenas e comunidades tradicionais', 'cumprimento': 'Obrigação de fazer e recuperação da área', 'prova': 'Prova, perícia e imagens de satélite',
        'dano': 'Dano ambiental e responsabilidade civil', 'presc_civel': 'Prescrição na esfera cível', 'desmat': 'Desmatamento, flora e madeira',
        'app': 'APP e reserva legal', 'multa': 'Auto de infração, multa e embargo', 'uc': 'Unidades de conservação', 'licenc': 'Licenciamento',
        'fauna': 'Fauna e pesca', 'acp': 'Dano moral coletivo', 'geral': 'Outros temas'}
def slug(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')
SIG = {'Ação civil pública': 'ACP', 'Ação penal': 'Acao_penal', 'Procedimento comum (anulatória e outras)': 'Procedimento_comum', 'Mandado de segurança': 'MS'}
URL = 'https://sinergia-trf1.github.io/painel-Sinergia-justicaverde/'

for r in R:
    PRI = ['garimpo', 'indigena', 'uc', 'fauna', 'app', 'licenc', 'insignif', 'pj', 'comp_penal', 'edital366', 'multa', 'desmat', 'presc_penal', 'presc_civel', 'acp', 'dano', 'cumprimento', 'prova', 'geral']
    r['tema_principal'] = next(t for t in PRI if t in r['temas'] or t == 'geral')
    r['temas'] = [r['tema_principal']] + [t for t in r['temas'] if t != r['tema_principal']]
    loc = ' · '.join(x for x in [r['sede'] + ('/' + r['uf'] if r['uf'] else '') if r['sede'] else r['uf']] if x)
    r['titulo'] = f"{r['classe']} · {TEMA[r['tema_principal']]} · {r['resultado']}" if r['tipo'] == 'Sentença' else f"{r['tipo']} · {r['classe']} · {TEMA[r['tema_principal']]}"
    r['local'] = loc
    r['arq'] = f"{r['id']}_{SIG.get(r['classe'], slug(r['classe'])[:20])}_{r['tema_principal']}_{slug(r['resultado'])[:30]}_{r['uf'] or 'XX'}.txt"

def cabecalho(r):
    L = [f"SENTENÇA DO PROJETO JUSTIÇA VERDE · {r['id']}" if r['tipo'] == 'Sentença' else f"{r['tipo'].upper()} DO PROJETO JUSTIÇA VERDE · {r['id']}",
         r['titulo'],
         f"Processo: {r['numero'] or 'não identificado'}",
         f"Juízo: {r['orgao'] or 'não identificado'}" + (f" ({r['local']})" if r['local'] else ''),
         f"Tipo: {r['tipo']}{(' tipo ' + r['tipo_letra']) if r['tipo_letra'] else ''} · Data: {r['data'] or 'não identificada'}",
         f"Resultado: {r['resultado']}",
         f"Temas: {'; '.join(TEMA[t] for t in r['temas'])}"]
    if r['pontos']: L.append(f"Pontos enfrentados: {'; '.join(r['pontos'])}")
    if r['municipios']: L.append(f"Municípios citados: {', '.join(r['municipios'])}")
    L.append('Texto integral como publicado no PJe' + (' (lido por OCR de cópia digitalizada; confira no PJe antes de transcrever)' if r['ocr'] else '') +
             ('' if r['assinada_pje'] else '. Arquivo de minuta entregue pela equipe, sem a folha de assinatura do PJe') + '.')
    L.append('Classificação de tema, resultado e pontos feita por vocabulário: confira na leitura.')
    L.append('-' * 64)
    return '\n'.join(L) + '\n\n'

# ---------- site: um arquivo por sentença ----------
D = os.path.join(REPO, 'modelos', 'sentencas'); shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
for r in R:
    t = open(f"org/txt/{r['id']}.txt", encoding='utf-8').read()
    r['_txt'] = t
    open(os.path.join(D, r['arq']), 'w', encoding='utf-8').write(cabecalho(r) + t + '\n')

# ---------- índice detalhado ----------
ORD_C = ['Ação civil pública', 'Ação penal', 'Procedimento comum (anulatória e outras)', 'Mandado de segurança']
def chave(r): return (['Sentença', 'Decisão', 'Despacho'].index(r['tipo']), ORD_C.index(r['classe']) if r['classe'] in ORD_C else 9, r['classe'], r['tema_principal'], r['uf'], r['id'])
def linha(r, onde):
    s = [f"{r['id']} · {r['titulo']}", '   ' + ' · '.join(x for x in [f"Processo {r['numero'] or 'não identificado'}", r['orgao'], r['local'], r['data'] or 'sem data'] if x)]
    if r['municipios']: s.append(f"   Municípios citados: {', '.join(r['municipios'])}")
    if r['pontos']: s.append(f"   Pontos: {'; '.join(r['pontos'])}")
    s.append(f"   Arquivo: {onde}")
    return '\n'.join(s)
def indice(onde_de, titulo_arquivos):
    cont = collections.Counter(r['tipo'] for r in R)
    out = ['SENTENÇAS E DECISÕES DO PROJETO JUSTIÇA VERDE · ÍNDICE DETALHADO',
           f"{len(R)} peças de primeiro grau da Justiça Federal da 1ª Região produzidas no Justiça Verde e no Curso de Formação em Sentenças Ambientais: {cont['Sentença']} sentenças, {cont['Decisão']} decisões e {cont['Despacho']} despachos.",
           'Texto integral como publicado no PJe. Tema, resultado e pontos foram atribuídos por vocabulário e devem ser conferidos na leitura.',
           'Como procurar: por classe e tema (partes 1 e 2), por resultado (parte 3) e por estado e subseção (parte 4). ' + titulo_arquivos, '']
    out += ['=' * 70, 'PARTE 1 · SENTENÇAS, POR CLASSE E TEMA PRINCIPAL', '=' * 70]
    g = None
    for r in sorted([r for r in R if r['tipo'] == 'Sentença'], key=chave):
        k = (r['classe'], r['tema_principal'])
        if k != g:
            g = k; n = sum(1 for x in R if x['tipo'] == 'Sentença' and (x['classe'], x['tema_principal']) == k)
            out += ['', f"## {r['classe']} · {TEMA[r['tema_principal']]} ({n})", '']
        out.append(linha(r, onde_de(r)))
    out += ['', '=' * 70, 'PARTE 2 · DECISÕES E DESPACHOS', '=' * 70]
    g = None
    for r in sorted([r for r in R if r['tipo'] != 'Sentença'], key=lambda r: (r['tipo'], r['resultado'], r['id'])):
        k = (r['tipo'], r['resultado'])
        if k != g:
            g = k; out += ['', f"## {r['tipo']} · {r['resultado']}", '']
        out.append(linha(r, onde_de(r)))
    out += ['', '=' * 70, 'PARTE 3 · SENTENÇAS POR RESULTADO', '=' * 70]
    for res, n in collections.Counter(r['resultado'] for r in R if r['tipo'] == 'Sentença').most_common():
        ids = [r['id'] for r in sorted(R, key=lambda x: x['id']) if r['tipo'] == 'Sentença' and r['resultado'] == res]
        out += ['', f"## {res} ({n})", ', '.join(ids)]
    out += ['', '=' * 70, 'PARTE 4 · POR ESTADO E SUBSEÇÃO', '=' * 70]
    por = collections.defaultdict(list)
    for r in R: por[(r['uf_nome'] or 'Estado não identificado', r['sede'] or '')].append(r['id'])
    for (uf, sede), ids in sorted(por.items()):
        out += ['', f"## {uf}{(' · ' + sede) if sede else ''} ({len(ids)})", ', '.join(sorted(ids))]
    out += ['', '=' * 70, 'PARTE 5 · PONTOS ENFRENTADOS', '=' * 70]
    pp = collections.defaultdict(list)
    for r in R:
        for p in r['pontos']: pp[p].append(r['id'])
    for p, ids in sorted(pp.items(), key=lambda x: -len(x[1])):
        out += ['', f"## {p} ({len(ids)})", ', '.join(sorted(ids))]
    return '\n'.join(out) + '\n'

open(os.path.join(REPO, 'modelos', 'INDICE_SENTENCAS.txt'), 'w', encoding='utf-8').write(
    indice(lambda r: URL + 'modelos/sentencas/' + r['arq'], 'Cada item traz o link do texto integral no site.'))

# ---------- dados do site ----------
meta = [{'id': r['id'], 'a': 'modelos/sentencas/' + r['arq'], 't': r['titulo'], 'tp': r['tipo'], 'c': r['classe'], 'ra': r['ramo'], 'n': r['numero'], 'o': r['orgao'],
         'uf': r['uf'], 'un': r['uf_nome'], 's': r['sede'], 'mu': r['municipios'], 'j': r['data'], 'd': r['d8'], 'r': r['resultado'], 'h': r['temas'], 'pt': r['pontos'],
         'x': r['resumo'], 'ocr': 1 if r['ocr'] else 0} for r in sorted(R, key=lambda x: x['d8'] or '0', reverse=True)]
open(os.path.join(REPO, 'dados', 'sentencas_meta.js'), 'w', encoding='utf-8').write('window.JV_SENT=' + json.dumps(meta, ensure_ascii=False, separators=(',', ':')) + ';\n')
# textos para o buscador: mesmo formato dos acórdãos, tribunal "Sentenças"
recs = [{'t': 'SENT', 'i': r['id'], 'c': ('Sentença' if r['tipo'] == 'Sentença' else r['tipo']) + ' · ' + r['classe'], 'n': r['numero'], 'o': r['orgao'], 'm': '',
         'd': r['d8'] or '20250101', 'j': r['data'], 'p': '', 'e': r['_txt'], 'h': [h for h in r['temas'] if h != 'geral'] or ['geral'], 'ra': r['ramo'],
         'sr': r['resultado'], 'arq': 'modelos/sentencas/' + r['arq'], 'loc': r['local'], 'x': r['resumo']} for r in R]
recs.sort(key=lambda a: a['d'], reverse=True)
for f in os.listdir(os.path.join(REPO, 'dados')):
    if f.startswith('sentencas_texto_'): os.remove(os.path.join(REPO, 'dados', f))
lotes, cur, tam = [], [], 0
for a in recs:
    cur.append(a); tam += len(a['e'])
    if tam > 3_500_000: lotes.append(cur); cur, tam = [], 0
if cur: lotes.append(cur)
for i, l in enumerate(lotes, 1):
    open(os.path.join(REPO, 'dados', f'sentencas_texto_{i}.js'), 'w', encoding='utf-8').write(
        'window.JV.acordaos.push.apply(window.JV.acordaos,' + json.dumps(l, ensure_ascii=False, separators=(',', ':')) + ');\n')
json.dump({'arquivos': [f'sentencas_texto_{i}.js' for i in range(1, len(lotes) + 1)], 'total': len(recs),
           'sentencas': sum(1 for r in R if r['tipo'] == 'Sentença'), 'decisoes': sum(1 for r in R if r['tipo'] == 'Decisão'), 'despachos': sum(1 for r in R if r['tipo'] == 'Despacho')},
          open(os.path.join(REPO, 'dados', 'sentencas_info.json'), 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- pacote: arquivos agrupados (poucos arquivos, para não pesar em pasta sincronizada) ----------
shutil.rmtree(PKG, ignore_errors=True); os.makedirs(PKG)
grupos = collections.defaultdict(list)
for r in R:
    if r['tipo'] == 'Sentença':
        ramo = 'penal' if r['ramo'] == 'p' else 'civel'
        grupos[f"sentencas_{ramo}_{r['tema_principal']}"].append(r)
    else:
        grupos[f"{'decisoes' if r['tipo'] == 'Decisão' else 'despachos'}"].append(r)
onde = {}
narq = 0
for g, L in sorted(grupos.items()):
    L.sort(key=lambda r: r['id']); lote, tam, k = [], 0, 1
    def grava(lote, k):
        nome = f"{g}_{k:02d}.txt"
        corpo = ''.join(f"\n==================== {r['id']} · {r['titulo']} ====================\n" + cabecalho(r) + r['_txt'] + '\n' for r in lote)
        open(os.path.join(PKG, nome), 'w', encoding='utf-8').write(corpo.lstrip('\n'))
        for r in lote: onde[r['id']] = nome
    for r in L:
        lote.append(r); tam += len(r['_txt'])
        if tam > 400_000: grava(lote, k); k += 1; lote, tam = [], 0; narq += 1
    if lote: grava(lote, k); narq += 1
open(os.path.join(PKG, 'INDICE.txt'), 'w', encoding='utf-8').write(
    indice(lambda r: 'sistema/sentencas_de_referencia/' + onde[r['id']] + ' (procure pelo marcador ' + r['id'] + ')',
           'Cada item diz em que arquivo desta pasta está o texto; dentro do arquivo, cada peça começa com uma linha de sinais de igual e o seu código JV.'))
print('site:', len(R), 'arquivos; buscador:', len(lotes), 'lotes; pacote:', narq, 'arquivos agrupados')
json.dump([{k: v for k, v in r.items() if k != '_txt'} for r in R], open('org/registros_final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(REPO, 'dados', 'sentencas_info.js'), 'w', encoding='utf-8').write('window.JV_SENTINFO=' + open(os.path.join(REPO, 'dados', 'sentencas_info.json'), encoding='utf-8').read().strip() + ';\n')
