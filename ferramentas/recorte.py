# Recorte ampliado (ambiental e correlatas) do STJ e do TRF1. Saída: um .jsonl por tribunal/órgão, com o registro original.
import sys,os,re,json,glob,zipfile,unicodedata,ctypes,time
PROJ=os.path.expanduser("~/mnt/Justiça Verde + Sinergia/Jurisprudência Ambiental")
GAB=os.path.expanduser("~/mnt/Workspace/01_Trabalho/jurisprudencia_validada/STJ")
OUT=os.path.expanduser("~/work/b/out"); os.makedirs(OUT,exist_ok=True)
LOG=open(os.path.join(OUT,"_andamento.log"),"a")
def log(*a):
    LOG.write(time.strftime("%H:%M:%S ")+" ".join(str(x) for x in a)+"\n"); LOG.flush()
_T={}
for _c in range(0x80,0x250):
    _d=unicodedata.normalize('NFD',chr(_c))
    if len(_d)>1 and unicodedata.category(_d[1])=='Mn': _T[_c]=_d[0]
def norm(s): return (s or '').lower().translate(_T)
NUCLEO=re.compile(r"ambienta(l|is)|meio ambiente|desmat|ibama|icmbio|codigo florestal|preservacao permanente|unidade(s)? de conservacao|9\.?605|12\.?651|6\.?938|floresta|area de reserva legal|ecologic|usurpacao de (bem|materia|patrimonio)|8\.?176|\bfauna\b|\bflora\b|pesca |bioma|cerrado|pantanal|mata atlantica|caatinga|risco integral|poluidor|poluicao|recursos hidricos|agrotoxic|indigena|funai|yanomami|quilombol|comunidade(s)? tradiciona|garimp|\blavra\b|mercurio|barragem|residuos solidos|queimada|incendio florestal|area degradada|reflorest|vegetacao nativa|manguez|restinga|manancia|anima(l|is) silvestres?|pesca predatoria|periodo de defeso|madeira|carvao vegetal|motosserra|patrimonio genetico|zona costeira|aterro sanitario|lixao|derramamento de oleo|grilagem|gleba publica|reserva extrativista|parque nacional|estacao ecologica|area embargada|termo de embargo|estudo de impacto|eia.rima|licenca de (operacao|instalacao|previa)|amazoni")
LABORAL=re.compile(r"condicoes ambientais|riscos ambientais|agentes? (nocivos? |agressivos? )?ambientais|laudo (tecnico )?(pericial )?ambiental|meio ambiente d[eo] trabalho|ambiente d[eo] trabalho|ltcat|ppra|ruido|tempo especial|atividade especial|aposentadoria especial")
TRIB=re.compile(r"zona franca|suframa|sudam|\bicms\b|\bipi\b|cofins|\bpis\b|imposto de renda|irpj|csll")
SO_AMAZ=re.compile(r"amazoni")
PRE=re.compile(r"ambient|desmat|ibama|icmbio|florest|preserva|conserva|9\.?605|12\.?651|6\.?938|ecol|usurpa|8\.?176|fauna|flora|pesca|bioma|cerrado|pantanal|atl.ntica|caatinga|risco integral|polui|h.dric|agrot|ind.gena|funai|yanomami|quilombol|tradiciona|garimp|lavra|merc.rio|barragem|res.duos|queimada|inc.ndio|degradada|vegeta|mangue|restinga|mananc|silvestre|defeso|madeira|carv.o|motosserra|gen.tico|costeira|aterro|lix.o|.leo|grilagem|gleba|extrativista|parque nacional|embarg|impacto|rima|licen.a|amaz.n",re.I)
import ahocorasick
_ST="ambient|desmat|ibama|icmbio|florest|preservação permanente|preservacao permanente|unidade de conserva|unidades de conserva|9.605|9605|12.651|6.938|ecol|usurpa|8.176|fauna|flora|pesca|bioma|cerrado|pantanal|atlântica|atlantica|caatinga|risco integral|polui|hídric|hidric|agrot|indígena|indigena|funai|yanomami|quilombol|comunidades tradicionais|comunidade tradicional|populações tradicionais|garimp|lavra|mercúrio|mercurio|barragem|resíduos sólidos|residuos solidos|queimada|degradada|vegetação nativa|vegetacao nativa|mangue|restinga|mananc|silvestre|defeso|madeira|carvão|carvao|motosserra|genético|genetico|costeira|aterro sanit|lixão|lixao|óleo|grilagem|gleba|extrativista|parque nacional|área embargada|area embargada|termo de embargo|estudo de impacto|licença de|licenca de|amazôn|amazon|reserva legal"
AC=ahocorasick.Automaton()
for t in _ST.split('|'): AC.add_word(t,t)
AC.make_automaton()
def serve(ementa):
    if not ementa: return False
    for _ in AC.iter(ementa.lower()): break
    else: return False
    n=LABORAL.sub(' ',norm(ementa)); ms=set(m.group(0) for m in NUCLEO.finditer(n))
    if not ms: return False
    if all(SO_AMAZ.match(m) for m in ms) and TRIB.search(n): return False
    return True
def stj_arquivos():
    o=os.path.join(PROJ,"STJ_dados_abertos","originais")
    for d in sorted(os.listdir(o)):
        if not d.startswith('espelhos'): continue
        org=d.replace('espelhos-de-acordaos-','')
        for fn in sorted(os.listdir(os.path.join(o,d))):
            p=os.path.join(o,d,fn)
            if fn.endswith('.json'): yield org,fn,open(p,'rb').read()
            elif fn.endswith('.zip'):
                z=zipfile.ZipFile(p)
                for n in z.namelist():
                    if n.endswith('.json'): yield org,fn+'/'+n,z.read(n)
    for org,sub in (('quinta-turma','Turmas/quinta_turma'),('sexta-turma','Turmas/sexta_turma'),('terceira-secao','Secoes/terceira_secao')):
        for p in sorted(glob.glob(os.path.join(GAB,sub,'**','*.json'),recursive=True)):
            try: yield org,os.path.relpath(p,os.path.join(GAB,sub)).replace(os.sep,'/'),open(p,'rb').read()
            except Exception as e: log('ERRO leitura',p,e)
def stj():
    fs={}; tot={}; sel={}; vistos=set()
    for org,nome,data in stj_arquivos():
        try: recs=json.loads(data.decode('utf-8-sig'))
        except Exception as e: log('ERRO json',org,nome,e); continue
        if not isinstance(recs,list): continue
        tot[org]=tot.get(org,0)+len(recs)
        for r in recs:
            if not isinstance(r,dict) or not serve(r.get('ementa')): continue
            k=(org,r.get('id') or (r.get('numeroRegistro'),r.get('dataDecisao')))
            if k in vistos: continue
            vistos.add(k)
            if org not in fs: fs[org]=open(os.path.join(OUT,'STJ_'+org+'.jsonl'),'w',encoding='utf-8')
            fs[org].write(json.dumps({'_arquivo_origem':nome,'registro':r},ensure_ascii=False)+'\n'); sel[org]=sel.get(org,0)+1
        log('STJ',org,nome,tot[org],sel.get(org,0))
    for f in fs.values(): f.close()
    log('STJ FIM',json.dumps({'lidos':tot,'recorte':sel}))
def trf1(prefixo,saida):
    from libarchive import ffi
    parts=sorted(glob.glob(os.path.join(PROJ,prefixo+'.part*.rar'))); lib=ffi.libarchive
    a=ffi.read_new(); ffi.read_support_filter_all(a); ffi.read_support_format_all(a)
    arr=(ctypes.c_char_p*(len(parts)+1))(*[p.encode() for p in parts],None)
    lib.archive_read_open_filenames.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_char_p),ctypes.c_size_t]; lib.archive_read_open_filenames.restype=ctypes.c_int
    assert lib.archive_read_open_filenames(a,arr,1<<20)==0
    e=ffi.entry_new(); assert ffi.read_next_header2(a,e)==0
    buf=ctypes.create_string_buffer(8<<20); resto=b''; tot=0; sel=0; lidos=0
    out=open(os.path.join(OUT,saida),'w',encoding='utf-8'); TAGS=re.compile(r"<([A-Z0-9]+)>(.*?)</\1>",re.S); EM=re.compile(rb"<EMEN>(.*?)</EMEN>",re.S)
    def trata(rec):
        nonlocal tot,sel
        if b'<ID>' not in rec: return
        tot+=1; m=EM.search(rec)
        if not m: return
        em=m.group(1).decode('latin1')
        if not serve(em): return
        d={k:v.strip() for k,v in TAGS.findall(rec.decode('latin1'))}; d.pop('TXTO',None)
        out.write(json.dumps({'registro':d},ensure_ascii=False)+'\n'); sel+=1
    while True:
        n=ffi.read_data(a,buf,len(buf))
        if n<=0: break
        lidos+=n; dados=resto+buf.raw[:n]; ps=dados.split(b'<INCLUIR>'); resto=ps.pop()
        for rec in ps: trata(rec)
        if (lidos>>20)%256<8: log('TRF1',prefixo,lidos>>20,'MB',tot,sel)
    trata(resto); out.close(); log('TRF1 FIM',prefixo,json.dumps({'MB':lidos>>20,'lidos':tot,'recorte':sel,'retorno':int(n)}))

def extrai(prefixo,dest):
    from libarchive import ffi
    parts=sorted(glob.glob(os.path.join(PROJ,prefixo+'.part*.rar'))); lib=ffi.libarchive
    a=ffi.read_new(); ffi.read_support_filter_all(a); ffi.read_support_format_all(a)
    arr=(ctypes.c_char_p*(len(parts)+1))(*[p.encode() for p in parts],None)
    lib.archive_read_open_filenames.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_char_p),ctypes.c_size_t]; lib.archive_read_open_filenames.restype=ctypes.c_int
    assert lib.archive_read_open_filenames(a,arr,1<<20)==0
    e=ffi.entry_new(); assert ffi.read_next_header2(a,e)==0
    buf=ctypes.create_string_buffer(16<<20); t=0
    with open(dest,'wb') as f:
        while True:
            n=ffi.read_data(a,buf,len(buf))
            if n<=0: break
            f.write(buf.raw[:n]); t+=n
    print('extraido',t,'retorno',int(n))
def trf1_bruto(src,ini,fim,saida):
    TAGS=re.compile(r"<([A-Z0-9]+)>(.*?)</\1>",re.S); EM=re.compile(rb"<EMEN>(.*?)</EMEN>",re.S)
    tam=os.path.getsize(src); fim=min(fim,tam); tot=sel=0
    with open(src,'rb') as f, open(os.path.join(OUT,saida),'a',encoding='utf-8') as out:
        f.seek(ini); resto=b''; pos=ini; primeiro=(ini>0)
        while pos<fim or resto:
            dados=f.read(32<<20) if pos<tam else b''
            pos+=len(dados); bloco=resto+dados; ps=bloco.split(b'<INCLUIR>')
            if primeiro: ps=ps[1:]; primeiro=False   # registro cortado no início pertence à janela anterior
            if dados and pos<fim: resto=ps.pop()
            else:
                # janela terminou: completa o último registro lendo até o próximo <INCLUIR>
                ult=ps.pop() if ps else b''
                while pos<tam and b'<INCLUIR>' not in ult[1:]:
                    mais=f.read(1<<20)
                    if not mais: break
                    pos+=len(mais); ult+=mais
                ps.append(ult.split(b'<INCLUIR>')[0]); resto=b''
            for rec in ps:
                if b'<ID>' not in rec: continue
                tot+=1; m=EM.search(rec)
                if not m: continue
                if not serve(m.group(1).decode('latin1')): continue
                d={k:v.strip() for k,v in TAGS.findall(rec.decode('latin1'))}; d.pop('TXTO',None)
                out.write(json.dumps({'registro':d},ensure_ascii=False)+'\n'); sel+=1
            if not dados: break
    print('janela',ini,fim,'lidos',tot,'recorte',sel,'tam',tam)
def stj_orgs(orgs):
    fs={}; tot={}; sel={}; vistos=set()
    for org,nome,data in stj_arquivos():
        if org not in orgs: continue
        try: recs=json.loads(data.decode('utf-8-sig'))
        except Exception as e: print('ERRO json',org,nome,e); continue
        if not isinstance(recs,list): continue
        tot[org]=tot.get(org,0)+len(recs)
        for r in recs:
            if not isinstance(r,dict) or not serve(r.get('ementa')): continue
            k=(org,r.get('id') or (r.get('numeroRegistro'),r.get('dataDecisao')))
            if k in vistos: continue
            vistos.add(k)
            if org not in fs: fs[org]=open(os.path.join(OUT,'STJ_'+org+'.jsonl'),'w',encoding='utf-8')
            fs[org].write(json.dumps({'_arquivo_origem':nome,'registro':r},ensure_ascii=False)+'\n'); sel[org]=sel.get(org,0)+1
    for f in fs.values(): f.close()
    print('STJ',json.dumps({'lidos':tot,'recorte':sel}))
if __name__=='__main__':
    c=sys.argv[1]
    if c=='extrai': extrai(sys.argv[2],sys.argv[3])
    elif c=='trf1': trf1_bruto(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
    elif c=='stj': stj_orgs(set(sys.argv[2].split(',')))
