"""Extrai o texto das sentenças, decisões e despachos do Justiça Verde e lê o cabeçalho do PJe.
Saída: work/bruto/<n>.txt e work/manifesto.json (um registro por arquivo de origem)."""
import sys, os, re, json, hashlib, unicodedata
import fitz, docx

RAIZ = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(os.path.join(OUT, 'bruto'), exist_ok=True)

PASTAS = [d for d in os.listdir(RAIZ) if d.startswith('CURSO DE FORMA') or d.startswith('JUSTIÇA VERDE - ')]

def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

def texto_pdf(p):
    d = fitz.open(p)
    t = '\n'.join(pg.get_text() for pg in d)
    return t, d.page_count

def texto_docx(p):
    d = docx.Document(p)
    return '\n'.join(par.text for par in d.paragraphs), 0

def campo(rx, t):
    m = re.search(rx, t, re.M)
    return m.group(1).strip() if m else ''

reg = []
for pasta in sorted(PASTAS):
    for dirp, _, fs in os.walk(os.path.join(RAIZ, pasta)):
        for f in sorted(fs):
            p = os.path.join(dirp, f)
            pl = r"\\?" + "\\" + os.path.abspath(p).replace("/", "\\")
            ext = f.lower().rsplit('.', 1)[-1]
            r = {'origem': os.path.relpath(p, RAIZ).replace('\\', '/'), 'pasta': pasta, 'sub': os.path.relpath(dirp, os.path.join(RAIZ, pasta)).replace('\\', '/'), 'arquivo': f, 'ext': ext}
            try:
                if ext == 'pdf':
                    t, np = texto_pdf(pl)
                elif ext == 'docx':
                    t, np = texto_docx(pl)
                else:
                    r['erro'] = 'formato nao lido'; reg.append(r); continue
            except Exception as e:
                r['erro'] = str(e)[:200]; reg.append(r); continue
            r['paginas'] = np
            r['escaneado'] = ext == 'pdf' and len(t.strip()) < 60 * max(np, 1)
            r['chars'] = len(t)
            r['numero'] = campo(r'^N[úu]mero:\s*([\d.\-]+)', t) or campo(r'PROCESSO(?: N[ºo°.]*)?:\s*([\d.\-]{20,25})', t)
            if not r['numero']:
                m = re.search(r'\b(\d{7}-\d{2}\.\d{4}\.4\.01\.\d{4})\b', t)
                if m: r['numero'] = m.group(1)
                else:
                    m = re.match(r'(\d{20})_', f)
                    if m:
                        n = m.group(1); r['numero'] = f'{n[:7]}-{n[7:9]}.{n[9:13]}.{n[13]}.{n[14:16]}.{n[16:]}'
            r['classe'] = campo(r'^Classe:\s*(.+)$', t) or campo(r'^CLASSE:\s*(.+)$', t)
            r['orgao'] = campo(r'^[ÓO]rg[ãa]o julgador:\s*(.+)$', t)
            r['assuntos'] = campo(r'^Assuntos:\s*(.+)$', t)
            r['segredo'] = campo(r'^Segredo de justi[çc]a\?\s*(\S+)', t)
            r['valor_causa'] = campo(r'^Valor da causa:\s*(.+)$', t)
            r['tipo_doc'] = campo(r'Documento id \d+ - (.+)$', t)
            m = re.search(r'Assinado eletronicamente por:\s*(.+?)\s*-\s*(\d{2}/\d{2}/\d{4})', t)
            r['assinante'] = m.group(1).strip() if m else ''
            r['data'] = m.group(2) if m else ''
            # partes do cabeçalho do PJe
            cab = t.split('Documentos\n')[0] if 'Documentos\n' in t[:6000] else t[:5000]
            partes = re.findall(r'([A-ZÀ-Ü][A-ZÀ-Ü0-9 .,&\'/-]{3,}?)\s*\((REU|RÉU|AUTOR|ADVOGADO|DEFENSOR[^)]*|TERCEIRO[^)]*|ASSISTENTE[^)]*|INVESTIGADO|INDICIADO|DENUNCIADO|EXECUTADO|EXEQUENTE|REQUERIDO|REQUERENTE|INTERESSADO|VITIMA|VÍTIMA|PERITO|TESTEMUNHA|CUSTOS LEGIS|FISCAL DA LEI|PROCURADOR|REPRESENTANTE[^)]*)\)', cab)
            r['partes'] = [[a.strip(), b] for a, b in partes]
            r['sha'] = hashlib.sha1(re.sub(r'\W+', '', sem_acento(t.lower()))[:200000].encode()).hexdigest()
            r['id'] = 'd%04d' % len(reg)
            with open(os.path.join(OUT, 'bruto', r['id'] + '.txt'), 'w', encoding='utf-8') as fo:
                fo.write(t)
            reg.append(r)

with open(os.path.join(OUT, 'manifesto.json'), 'w', encoding='utf-8') as fo:
    json.dump(reg, fo, ensure_ascii=False, indent=1)
print(len(reg), 'arquivos;', sum(1 for r in reg if r.get('erro')), 'com erro')
