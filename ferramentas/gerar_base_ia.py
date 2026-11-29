# Gera a base em texto estático (pasta ia/) para leitura por ferramentas de IA a partir do endereço público.
import json,os,re,sys,glob,shutil
BASE=sys.argv[1] if len(sys.argv)>1 else 'https://sinergia-trf1.github.io/painel-Sinergia-justicaverde/'
POR=40; MAXC=80000
def carrega(p,pref):
    s=open(p,encoding='utf-8').read().strip(); i=s.index(pref)+len(pref); s=s[i:]
    return s
meta=json.loads(re.search(r'meta:(\{.*\})\};',open('dados/meta.js',encoding='utf-8').read(),re.S).group(1))
ac=[]
for p in sorted(glob.glob('dados/acordaos_*.js')):
    s=open(p,encoding='utf-8').read().strip(); a=s.index(',[')+1; ac+=json.loads(s[a:s.rindex(']')+1])
ac.sort(key=lambda x:x['d'],reverse=True)
fnum=lambda n: re.sub(r'\B(?=(\d{3})+(?!\d))','.',n) if n.isdigit() else n
fdata=lambda d: f'{d[6:]}/{d[4:6]}/{d[:4]}' if len(d)==8 else ''
fpub=lambda p: re.sub(r'\s*DATA:\s*',' de ',re.sub(r'\s+',' ',p or '')).strip()
def fnome(m):
    t=' '.join(w.capitalize() for w in (m or '').lower().split()); return re.sub(r'\b(Da|De|Do|Dos|Das|E)\b',lambda x:x.group(0).lower(),t)
femen=lambda e: re.sub(r'\s{2,}',' ',re.sub(r'\s*\n\s*',' ',e or '')).strip()
cita=lambda a: f"({a['c']} n. {fnum(a['n'])}, Rel. Min. {fnome(a['m'])}, {a['o']}, julgado em {fdata(a['d'])}"+(f", {fpub(a['p'])}" if a['p'] else '')+".)"
link=lambda a: 'https://processo.stj.jus.br/processo/pesquisa/?num_registro='+a['r'] if a['r'] else ''
PEN={'Quinta Turma','Sexta Turma','Terceira Seção'}
shutil.rmtree('ia',ignore_errors=True); os.makedirs('ia/temas')
REGRAS="""REGRAS DE USO DESTA BASE POR FERRAMENTA DE INTELIGÊNCIA ARTIFICIAL
1. Base fechada. Cite apenas julgados que constem dos arquivos desta base. Não cite julgado, súmula ou tema de memória ou de outra fonte.
2. Transcrição literal. O trecho da ementa é copiado caractere a caractere, entre aspas, sem correção e sem resumo. Supressão no meio do trecho é marcada com [...].
3. Citação. Depois de cada transcrição, reproduza entre parênteses a linha CITAÇÃO do julgado, exatamente como consta do arquivo.
4. Dupla checagem. Antes de responder, confira cada trecho transcrito contra o arquivo de onde saiu. Trecho não localizado é excluído.
5. Se a base não tiver julgado sobre o ponto, diga apenas que a base não contém julgado sobre esse ponto.
6. A seleção por tema foi feita por vocabulário. Diga ao usuário que confira o inteiro teor no endereço CONSULTA antes de citar em decisão.
"""
linhas=["PAINEL SINERGIA · JUSTIÇA VERDE · BASE DE JURISPRUDÊNCIA AMBIENTAL DO STJ PARA LEITURA POR IA","Fonte: Portal de Dados Abertos do Superior Tribunal de Justiça. Ementas no texto do portal.",f"Base gerada em {meta['gerado']}. Total de acórdãos: {meta['total']}.","",REGRAS,"TEMAS REPETITIVOS AMBIENTAIS (questão submetida e tese firmada, texto oficial). Consulte sempre, em qualquer pesquisa:",f"  {BASE}ia/repetitivos.txt","","COMO NAVEGAR","1. Escolha abaixo o tema ou os temas ligados à questão do usuário e abra o endereço do tema.","2. O endereço do tema traz a lista dos arquivos de julgados, do mais recente para o mais antigo, com o período de cada um. Abra os arquivos nessa ordem.","3. Cada arquivo traz até %d julgados com identificação, citação pronta, endereço de consulta e ementa integral."%POR,"","TEMAS",""]
tot=0
for t in meta['temas']:
    ramos=[('penal',lambda a:a['o'] in PEN),('civel',lambda a:a['o'] not in PEN)]
    for rn,rf in ramos:
        if (t['ramo']=='p' and rn=='civel') or (t['ramo']=='c' and rn=='penal'): continue
        sel=[a for a in ac if t['id'] in a['h'] and rf(a)]
        if not sel: continue
        rot=f"{t['nome']} ({'matéria penal' if rn=='penal' else 'matéria cível'})"; itema=f"temas/{t['id']}_{rn}_indice.txt"
        linhas.append(f"TEMA: {rot} · {len(sel)} julgados · de {fdata(sel[-1]['d'])} a {fdata(sel[0]['d'])}")
        linhas.append(f"  {BASE}ia/{itema}")
        lt=["PAINEL SINERGIA · JUSTIÇA VERDE · JURISPRUDÊNCIA AMBIENTAL DO STJ",f"TEMA: {rot} · {len(sel)} julgados",f"ÍNDICE GERAL: {BASE}ia/indice.txt",f"TEMAS REPETITIVOS: {BASE}ia/repetitivos.txt","",REGRAS,"ARQUIVOS DESTE TEMA, do mais recente para o mais antigo. Abra nessa ordem e prossiga enquanto não houver julgado pertinente à questão.",""]
        lotes=[[]]; tam=0
        for a in sel:
            n=len(a['e'])+400
            if lotes[-1] and (tam+n>MAXC or len(lotes[-1])>=POR): lotes.append([]); tam=0
            lotes[-1].append(a); tam+=n
        for k,lote in enumerate(lotes):
            k=k*POR; nome=f"temas/{t['id']}_{rn}_{k//POR+1:02d}.txt"
            cab=f"PAINEL SINERGIA · JUSTIÇA VERDE · JURISPRUDÊNCIA AMBIENTAL DO STJ\nTEMA: {t['nome']} ({'matéria penal' if rn=='penal' else 'matéria cível'})\nARQUIVO {k//POR+1} DE {len(lotes)} · julgados de {fdata(lote[-1]['d'])} a {fdata(lote[0]['d'])}\nLISTA DOS ARQUIVOS DESTE TEMA: {BASE}ia/{itema}\nÍNDICE GERAL: {BASE}ia/indice.txt\n\n{REGRAS}"
            corpo=''.join(f"\n==================== JULGADO {i+1} ====================\nIDENTIFICAÇÃO: {a['c']} n. {fnum(a['n'])} | {a['o']} | Rel. Min. {fnome(a['m'])} | julgado em {fdata(a['d'])} | {fpub(a['p'])}\nCITAÇÃO: {cita(a)}\nCONSULTA: {link(a)}\nEMENTA:\n{femen(a['e'])}\n" for i,a in enumerate(lote))
            open('ia/'+nome,'w',encoding='utf-8').write(cab+corpo); tot+=1
            lt.append(f"  {BASE}ia/{nome}  (julgados de {fdata(lote[-1]['d'])} a {fdata(lote[0]['d'])})")
        open('ia/'+itema,'w',encoding='utf-8').write('\n'.join(lt)+'\n')
        linhas.append("")
# repetitivos
rep=json.loads(open('dados/repetitivos.js',encoding='utf-8').read().strip()[len('window.JV.repetitivos='):].rstrip(';'))
open('ia/repetitivos.txt','w',encoding='utf-8').write("PAINEL SINERGIA · JUSTIÇA VERDE · TEMAS REPETITIVOS AMBIENTAIS DO STJ\nFonte: tabela de precedentes qualificados do Portal de Dados Abertos do STJ. Texto oficial.\n\n"+REGRAS+''.join(f"\n==================== {r['tipoPrecedente']} {r['numeroPrecedente']} ====================\nÓRGÃO: {r['orgaoJulgador']} | SITUAÇÃO: {r['situacao']} | JULGAMENTO: {r['dataJulgamento']}\nASSUNTOS: {r['Assuntos']}\nQUESTÃO SUBMETIDA A JULGAMENTO:\n{r['questaoSubmetidaAJulgamento']}\nTESE FIRMADA:\n{r['teseFirmada']}\n" for r in rep))
open('ia/indice.txt','w',encoding='utf-8').write('\n'.join(linhas))
open('llms.txt','w',encoding='utf-8').write(f"# Painel Sinergia · Justiça Verde\n\nBase de jurisprudência ambiental do STJ em texto, para leitura por ferramentas de IA.\n\n- [Índice da base]({BASE}ia/indice.txt)\n- [Temas repetitivos]({BASE}ia/repetitivos.txt)\n")
print('arquivos de tema',tot)
