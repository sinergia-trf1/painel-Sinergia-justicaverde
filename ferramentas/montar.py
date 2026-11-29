# Monta os dados do Painel Sinergia a partir do recorte ambiental (STJ, dados abertos).
import json,re,os,sys,csv,io,unicodedata,datetime
rec=sys.argv[1]; orig=sys.argv[2]; out=sys.argv[3]; os.makedirs(out,exist_ok=True)
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if unicodedata.category(c)!='Mn')
PENAL={'quinta-turma','sexta-turma','terceira-secao'}
NOME={'primeira-secao':'Primeira Seção','primeira-turma':'Primeira Turma','segunda-turma':'Segunda Turma','quinta-turma':'Quinta Turma','sexta-turma':'Sexta Turma','terceira-secao':'Terceira Seção'}
# id, rotulo, ramo (p=penal, c=civel, a=ambos), regex
TEMAS=[
('presc_penal','Prescrição e extinção da punibilidade','p',r'prescri|extincao da punibilidade'),
('edital366','Citação por edital e art. 366 do CPP','p',r'\b366\b|citacao por edital|reu revel'),
('insignif','Insignificância e tipicidade nos crimes ambientais','p',r'insignificancia|atipic|tipicidade'),
('pj','Responsabilidade penal da pessoa jurídica','p',r'pessoa(s)? juridica(s)?'),
('comp_penal','Competência da Justiça Federal em crime ambiental','p',r'competencia|conflito'),
('garimpo','Garimpo, mineração e usurpação de bem da União','a',r'garimp|mineracao|usurpacao|8\.?176|lavra|\bouro\b'),
('cumprimento','Cumprimento de sentença, obrigação de fazer e astreintes','c',r'obrigacao de fazer|cumprimento de sentenca|astreinte|multa diaria|area degradada|recuperacao da area|reflorest|recomposicao'),
('prova','Perícia, prova e inversão do ônus','c',r'pericia|prova pericial|onus da prova|inversao do onus|imagens? de satelite'),
('dano','Dano ambiental e responsabilidade civil','c',r'dano(s)? ambienta(l|is)|responsabilidade (civil|objetiva)|risco integral|propter rem|poluidor'),
('presc_civel','Prescrição da reparação e da multa ambiental','c',r'prescri|imprescritib'),
('desmat','Desmatamento, flora e madeira','a',r'desmat|madeira|supressao de vegetacao|floresta|\bflora\b'),
('app','Área de preservação permanente e reserva legal','a',r'preservacao permanente|reserva legal|codigo florestal|12\.?651|4\.?771'),
('multa','Auto de infração, multa e execução fiscal ambiental','c',r'auto(s)? de infracao|multa administrativa|multa ambiental|execucao fiscal|6\.?514|embargo'),
('uc','Unidades de conservação e desapropriação','a',r'unidade(s)? de conservacao|parque nacional|estacao ecologica|desapropria'),
('licenc','Licenciamento e competência administrativa','c',r'licenciamento|licenca ambiental|140/2011|competencia'),
('indigena','Povos indígenas e comunidades tradicionais','a',r'indigena|quilombola|comunidade(s)? tradiciona'),
('fauna','Fauna e pesca','a',r'\bfauna\b|pesca|animais? silvestre'),
('acp','Ação civil pública e dano moral coletivo','c',r'acao civil publica|dano(s)? mora(l|is) coletivo|legitimidade'),
]
RX=[(i,r,re.compile(x)) for i,_,r,x in TEMAS]
# expressoes de direito previdenciario e do trabalho que usam a palavra ambiental sem tratar de meio ambiente
LABORAL=re.compile(r"condicoes ambientais|riscos ambientais|agentes? (nocivos? |agressivos? )?ambientais|laudo (tecnico )?(pericial )?ambiental|meio ambiente d[eo] trabalho|ambiente d[eo] trabalho|ltcat|ppra")
NUCLEO=re.compile(r"ambienta(l|is)|meio ambiente|desmat|ibama|icmbio|codigo florestal|preservacao permanente|unidade(s)? de conservacao|9\.?605|12\.?651|6\.?938|floresta|area de reserva legal|ecologic|usurpacao de (bem|materia|patrimonio)|8\.?176|\bfauna\b|\bflora\b|pesca |bioma|cerrado|pantanal|mata atlantica|caatinga|risco integral|poluidor|recursos hidricos|agrotoxic|terra(s)? indigena(s)?|quilombol|comunidade(s)? tradiciona|garimp|\blavra\b|barragem|residuos solidos|queimada|incendio florestal|area degradada|reflorest|vegetacao nativa|manguez|restinga|manancia|anima(l|is) silvestres?|fauna silvestre|pesca predatoria|periodo de defeso|madeira|carvao vegetal|patrimonio genetico|zona costeira|aterro sanitario|lixao|derramamento de oleo")
def dataiso(s):
    s=str(s or ''); return s if re.fullmatch(r'\d{8}',s) else ''
fora=[0]; cont={i:0 for i,_,_,_ in TEMAS}; total=0; pororg={}; anos={}
for org in NOME:
    p=os.path.join(rec,org+'.json')
    if not os.path.exists(p): continue
    saida=[]; vistos=set()
    for x in json.load(open(p,encoding='utf-8')):
        r=x['registro']; k=r.get('id') or (r.get('numeroRegistro'),r.get('dataDecisao'))
        if k in vistos: continue
        vistos.add(k)
        ne=norm(r.get('ementa'))
        if not NUCLEO.search(LABORAL.sub(' ',ne)): fora[0]+=1; continue
        ramo='p' if org in PENAL else 'c'
        th=[i for i,rm,rx in RX if (rm=='a' or rm==ramo) and rx.search(ne)]
        for i in th: cont[i]+=1
        dd=dataiso(r.get('dataDecisao')); anos[dd[:4]]=anos.get(dd[:4],0)+1
        saida.append({'i':str(r.get('id') or ''),'c':r.get('siglaClasse') or '','n':r.get('numeroProcesso') or '','r':r.get('numeroRegistro') or '','o':NOME[org],'m':r.get('ministroRelator') or '','d':dd,'p':r.get('dataPublicacao') or '','e':r.get('ementa') or '','t':r.get('teseJuridica') or '','tm':r.get('tema') or '','h':th,'a':x.get('_arquivo_origem','')})
    saida.sort(key=lambda z:z['d'],reverse=True)
    pororg[NOME[org]]=len(saida); total+=len(saida)
    open(os.path.join(out,'acordaos_'+org+'.js'),'w',encoding='utf-8').write('window.JV.acordaos.push.apply(window.JV.acordaos,'+json.dumps(saida,ensure_ascii=False)+');\n')
# repetitivos
tp=os.path.join(orig,'precedentes-qualificados'); cand=[f for f in os.listdir(tp) if f.endswith('Temas.csv') and not f.startswith('dicionario')]
cand.sort(key=lambda f:os.path.getsize(os.path.join(tp,f)),reverse=True)
t=open(os.path.join(tp,cand[0]),'rb').read().decode('utf-8-sig')
rd=list(csv.DictReader(io.StringIO(t)))
ra=re.compile(r'ambienta(l|is)|meio ambiente|desmat|ibama|florest|preservacao permanente|9\.?605|unidade(s)? de conservacao|reserva legal')
rep=[]
for r in rd:
    alvo=norm(' '.join([r.get('questaoSubmetidaAJulgamento',''),r.get('teseFirmada',''),r.get('Assuntos','')]))
    if ra.search(alvo):
        rep.append({k:(r.get(k) or '') for k in ['tipoPrecedente','numeroPrecedente','situacao','orgaoJulgador','dataJulgamento','dataPublicacaoAcordao','questaoSubmetidaAJulgamento','teseFirmada','Assuntos']})
open(os.path.join(out,'repetitivos.js'),'w',encoding='utf-8').write('window.JV.repetitivos='+json.dumps(rep,ensure_ascii=False)+';\n')
meta={'gerado':datetime.date.today().strftime('%d/%m/%Y'),'total':total,'porOrgao':pororg,'temas':[{'id':i,'nome':n,'ramo':r,'n':cont[i]} for i,n,r,_ in TEMAS],'anoMin':min(a for a in anos if a),'anoMax':max(anos),'repetitivos':len(rep),'arquivoTemas':cand[0]}
open(os.path.join(out,'meta.js'),'w',encoding='utf-8').write('window.JV={acordaos:[],meta:'+json.dumps(meta,ensure_ascii=False)+'};\n')
print('excluidos por expressao previdenciaria ou trabalhista:',fora[0]); print(meta['total'],meta['porOrgao'])
