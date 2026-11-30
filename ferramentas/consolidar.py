# -*- coding: utf-8 -*-
"""Consolida as exportações da cabine (Justiça Verde).
Uso: python3 ferramentas/consolidar.py <pasta com os .zip ou .json recebidos> [pasta de saída do detalhe]
Lê todos os arquivos justica_verde_exportacao_*.zip (ou dados.json soltos) da pasta, junta os processos
(se o mesmo processo vier em mais de um arquivo, vale o do arquivo gerado por último) e grava:
- evolucao.json, na raiz do repositório: SÓ os totais agregados, que a página Evolução do projeto mostra;
- consolidado.json e consolidado.csv, na pasta de saída (por padrão, a própria pasta de entrada): o detalhe
  por processo, que fica com a coordenação e NUNCA vai para o repositório, que é público.
A conta é a mesma de evolucao.js (função agrega)."""
import csv, datetime, io, json, os, re, sys, zipfile
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def num(v):
    if isinstance(v, (int, float)): return float(v)
    if v in ('', None): return 0.0
    x = re.sub(r'[^\d,.-]', '', str(v))
    if ',' in x: x = x.replace('.', '').replace(',', '.')
    try: return float(x)
    except ValueError: return 0.0
def iso(d):
    m = re.match(r'^(\d{2})/(\d{2})/(\d{4})$', str(d or '').strip())
    return f'{m.group(3)}-{m.group(2)}-{m.group(1)}' if m else ''
sim = lambda v: v == 'sim' or v is True
def concluido(r):
    d = r.get('dados') or {}
    return bool(d.get('data_assinatura') or re.match(r'(?i)conclu', r.get('situacao_na_cabine') or ''))

def agrega(regs):
    A = dict(gerado_em=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), processos=len(regs), sentencas=0, decisoes_e_despachos=0,
             resultado={}, tipo_caso={}, bioma={}, uf={}, area_ha=0.0, indenizacao=0.0, dano_moral_coletivo=0.0, prad=0, pericia=0,
             inversao_onus=0, satelite={}, precedentes={}, meta2=0, meta6=0, por_dia={}, idade_media_anos=None)
    def inc(o, k):
        if k: o[k] = o.get(k, 0) + 1
    soma = n = 0
    for r in regs:
        d = r.get('dados') or {}; ok = concluido(r); sent = (not d.get('ato')) or d.get('ato') == 'Sentença'
        if ok and sent: A['sentencas'] += 1
        if ok and not sent: A['decisoes_e_despachos'] += 1
        if not ok: continue
        for k in ('resultado', 'tipo_caso', 'bioma', 'uf'): inc(A[k], d.get(k))
        for k in ('area_ha', 'indenizacao', 'dano_moral_coletivo'): A[k] += num(d.get(k))
        for k in ('prad', 'pericia', 'inversao_onus', 'meta2', 'meta6'):
            if sim(d.get(k)): A[k] += 1
        for k in ('satelite', 'precedentes'):
            for x in (d.get(k) if isinstance(d.get(k), list) else []): inc(A[k], x)
        dia = iso(d.get('data_assinatura')) or (r.get('concluida_em') or '')[:10]
        if dia and sent: A['por_dia'][dia] = A['por_dia'].get(dia, 0) + 1
        di = iso(d.get('data_distribuicao'))
        if di and dia:
            a = (datetime.date.fromisoformat(dia) - datetime.date.fromisoformat(di)).days / 365.25
            if a >= 0: soma += a; n += 1
    A['area_ha'] = round(A['area_ha'], 4)
    for k in ('indenizacao', 'dano_moral_coletivo'): A[k] = round(A[k], 2)
    if n: A['idade_media_anos'] = round(soma / n, 1)
    return A

def ler(pasta):
    lotes = []
    for nome in sorted(os.listdir(pasta)):
        p = os.path.join(pasta, nome)
        try:
            if nome.lower().endswith('.zip'):
                with zipfile.ZipFile(p) as z:
                    alvo = [n for n in z.namelist() if n.split('/')[-1] == 'dados.json']
                    if alvo: lotes.append((nome, json.loads(z.read(sorted(alvo, key=len)[0]).decode('utf-8'))))
            elif nome.lower().endswith('.json') and not nome.startswith('consolidado'):
                j = json.load(open(p, encoding='utf-8'))
                if isinstance(j, dict) and 'processos' in j: lotes.append((nome, j))
        except Exception as e:
            print('não li', nome, '-', e)
    return lotes

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    ent = sys.argv[1]; sai = sys.argv[2] if len(sys.argv) > 2 else ent
    if os.path.abspath(sai).startswith(os.path.abspath(RAIZ) + os.sep) or os.path.abspath(sai) == os.path.abspath(RAIZ):
        print('A pasta de saída do detalhe não pode ficar dentro do repositório, que é público.'); sys.exit(1)
    lotes = ler(ent); P = {}; campos = []
    for nome, j in sorted(lotes, key=lambda x: x[1].get('gerado_em', '')):
        campos = j.get('campos') or campos
        for r in j.get('processos', []):
            r['arquivo_de_origem'] = nome; P[r.get('processo')] = r
    regs = [P[k] for k in sorted(P)]
    json.dump(dict(gerado_em=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), arquivos=[n for n, _ in lotes], campos=campos, processos=regs),
              open(os.path.join(sai, 'consolidado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    chaves = [c['chave'] for c in campos]; rot = [c['rotulo'] for c in campos]
    b = io.StringIO(); w = csv.writer(b, delimiter=';', lineterminator='\r\n')
    w.writerow(['Processo', 'Situação na cabine', 'Concluída em', 'Arquivo de origem'] + rot)
    for r in regs:
        d = r.get('dados') or {}
        cel = lambda v: ', '.join(v) if isinstance(v, list) else (str(v).replace('.', ',') if isinstance(v, (int, float)) else ('' if v is None else str(v)))
        w.writerow([r.get('processo', ''), r.get('situacao_na_cabine', ''), (r.get('concluida_em') or '')[:10], r.get('arquivo_de_origem', '')] + [cel(d.get(k)) for k in chaves])
    open(os.path.join(sai, 'consolidado.csv'), 'w', encoding='utf-8-sig', newline='').write(b.getvalue())
    A = agrega(regs)
    json.dump(A, open(os.path.join(RAIZ, 'evolucao.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"{len(lotes)} arquivo(s), {len(regs)} processo(s); sentenças: {A['sentencas']}; decisões e despachos: {A['decisoes_e_despachos']}")
    print('Detalhe (não publicar):', os.path.join(sai, 'consolidado.json'), 'e consolidado.csv')
    print('Totais para o site:', os.path.join(RAIZ, 'evolucao.json'))
if __name__ == '__main__': main()
