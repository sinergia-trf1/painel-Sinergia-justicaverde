"""Organiza as sentenças do Justiça Verde: limpa, deduplica, anonimiza, classifica.
Entrada: manifesto.json, bruto/, json/ (planilhas das equipes). Saída: org/registros.json e org/txt/<id>.txt"""
import json, os, re, unicodedata, collections, glob

os.makedirs('org/txt', exist_ok=True)
R = json.load(open('manifesto.json', encoding='utf-8'))

def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s or '') if unicodedata.category(c) != 'Mn')
def norm(s):
    return sa(s).lower()

# ---------------- dados das equipes ----------------
EQ = {}
for f in glob.glob('json/*.json'):
    try:
        a = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    for x in (a if isinstance(a, list) else [a]):
        n = re.sub(r'\s', '', str(x.get('numero_processo', '')))
        if n: EQ[n] = x

# ---------------- seleção ----------------
ADMIN = re.compile(r'^(SEI_|Resumo_|RELAT[ÓO]RIO DOS PROCESSOS|Ambiental \.url)', re.I)
def tipo_de(r, t):
    td = r.get('tipo_doc') or ''
    if td:
        m = re.match(r'Senten[çc]a Tipo ([A-E])', td)
        if m: return 'Sentença', m.group(1)
        if td.startswith('Decis'): return 'Decisão', ''
        if td.startswith('Despacho'): return 'Despacho', ''
    nome = norm(r['arquivo'])
    if re.search(r'procedente|procedencia|absolv|condena|sentenca', nome) and not re.search(r'decisao|despacho', nome): 
        m = re.search(r'sentenca tipo\s*"?([a-e])', norm(t[:2500]))
        return 'Sentença', (m.group(1).upper() if m else '')
    cab = norm(t[:2500])
    if 'despacho' in nome: return 'Despacho', ''
    if 'decis' in nome or 'diligencia' in nome: return 'Decisão', ''
    m = re.search(r'sentenca tipo\s*"?([a-e])\b', cab)
    if m: return 'Sentença', m.group(1).upper()
    if 'sentenca' in nome or 'sentenca' in cab: return 'Sentença', ''
    if re.search(r'\bdecisao\b', cab): return 'Decisão', ''
    if re.search(r'\bdespacho\b', cab): return 'Despacho', ''
    return 'Sentença', ''

# ---------------- limpeza ----------------
RUIDO = [r'^Num\.\s*\d+\s*-\s*P[áa]g\.\s*\d+', r'^Assinado eletronicamente por:', r'^https?://pje', r'^N[úu]mero do documento:',
         r'^Documento id \d+', r'^Este documento foi gerado pelo usu', r'^\d{2}/\d{2}/\d{4}$', r'^P[áa]gina \d+ de \d+$', r'^\f$']
RUIDO = [re.compile(x) for x in RUIDO]
def limpa(t, pje):
    if pje:
        i = t.find('Documento id ')
        if i > 0: t = t[i:]
    linhas = [l.strip() for l in t.replace('\r', '').split('\n')]
    linhas = [l for l in linhas if not any(rx.search(l) for rx in RUIDO)]
    cheias = sorted(len(l) for l in linhas if len(l) > 20)
    larg = cheias[int(len(cheias) * 0.8)] if cheias else 90
    pars, cur = [], []
    for l in linhas:
        if not l:
            if cur: pars.append(' '.join(cur)); cur = []
            continue
        if cur and re.search(r'[A-Za-zÀ-ÿ]-$', cur[-1]) and re.match(r'[a-zà-ÿ]', l):
            p1 = re.search(r'([A-Za-zÀ-ÿ]+)-$', cur[-1]).group(1); p2 = re.match(r'[a-zà-ÿ]+', l).group(0)
            if VOC[(p1 + p2).lower()] > VOC[(p1 + '-' + p2).lower()]:
                cur[-1] = cur[-1][:-1] + l   # sílaba separada no fim da linha: junta sem hífen
            else:
                cur[-1] = cur[-1] + l        # hífen verdadeiro: junta mantendo o hífen
            continue
        cur.append(l)
        curta = len(l) < 0.82 * larg
        if curta and (re.search(r'[.:;!?)"”]$', l) or l.isupper() or len(l) < 45):
            pars.append(' '.join(cur)); cur = []
    if cur: pars.append(' '.join(cur))
    pars = [re.sub(r'[ \t]{2,}', ' ', p).strip() for p in pars]
    return '\n\n'.join(p for p in pars if p)

# ---------------- anonimização ----------------
INST = re.compile(r'minist[ée]rio|instituto|ibama|icmbio|incra|funai|uni[ãa]o|estado d|munic[íi]pio|fazenda nacional|fundac|ag[êe]ncia|procuradoria|defensoria|conselho|universidade|caixa econ|banco|secretaria|departamento|pol[íi]cia|advocacia|fiscal da lei|justi[çc]a|tribunal|ju[íi]zo|companhia|empresa brasileira|centrais el|petrobras|eletro', re.I)
EMPRESA = re.compile(r'\b(ltda|s/?a|s\.a\.|eireli|\bme\b|epp|cia|comercio|com[ée]rcio|industria|ind[úu]stria|servicos|servi[çc]os|transportes|madeireira|mineracao|minera[çc][ãa]o|agropecu|cooperativa|associa[çc][ãa]o|empreendimentos|construtora|engenharia)\b', re.I)
PAPEL = {'REU': 'RÉU', 'RÉU': 'RÉU', 'DENUNCIADO': 'RÉU', 'INVESTIGADO': 'RÉU', 'INDICIADO': 'RÉU', 'EXECUTADO': 'RÉU', 'REQUERIDO': 'RÉU',
         'AUTOR': 'AUTOR', 'EXEQUENTE': 'AUTOR', 'REQUERENTE': 'AUTOR', 'ADVOGADO': 'ADVOGADO', 'TERCEIRO': 'TERCEIRO', 'INTERESSADO': 'TERCEIRO',
         'VITIMA': 'VÍTIMA', 'VÍTIMA': 'VÍTIMA', 'TESTEMUNHA': 'TESTEMUNHA', 'PERITO': 'PERITO', 'ASSISTENTE': 'TERCEIRO', 'REPRESENTANTE': 'REPRESENTANTE'}
PALAVRA_COMUM = set(norm(x) for x in '''de da do das dos e a o santa santo sao são silva costa rosa lima rocha vale campo campos
bom boa nova novo porto rio mar sol paz luz cruz alves pereira souza sousa oliveira santos ferreira rodrigues gomes martins
araujo ribeiro carvalho almeida lopes soares fernandes vieira barbosa nascimento moreira cardoso teixeira melo mendes dias
freitas barros pinto correia castro monteiro machado reis nunes ramos andrade federal justica juiz juiza ministerio publico
estado uniao brasil amazonas para mato grosso rondonia acre maranhao bahia tocantins roraima amapa piaui goias manaus
belem santarem itaituba sinop porto velho rio branco altamira maraba labrea apui humaita boca acre novo progresso juizo
lei artigo art codigo penal civil processo sentenca autos reu reus autor parte partes area fazenda sitio lote gleba
floresta ibama mpf dpu agu incra icmbio funai prodes car sicar amazonia protege terra legal'''.split())
# sobrenomes muito comuns só são trocados dentro do nome completo, nunca sozinhos

def variantes(nome):
    nome = re.sub(r'\s+', ' ', nome).strip(' .,-')
    tk = [w for w in nome.split(' ') if w]
    v = {nome}
    sig = [w for w in tk if norm(w) not in ('de', 'da', 'do', 'das', 'dos', 'e')]
    if len(sig) >= 2:
        v.add(sig[0] + ' ' + sig[-1])
        v.add(' '.join(tk[:2]) if norm(tk[1]) not in ('de', 'da', 'do', 'das', 'dos') else ' '.join(tk[:3]))
        v.add(' '.join(sig[-2:]))
    if sig and len(sig[0]) >= 4 and norm(sig[0]) not in PALAVRA_COMUM and nomeish(sig[0]):
        v.add(sig[0])
    return [x for x in v if len(x) >= 4 and (len(x.split()) > 1 or nomeish(x))]

CAP, LOW = collections.Counter(), collections.Counter()
LIGA = {'de', 'da', 'do', 'das', 'dos', 'e', 'di', 'del', 'van', 'von'}
def estatistica(textos):
    for t in textos:
        for m in re.finditer(r'[A-Za-zÀ-ÿ]{2,}', t):
            w = m.group(0)
            if w.isupper(): continue
            ant = t[max(0, m.start() - 3):m.start()]
            if w[0].isupper():
                if re.search(r'[.!?:\n]\s*$', ant) or m.start() == 0: continue
                CAP[norm(w)] += 1
            elif w.islower():
                LOW[norm(w)] += 1
def nomeish(w):
    n = norm(w)
    if n in LIGA: return True
    if n in PALAVRA_COMUM and n not in ('silva', 'costa', 'santos', 'souza', 'sousa', 'oliveira', 'pereira', 'alves', 'lima', 'ferreira', 'rodrigues', 'gomes', 'martins', 'araujo', 'ribeiro', 'carvalho', 'almeida', 'lopes', 'soares', 'fernandes', 'vieira', 'barbosa', 'nascimento', 'moreira', 'cardoso', 'teixeira', 'melo', 'mendes', 'dias', 'freitas', 'barros', 'pinto', 'correia', 'castro', 'monteiro', 'machado', 'reis', 'nunes', 'ramos', 'andrade', 'rocha', 'rosa', 'cruz'): return False
    return LOW[n] <= max(2, 0.05 * CAP[n])
AUTORIDADE = re.compile(r'(Min\.|Ministr[oa]|MINISTR[OA]|Desembargador[a]?|DESEMBARGADOR[A]?|Relator[a]?|RELATOR[A]?|Rel\.|Ju[íi]z[a]?|JU[ÍI]Z[A]?|Procurador[a]?|Promotor[a]?)\s*(?:Federal|FEDERAL|Convocad[oa]|Substitut[oa])?\s*(?:Relator[a]?|RELATOR[A]?)?\s*:?\s*$')
def aceita_pessoa(s, texto):
    tk = s.split()
    sig = [w for w in tk if norm(w) not in LIGA]
    if len(sig) < 2: return False
    if not all(nomeish(w) for w in sig): return False
    if not all(w[0].isupper() for w in sig): return False
    for m in re.finditer(re.escape(s), texto):
        if AUTORIDADE.search(texto[max(0, m.start() - 45):m.start()]): return False
    return True

def padrao(nome):
    partes = [re.escape(sa(w)) for w in nome.split(' ')]
    return r'(?<![\wÀ-ÿ])' + r'[\s\n]+'.join(partes) + r'(?![\wÀ-ÿ])'

def mapa_texto_sa(t):
    """devolve versão sem acento de mesmo comprimento, para casar nomes com ou sem acento"""
    return ''.join(sa(c) if len(sa(c)) == 1 else c for c in t)

PADROES_FIXOS = [
    (re.compile(r'\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b'), '[CPF]'),
    (re.compile(r'\bRG\s*(n[º°o.]*\s*)?[\d.\-/xX]{5,}(\s*[-/]?\s*[A-Z]{2,6}(/[A-Z]{2})?)?'), 'RG [omitido]'),
    (re.compile(r'\bOAB\s*/?\s*[A-Z]{2}\s*(n[º°o.]*\s*)?[\d.]+[A-Z]?\b'), 'OAB [omitido]'),
    (re.compile(r'\b[A-Z]{2}\s?\d{4,6}[A-Z]?\b(?=\s*$)', re.M), ''),
    (re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+'), '[e-mail]'),
    (re.compile(r'\(?\b\d{2}\)?\s?9?\d{4}-\d{4}\b'), '[telefone]'),
    (re.compile(r'\b[A-Z]{3}-?\d[A-Z0-9]\d{2}\b'), '[placa]'),
]
RESID = re.compile(r'(residente e domiciliad[oa]|resid[êe]ncia|domiciliad[oa]|endere[çc]o)( (?:na|no|em|à|ao)\b)[^.;\n]{5,140}', re.I)
GATILHO = re.compile(r'(?:em face de|contra|r[ée]us?|acusad[oa]s?|denunciad[oa]s?|requerid[oa]s?|executad[oa]s?|testemunhas?|informantes?|v[íi]timas?|interrogad[oa]|propriet[áa]ri[oa]|posseir[oa]|s[óo]ci[oa]|advogad[oa]|defensor[a]?|senhora?|sr\.|sra\.|d\. ?)\s*,?\s*((?:[A-ZÀ-Ý][a-zà-ÿ]+|[A-ZÀ-Ý]{2,})(?:\s+(?:de|da|do|dos|das|e|[A-ZÀ-Ý][a-zà-ÿ]+|[A-ZÀ-Ý]{2,})){1,6})')
NAO_PESSOA = re.compile(r'minist|federal|ibama|icmbio|incra|funai|uniao|estado|municipio|justica|tribunal|juizo|policia|instituto|secretaria|fazenda|sitio|gleba|lote|rio |igarape|parque|reserva|floresta|terra indigena|projeto|operacao|programa|lei |codigo|sistema|amazonia|vara|secao|subsecao|procuradoria|defensoria|advocacia|conselho|cpf|cnpj|art\.|artigo|prodes|deter|ltda|s/a|vossa|excelencia|douto|egregio|colendo|superior|supremo|recurso|apela|agravo|sumula|tema|resp|stj|stf|trf|mandado|acao|sentenca|decisao|despacho|relatorio|fundamenta|dispositivo|ementa|parecer|laudo|auto |termo|embargo|multa|area|hectare|cadastro|car\b|sicar|sigef|incra|bioma|cerrado|pantanal|caatinga|mata', re.I)

def anonimiza(texto, partes):
    rotulos, cont = {}, collections.Counter()
    nomes = []
    for nome, papel in partes:
        if INST.search(nome): continue
        p = PAPEL.get(papel.split()[0].upper().replace('É', 'E') if papel else '', None) or PAPEL.get(papel.upper(), 'PARTE')
        if EMPRESA.search(nome): p = 'EMPRESA'
        nomes.append((nome, p))
    # pessoas achadas pelo modelo de linguagem e pelos gatilhos
    achados = set()
    doc = nlp(texto[:1_500_000])
    for e in doc.ents:
        if e.label_ == 'PER':
            s = re.sub(r'\s+', ' ', e.text).strip(' .,;:-')
            if not NAO_PESSOA.search(norm(s)) and not re.search(r'\d', s) and aceita_pessoa(s, texto): achados.add(s)
    for m in GATILHO.finditer(texto):
        s = re.sub(r'\s+', ' ', m.group(1)).strip()
        s = re.sub(r'\s+(?:de|da|do|dos|das|e)$', '', s)
        if not NAO_PESSOA.search(norm(s)) and aceita_pessoa(s, texto): achados.add(s)
    conhecidos = {norm(n) for n, _ in nomes}
    for s in sorted(achados, key=len, reverse=True):
        if norm(s) in conhecidos: continue
        # é parte de um nome já conhecido?
        if any(norm(s) in k for k in conhecidos): continue
        nomes.append((s, 'PESSOA')); conhecidos.add(norm(s))
    # rótulo por nome completo
    subs = []
    for nome, p in nomes:
        cont[p] += 1
        rot = f'[{p} {cont[p]}]' if p not in ('ADVOGADO', 'REPRESENTANTE') else f'[{p}]'
        for v in variantes(nome):
            subs.append((v, rot))
    subs.sort(key=lambda x: len(x[0]), reverse=True)
    tsa = mapa_texto_sa(texto)
    marcas = []
    ocup = [False] * len(texto)
    for v, rot in subs:
        for m in re.finditer(padrao(v), tsa, flags=re.I):
            a, b = m.span()
            if any(ocup[a:b]): continue
            for k in range(a, b): ocup[k] = True
            marcas.append((a, b, rot))
    marcas.sort()
    out, pos = [], 0
    for a, b, rot in marcas:
        out.append(texto[pos:a]); out.append(rot); pos = b
    out.append(texto[pos:])
    t = ''.join(out)
    # sobrenomes que ficaram colados ao marcador, antes ou depois
    ROT = r'\[(?:RÉU|AUTOR|PESSOA|EMPRESA|PARTE|TERCEIRO|VÍTIMA|TESTEMUNHA|PERITO)(?: \d+)?\]'
    def cauda(m):
        resto = m.group(2)
        tks = re.findall(r'\s+(?:(?:de|da|do|dos|das|e|DE|DA|DO|DOS|DAS|E)\s+)?[A-ZÀ-Ý][\wÀ-ÿ]+', resto)
        keep = ''
        for tk in tks:
            w = tk.split()[-1]
            if nomeish(w) and norm(w) not in ('ibama', 'mpf', 'cpf', 'incra', 'icmbio', 'uniao', 'estado', 'reu', 'parte'):
                keep += tk
            else:
                break
        return m.group(1) + resto[len(keep):]
    for _ in range(2):
        t = re.sub(r'(' + ROT + r')((?:\s+(?:(?:de|da|do|dos|das|e|DE|DA|DO|DOS|DAS|E)\s+)?[A-ZÀ-Ý][\wÀ-ÿ]+){1,4})', cauda, t)
    for rx, rep in PADROES_FIXOS: t = rx.sub(rep, t)
    t = RESID.sub(lambda m: m.group(1) + m.group(2) + ' [endereço omitido]', t)
    t = re.sub(r'(\[(?:[A-ZÉÍ]+ \d+|ADVOGADO|REPRESENTANTE)\])(\s+\1)+', r'\1', t)
    return t, len(nomes)

def assinatura(t):
    # bloco final: nome do juiz antes do cargo
    t = re.sub(r'\n\n[^\n]{3,80}\n\n(Ju[íi]za?\s+Federal[^\n]*)', r'\n\n[ASSINATURA]\n\n\1', t)
    t = re.sub(r'\(assinad[oa] (?:digitalmente|eletronicamente)\)[^\n]*', '(assinado eletronicamente)', t)
    return t

# ---------------- metadados ----------------
UF_COD = {'30': 'AC', '31': 'AP', '32': 'AM', '33': 'BA', '34': 'DF', '35': 'GO', '36': 'MT', '37': 'MA', '38': 'MG', '39': 'PA', '40': 'PI', '41': 'RO', '42': 'RR', '43': 'TO'}
CAPITAL = {'AC': 'Rio Branco', 'AP': 'Macapá', 'AM': 'Manaus', 'BA': 'Salvador', 'DF': 'Brasília', 'GO': 'Goiânia', 'MT': 'Cuiabá', 'MA': 'São Luís', 'MG': 'Belo Horizonte', 'PA': 'Belém', 'PI': 'Teresina', 'RO': 'Porto Velho', 'RR': 'Boa Vista', 'TO': 'Palmas'}
UF_NOME = {'AC': 'Acre', 'AP': 'Amapá', 'AM': 'Amazonas', 'BA': 'Bahia', 'DF': 'Distrito Federal', 'GO': 'Goiás', 'MT': 'Mato Grosso', 'MA': 'Maranhão', 'MG': 'Minas Gerais', 'PA': 'Pará', 'PI': 'Piauí', 'RO': 'Rondônia', 'RR': 'Roraima', 'TO': 'Tocantins'}
SUBSECAO = {('39', '02'): 'Santarém', ('39', '08'): 'Itaituba', ('39', '05'): 'Redenção', ('39', '03'): 'Altamira', ('39', '01'): 'Marabá', ('39', '07'): 'Tucuruí', ('39', '04'): 'Castanhal', ('39', '06'): 'Paragominas', ('36', '05'): 'Barra do Garças', ('36', '03'): 'Sinop', ('36', '04'): 'Diamantino', ('36', '01'): 'Cáceres', ('41', '01'): 'Ji-Paraná', ('30', '01'): 'Cruzeiro do Sul', ('33', '01'): 'Ilhéus', ('37', '02'): 'Caxias', ('32', '01'): 'Tabatinga'}

def fmt_num(n):
    d = re.sub(r'\D', '', n or '')
    if len(d) == 20: return f'{d[:7]}-{d[7:9]}.{d[9:13]}.{d[13]}.{d[14:16]}.{d[16:]}'
    return n or ''

def local_juizo(numero, orgao):
    d = re.sub(r'\D', '', numero)
    uf, sede = '', ''
    if len(d) == 20:
        uf = UF_COD.get(d[16:18], ''); sub = d[18:20]
        sede = CAPITAL.get(uf, '') if sub == '00' else SUBSECAO.get((d[16:18], sub), '')
    m = re.search(r'SSJ de ([^-]+?)\s*-\s*([A-Z]{2})', orgao or '')
    if m: sede, uf = m.group(1).strip(), m.group(2)
    m = re.search(r'\bSJ([A-Z]{2})\b', orgao or '')
    if m and not sede: uf = m.group(1); sede = CAPITAL.get(uf, '')
    return uf, sede

MUNI = re.compile(r'[Mm]unic[íi]pio d[eoa] ([A-ZÀ-Ý][\wÀ-ÿ\'’]+(?:[ -](?:d[eoa]s?|[A-ZÀ-Ý][\wÀ-ÿ\'’]+))*)(?:\s*[/-]\s*([A-Z]{2})\b)?')
def municipios(t):
    c = collections.Counter()
    for m in MUNI.finditer(t):
        nome = re.sub(r'(?:[ -](?:d[eoa]s?))+$', '', m.group(1).strip())
        if len(nome) < 3 or nome.lower() in ('origem', 'domicílio'): continue
        c[(nome, m.group(2) or '')] += 1
    agreg = collections.Counter()
    for (n, u), k in c.items(): agreg[n] += k
    return [n for n, _ in agreg.most_common(3)]

def classe_de(r, t):
    c = re.sub(r'\s*\(\d+\)\s*$', '', (r.get('classe') or '')).strip()
    if not c or c == 'undefined':
        m = re.search(r'CLASSE:\s*([^\n(]+)', t)
        c = m.group(1).strip() if m else ''
    n = norm(c + ' ' + r['arquivo'] + ' ' + t[:3000])
    if not c:
        tt = norm(t)
        pen = len(re.findall(r'denuncia|acusad|pena privativa|codigo penal|codigo de processo penal|absolv|condeno|dosimetria|9\.?605/98.{0,20}art|tipicidade', tt))
        civ = len(re.findall(r'acao civil publica|indenizac|dano(s)? mora(l|is) coletivo|codigo de processo civil|cpc|obrigacao de fazer|julgo (?:im)?procedente o pedido', tt))
        if pen > civ: return 'Ação penal'
        if civ and re.search(r'acao civil publica|acp', n): return 'Ação civil pública'
    if 'acao civil publica' in norm(c) or (not c and re.search(r'acao civil publica|\bacp\b', n)): return 'Ação civil pública'
    if 'penal' in norm(c) or 'crimes ambientais' in norm(c) or (not c and re.search(r'denuncia|acao penal|\bcriminal\b|\breu\b.*\bcondeno\b', n)): return 'Ação penal'
    if 'mandado de seguranca' in norm(c): return 'Mandado de segurança'
    if 'execucao fiscal' in norm(c) or 'embargos a execucao' in norm(c): return 'Execução fiscal e embargos'
    if 'cumprimento' in norm(c): return 'Cumprimento de sentença'
    if 'improbidade' in norm(c): return 'Improbidade administrativa'
    if 'popular' in norm(c): return 'Ação popular'
    if 'procedimento comum' in norm(c) or (not c and re.search(r'anulat|auto de infracao', n)): return 'Procedimento comum (anulatória e outras)'
    if c: return c.capitalize()
    return 'Ação civil pública' if 'ibama' in n or 'ministerio publico' in n else 'Outra classe'

def dispositivo(t):
    n = norm(t)
    pos = -1
    for rx in [r'\n(?:[ivx]+|\d+)?\s*[-–.)]?\s*dispositivo\b', r'(?:ante o exposto|diante do exposto|pelo exposto|isso posto|isto posto|em face do exposto|diante disso|por todo o exposto|ante todo o exposto|pelos fundamentos expostos|diante do quadro)']:
        ms = list(re.finditer(rx, n))
        if ms: pos = ms[-1].start(); break
    if pos < 0 or pos < len(n) * 0.35: pos = int(len(n) * 0.7)
    return n[pos:]

def resultado(t, classe, tipo):
    d = dispositivo(t)
    if tipo == 'Despacho': return 'Despacho'
    if tipo == 'Decisão':
        if re.search(r'saneamento|saneador|fixo como pontos? controvertid|questoes de fato', norm(t)): return 'Decisão de saneamento'
        if re.search(r'converto o julgamento em diligencia', norm(t)): return 'Conversão em diligência'
        if re.search(r'\bindefiro\b', d) and not re.search(r'\bdefiro\b', d): return 'Decisão: indeferimento'
        if re.search(r'\bdefiro\b|\bconcedo\b', d): return 'Decisão: deferimento'
        return 'Decisão interlocutória'
    if re.search(r'homolog\w+ (?:o |por sentenca )?(?:o )?acordo|homologo o termo|homolog\w+ .{0,40}transacao', d): return 'Homologação de acordo'
    if re.search(r'homolog\w+ .{0,30}desistencia', d): return 'Extinção por desistência'
    if classe == 'Ação penal':
        parc = re.search(r'parcialmente procedente|procedentes?,? em parte|procedentes? parcialmente', d)
        imp = re.search(r'improcedente (?:a|o) (?:pretensao|denuncia|pedido)', d)
        proc = re.search(r'(?<!im)(?<!parcialmente )procedente (?:a|o) (?:pretensao|denuncia|pedido)', d)
        cond = re.search(r'\bcondeno\b(?! (?:o reu |os reus |a re |as res )?(?:ao pagamento d[ae]s? custas|em custas|nas custas))|para condenar|\bcondenar\b', d)
        absv = re.search(r'\babsolvo\b|\babsolver\b', d)
        ext = re.search(r'extint\w+ a punibilidade|extincao da punibilidade|declar\w+ extinta', d)
        pres = 'prescri' in d
        if parc or (cond and (absv or ext) and not imp): return 'Condenação parcial'
        if proc or (cond and not imp): return 'Condenação'
        if (imp or absv) and ext: return 'Absolvição e extinção da punibilidade'
        if imp or absv: return 'Absolvição'
        if ext: return 'Extinção da punibilidade (prescrição)' if pres else 'Extinção da punibilidade'
    if re.search(r'parcialmente procedente|procedentes?,? em parte|parcial procedencia|parcialmente os pedidos|procedentes? parcialmente', d): return 'Procedência parcial'
    if re.search(r'julgo improcedente|improcedentes? os pedidos|julgo improcedentes', d): return 'Improcedência'
    if re.search(r'julgo procedente|procedentes? os pedidos|julgo procedentes|acolho (?:integralmente )?os pedidos', d): return 'Procedência'
    if re.search(r'sem resolucao d[oe] merito|sem julgamento d[oe] merito|art\.? 485|indefiro a (?:peticao )?inicial', d): return 'Extinção sem resolução do mérito'
    if re.search(r'prescri', d) and re.search(r'extin', d): return 'Extinção pela prescrição'
    if re.search(r'conced\w+ (?:a|em parte a) seguranca', d): return 'Segurança concedida'
    if re.search(r'deneg\w+ a seguranca', d): return 'Segurança denegada'
    if re.search(r'acolho os embargos|embargos .{0,30}(?:acolhidos|providos)', d): return 'Embargos acolhidos'
    if re.search(r'rejeito os embargos|embargos .{0,30}rejeitados', d): return 'Embargos rejeitados'
    return 'Outro resultado'

TEMAS = [
 ('presc_penal', 'Prescrição e extinção da punibilidade', 'p', r'prescri|extincao da punibilidade'),
 ('edital366', 'Citação por edital e art. 366 do CPP', 'p', r'\b366\b|citacao por edital|reu revel'),
 ('insignif', 'Insignificância e tipicidade nos crimes ambientais', 'p', r'insignificancia|atipic'),
 ('pj', 'Responsabilidade penal da pessoa jurídica', 'p', r'pessoa(s)? juridica(s)?'),
 ('comp_penal', 'Competência da Justiça Federal em crime ambiental', 'p', r'competencia da justica federal|interesse da uniao|incompetencia'),
 ('garimpo', 'Garimpo, mineração e usurpação de bem da União', 'a', r'garimp|mineracao|minerari|usurpacao|8\.?176|\blavra\b|\bouro\b|mercurio|cassiterita'),
 ('indigena', 'Povos indígenas e comunidades tradicionais', 'a', r'indigena|funai|yanomami|quilombol|comunidades? tradiciona'),
 ('cumprimento', 'Cumprimento de sentença, obrigação de fazer e astreintes', 'c', r'obrigacao de fazer|cumprimento de sentenca|astreinte|multa diaria|\bprad\b|recuperacao da area|recomposicao'),
 ('prova', 'Perícia, prova e inversão do ônus', 'c', r'pericia|prova pericial|onus da prova|inversao do onus|imagens? de satelite|prodes|\bdeter\b'),
 ('dano', 'Dano ambiental e responsabilidade civil', 'c', r'danos? ambienta(l|is)|responsabilidade (civil|objetiva)|risco integral|propter rem|poluidor'),
 ('presc_civel', 'Prescrição da reparação e da multa ambiental', 'c', r'prescri|imprescritib'),
 ('desmat', 'Desmatamento, flora e madeira', 'a', r'desmat|madeira|supressao de vegetacao|\bflora\b|queimada|vegetacao nativa|corte raso'),
 ('app', 'Área de preservação permanente e reserva legal', 'a', r'preservacao permanente|reserva legal|codigo florestal|12\.?651'),
 ('multa', 'Auto de infração, multa e execução fiscal ambiental', 'c', r'autos? de infracao|multa administrativa|multa ambiental|execucao fiscal|6\.?514|termo de embargo|area embargada'),
 ('uc', 'Unidades de conservação e desapropriação', 'a', r'unidades? de conservacao|parque nacional|estacao ecologica|reserva extrativista|floresta nacional|\bresex\b|\bflona\b|\bapa\b|area de protecao ambiental'),
 ('licenc', 'Licenciamento e competência administrativa', 'c', r'licenciamento|licenca ambiental|licenca de (operacao|instalacao|previa)|estudo de impacto|eia/rima'),
 ('fauna', 'Fauna e pesca', 'a', r'\bfauna\b|\bpesca|pescado|anima(l|is) silvestre|passaro|quelonio|tartaruga'),
 ('acp', 'Ação civil pública e dano moral coletivo', 'c', r'danos? mora(l|is) coletivos?'),
]
RXT = [(i, n, r, re.compile(x)) for i, n, r, x in TEMAS]
def temas_de(t, ramo):
    n = norm(t)
    sc = []
    for i, nome, rm, rx in RXT:
        if rm != 'a' and rm != ramo: continue
        k = len(rx.findall(n))
        if k >= 3: sc.append((k, i))
    sc.sort(reverse=True)
    out = [i for _, i in sc[:4]]
    return out or ['geral']

PONTOS = [
 ('Projeto Amazônia Protege', r'amazonia protege'), ('Imagens de satélite (PRODES/DETER)', r'imagens? de satelite|prodes|\bdeter\b'),
 ('Revelia', r'\brevelia\b|\brevel\b'), ('Citação por edital', r'citacao por edital|citad[oa]s? por edital'), ('Inversão do ônus da prova', r'inversao do onus'),
 ('Obrigação propter rem', r'propter rem'), ('Responsabilidade objetiva e risco integral', r'risco integral|responsabilidade objetiva'),
 ('Dano moral coletivo', r'danos? mora(l|is) coletivos?'), ('Dano interino ou intercorrente', r'dano(s)? (interino|intercorrente|intermediario)|lucros? cessantes ambienta'),
 ('Recuperação da área e PRAD', r'\bprad\b|recuperacao da area|plano de recuperacao'), ('Cadastro Ambiental Rural (CAR)', r'cadastro ambiental rural|\bcar\b|sicar'),
 ('Terra pública e Terra Legal', r'terra legal|terras? publicas?|gleba publica|sigef'), ('Embargo da área', r'termo de embargo|area embargada|embargo da area'),
 ('Prescrição', r'prescri'), ('Ilegitimidade passiva', r'ilegitimidade passiva'), ('Nexo causal', r'nexo (de )?causal'),
 ('Valor por hectare (Nota Técnica IBAMA)', r'nota tecnica.{0,40}ibama|valor por hectare|por hectare'),
 ('Suspensão condicional e acordo (ANPP, transação)', r'acordo de nao persecucao|\banpp\b|transacao penal|suspensao condicional do processo'),
 ('Dosimetria da pena', r'dosimetria|pena-base|circunstancias judiciais'), ('Perdimento de bens', r'perdimento'),
 ('Princípio da insignificância', r'insignificancia'), ('Crime de usurpação (Lei 8.176/91)', r'8\.?176'), ('Receptação', r'receptacao'),
 ('Art. 38 a 50-A da Lei 9.605 (flora)', r'\bart(igo)?s?\.? ?(38|39|40|41|46|48|50)(-a)?,? (?:da|caput)'), ('Art. 29 a 37 da Lei 9.605 (fauna)', r'\bart(igo)?s?\.? ?(29|32|34)\b'),
 ('Art. 55 da Lei 9.605 (lavra)', r'\bart(igo)?\.? ?55\b'), ('Art. 60 da Lei 9.605 (atividade sem licença)', r'\bart(igo)?\.? ?60\b'),
 ('Tutela de urgência na sentença', r'tutela (de urgencia|antecipada|provisoria)'), ('Indisponibilidade de bens', r'indisponibilidade'),
 ('Nulidade do auto de infração', r'nulidade do (auto|processo administrativo|procedimento administrativo)'),
]
PONTOS = [(n, re.compile(x)) for n, x in PONTOS]
def pontos_de(t):
    n = norm(t)
    sc = sorted(((len(rx.findall(n)), nome) for nome, rx in PONTOS), reverse=True)
    return [nome for k, nome in sc if k >= 3][:8]

def data_de(r, t):
    if r.get('data'): return r['data']
    m = re.search(r'(\d{1,2}) de (janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro) de (20\d\d)', t[-3000:])
    if m:
        mes = ['janeiro', 'fevereiro', 'marco', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'].index(norm(m.group(2))) + 1
        return f'{int(m.group(1)):02d}/{mes:02d}/{m.group(3)}'
    return ''

def resumo_de(t):
    for p in t.split('\n\n'):
        q = p.strip()
        if re.match(r'(Trata-se|Cuida-se|Cuidam os autos|Versam os autos|O Minist[ée]rio P[úu]blico Federal|O MINIST[ÉE]RIO P[ÚU]BLICO FEDERAL|O Instituto|Tratam os autos|Vistos|Relatório)', q) and len(q) > 120:
            return q[:520] + (' [...]' if len(q) > 520 else '')
    pars = [p for p in t.split('\n\n') if len(p) > 200]
    return (pars[0][:520] + ' [...]') if pars else t[:400]

# ---------------- execução ----------------
VOC = collections.Counter()
for r in R:
    if r.get('erro'): continue
    for w in re.findall(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)*", open(f"bruto/{r['id']}.txt", encoding='utf-8').read()):
        VOC[w.lower()] += 1
cands = []
for r in R:
    if r.get('erro') or ADMIN.search(r['arquivo']): continue
    bruto = open(f"bruto/{r['id']}.txt", encoding='utf-8').read()
    if len(bruto.strip()) < 800: continue
    pje = 'Documento id ' in bruto[:20000]
    tipo, letra = tipo_de(r, bruto)
    num = fmt_num(r.get('numero') or '')
    if not num:
        m = re.search(r'(\d{7}-?\d{2}\.?\d{4}\.?4\.?01\.?\d{4})', r['arquivo']) or re.search(r'(\d{20})', r['arquivo'])
        if m: num = fmt_num(m.group(1))
    if not num or len(re.sub(r'\D', '', num)) != 20:
        m = re.search(r'(\d{7}-\d{2}\.\d{4}\.4\.01\.\d{4})', bruto[:4000])
        if m: num = m.group(1)
    txt = limpa(bruto, pje)
    nt = norm(txt)
    if len(txt) < 2500 and not re.search(r'julgo|homologo|extingo|condeno|absolvo|defiro|indefiro|determino|intime', nt): continue
    if len(set(re.findall(r'\d{7}-\d{2}\.\d{4}\.4\.01\.\d{4}', txt))) >= 5 and len(txt) < 8000: continue
    cands.append({'r': r, 'tipo': tipo, 'letra': letra, 'num': num, 'txt': txt, 'pje': pje, 'bruto': bruto})

def sh(t):
    w = re.findall(r'\w{4,}', norm(t))
    return set(' '.join(w[i:i + 6]) for i in range(0, max(0, len(w) - 6), 3))

grupos = collections.defaultdict(list)
for c in cands: grupos[(c['num'] or c['r']['id'], c['tipo'])].append(c)
fica = []
for k, g in grupos.items():
    g.sort(key=lambda c: (not c['pje'], c['r'].get('ocr', False), -len(c['txt'])))
    sel = []
    for c in g:
        s = sh(c['txt'])
        if any(len(s & x['_sh']) / max(1, min(len(s), len(x['_sh']))) > 0.5 for x in sel): continue
        c['_sh'] = s; sel.append(c)
    fica += sel
print('candidatos', len(cands), 'depois da deduplicação', len(fica))
estatistica(c['txt'] for c in cands)

ordem = {'Sentença': 0, 'Decisão': 1, 'Despacho': 2}
fica.sort(key=lambda c: (ordem[c['tipo']], c['num']))
regs = []
for k, c in enumerate(fica, 1):
    r, txt = c['r'], c['txt']
    classe = classe_de(r, c['bruto'])
    ramo = 'p' if classe == 'Ação penal' else 'c'
    orgao = (r.get('orgao') or '').strip()
    if not orgao or orgao == 'undefined':
        m = re.search(r'rg[ãa]o julgador:\s*([^\n]+)', c['bruto'])
        orgao = m.group(1).strip() if m else ''
    if not orgao:
        m = re.search(r'(\d+ª Vara Federal[^\n]{3,80}|Vara Federal C[íi]vel e Criminal da SSJ de [^\n]{3,40}|Vara (?:Federal )?[ÚU]nica[^\n]{0,60})', c['bruto'][:6000])
        orgao = m.group(1).strip() if m else ''
    uf, sede = local_juizo(c['num'], orgao)
    if not uf:
        m = re.search(r'Se[çc][ãa]o Judici[áa]ria d[eoa] (\w[\w ]+)', c['bruto'][:5000])
        if m:
            for s, nm in UF_NOME.items():
                if norm(nm) == norm(m.group(1).strip()): uf = s; sede = CAPITAL[s]
    partes = r.get('partes') or []
    # partes do cabeçalho: refaz com linhas quebradas
    cab = c['bruto'][:c['bruto'].find('Documentos\n')] if 'Documentos\n' in c['bruto'][:8000] else ''
    if cab:
        cab2 = re.sub(r'\n(?=[A-ZÀ-Ý ]*\((?:REU|RÉU|AUTOR|ADVOGADO|TERCEIRO|ASSISTENTE|DENUNCIADO|INVESTIGADO|EXECUTADO|INTERESSADO|REQUERIDO|VITIMA|VÍTIMA|FISCAL))', ' ', cab)
        partes = [[a.strip(), b] for a, b in re.findall(r'^([A-ZÀ-Ý][^\n()]{3,}?)\s*\(([A-ZÀ-Ýa-z ]+)\)\s*$', cab2, re.M)]
    for m in re.finditer(r'POLO (?:ATIVO|PASSIVO):\s*([^\n]+?)(?: e outros)?\s*$', c['bruto'][:12000], re.M):
        nm = m.group(1).strip()
        if nm and not INST.search(nm): partes.append([nm, 'REU' if 'PASSIVO' in m.group(0) else 'AUTOR'])
    for m in re.finditer(r'REPRESENTANTES? POLO \w+:\s*([^\n]+)', c['bruto'][:12000]):
        for nm in re.split(r',\s*|\s+e\s+', m.group(1)):
            nm = re.sub(r'\s*-\s*[A-Z]{2}\d+.*$', '', nm).strip()
            if len(nm) > 5: partes.append([nm, 'ADVOGADO'])
    # tira o cabeçalho de partes do texto (capa do PJe e linhas de polo)
    if False: txt = re.sub(r'(?m)^(?:POLO ATIVO|POLO PASSIVO|REPRESENTANTES? POLO \w+|TERCEIROS? INTERESSADOS?|REPRESENTANTES? DO POLO \w+):[^\n]*(\n[^\n:]{0,80}(?:e outros)?)?$', '', txt)
    anon, nn = txt, 0
    if r.get('assinante'):
        anon = anon.rstrip() + '\n\nAssinado eletronicamente por: ' + r['assinante'] + ' - ' + (r.get('data') or '')
    data = data_de(r, c['bruto'])
    d8 = (data[6:10] + data[3:5] + data[0:2]) if len(data) == 10 else ''
    res = resultado(txt, classe, c['tipo'])
    tem = temas_de(txt, ramo)
    eq = EQ.get(c['num'], {})
    def val(x):
        x = str(x or '').strip()
        return '' if not x or 'NÃO ESPECIFICADO' in x.upper() or x.upper() in ('N/A', 'NA', '-') else x
    reg = {
        'id': f'JV-{k:03d}', 'origem': r['origem'], 'numero': c['num'], 'tipo': c['tipo'], 'tipo_letra': c['letra'],
        'classe': classe, 'ramo': ramo, 'orgao': orgao, 'uf': uf, 'uf_nome': UF_NOME.get(uf, ''), 'sede': sede,
        'municipios': municipios(txt), 'data': data, 'd8': d8, 'assuntos_pje': (r.get('assuntos') or '').strip(),
        'resultado': res, 'temas': tem, 'pontos': pontos_de(txt), 'resumo': resumo_de(anon),
        'hectares': val(eq.get('hectares_recomposicao')), 'dano_material': val(eq.get('valor_danos_materiais')),
        'dano_moral_coletivo': val(eq.get('valor_danos_morais_coletivos')), 'ocr': bool(r.get('ocr')), 'assinada_pje': c['pje'],
        'assinante': r.get('assinante', ''), 'chars': len(anon),
    }
    open(f"org/txt/{reg['id']}.txt", 'w', encoding='utf-8').write(anon)
    regs.append(reg)
    if k % 50 == 0: print(k)
json.dump(regs, open('org/registros.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('registros', len(regs))
print(collections.Counter(x['tipo'] for x in regs))
print(collections.Counter(x['classe'] for x in regs))
print(collections.Counter(x['resultado'] for x in regs))
print(collections.Counter(x['uf'] for x in regs))
