"""Monta o pacote Justiça Verde para IA (Claude, Codex): instruções, habilidades, base, biblioteca, modelos e painel.
Uso: python3 ferramentas/montar_pacote.py <pasta da base descompactada> <saida.zip>"""
import json,os,re,shutil,sys,zipfile,datetime
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE,ZIP=sys.argv[1],sys.argv[2]
HOJE=datetime.date.today().strftime('%d/%m/%Y')
VJ=json.load(open(os.path.join(RAIZ,'versao.json'),encoding='utf-8'));VER=VJ['versao'];VDATA=VJ['data']
T=os.environ.get('PACOTE_TMP','/tmp/pacote_jv'); shutil.rmtree(T,ignore_errors=True)
R=os.path.join(T,'JusticaVerde_IA'); os.makedirs(R)
src=os.path.join(RAIZ,'ferramentas','pacote')
for f in ['CLAUDE.md','AGENTS.md']: shutil.copy(os.path.join(src,f),R)
cab=open(os.path.join(src,'CABINE.html'),encoding='utf-8').read()
cab,nv=re.subn(r"const JV_VERSAO_CAB='[^']*'","const JV_VERSAO_CAB='"+VER+"'",cab);assert nv==1
open(os.path.join(R,'ABRIR - Cabine de minutas e estudos.html'),'w',encoding='utf-8').write(cab)
shutil.copytree(os.path.join(src,'habilidades'),os.path.join(R,'sistema','habilidades'))
shutil.copytree(BASE,os.path.join(R,'sistema','base'),ignore=shutil.ignore_patterns('CLAUDE.md','AGENTS.md'))
# biblioteca
h=open(os.path.join(RAIZ,'index.html'),encoding='utf-8').read()
i=h.index('const BIB=');j=h.index(';\n',i);B=json.loads(h[i+10:j])
NOMES=[('Normas','Leis e normas'),('Súmulas','Súmulas do STJ'),('Teses STJ','Jurisprudência em Teses do STJ'),('STF','Decisões do STF'),('Judiciário','CNJ e TRF1'),('Sentenças','Sentenças e repositórios de decisões'),('Casos','Casos emblemáticos'),('Notícias','Notícias por estado'),('Estudos','Estudos e artigos'),('Dados oficiais','Dados oficiais'),('Fóruns','Fóruns')]
def data(x): return x['dt'].split('-')[::-1] and '/'.join(x['dt'].split('-')[::-1]) if x.get('dt') else ''
out=['# Biblioteca de pesquisa ambiental · Justiça Verde','',f'Gerada em {HOJE}. Cada item traz o link da fonte. Confira o texto oficial antes de transcrever em decisão. Notícias do MPF relatam a versão de uma das partes.','']
for c,n in NOMES:
    L=[x for x in B if x['c']==c]
    if not L: continue
    out+=['',f'## {n}','']; g=None
    for x in L:
        if x['g']!=g: g=x['g']; out+=[f'### {g}','']
        meta=' · '.join(v for v in [x.get('uf',''),data(x)] if v)
        d=('"'+x['d']+'"') if x.get('lit') else x['d']
        out.append(f"- **{x['t']}**{(' ('+meta+')') if meta else ''}. {d} Link: {x['u']}")
    out.append('')
os.makedirs(os.path.join(R,'sistema','biblioteca'))
open(os.path.join(R,'sistema','biblioteca','BIBLIOTECA.md'),'w',encoding='utf-8').write('\n'.join(out))
E=[x for x in B if x['c']=='Estatísticas']; out=['# Estatísticas oficiais · Justiça Verde','',f'Gerado em {HOJE}. Todo número vai com a fonte e a data. Não atualize nem arredonde.','']; g=None
for x in E:
    if x['g']!=g: g=x['g']; out+=['',f'## {g}','']
    out.append(f"- **{x['n']}** · {x['t']}{(' ('+data(x)+')') if x.get('dt') else ''}. {x['d']} Link: {x['u']}")
open(os.path.join(R,'sistema','biblioteca','ESTATISTICAS.md'),'w',encoding='utf-8').write('\n'.join(out)+'\n')
shutil.copytree(os.path.join(src,'modelos'),os.path.join(R,'sistema','sentencas_de_referencia'))
for f in sorted(os.listdir(os.path.join(src,'sentencas_projeto'))): shutil.copy(os.path.join(src,'sentencas_projeto',f),os.path.join(R,'sistema','sentencas_de_referencia',f))
open(os.path.join(R,'sistema','sentencas_de_referencia','LEIA-ME.txt'),'w',encoding='utf-8').write('Sentenças de referência do Projeto Justiça Verde.\n\nSentenças, decisões e despachos de primeiro grau do Justiça Verde e do Curso de Formação em Sentenças Ambientais, em texto integral, como publicados no PJe, agrupados em arquivos por classe e tema (sentencas_civel_desmat_01.txt, sentencas_penal_garimpo_01.txt, decisoes_01.txt e assim por diante). O INDICE.txt lista cada peça com classe, tema, resultado, juízo, local, pontos enfrentados e o arquivo onde ela está. Dentro de cada arquivo, a peça começa com uma linha de sinais de igual e o seu código JV. Há também um modelo de referência anonimizado (ACP_desmatamento_terra_publica_Apui_AM.txt).\n\nTema, resultado e pontos foram atribuídos por vocabulário: confira na leitura. A IA consulta esta pasta depois dos modelos do próprio juiz (meu_trabalho/meus_modelos) e também procura nela quando pesquisa.\n\nAs sentenças de referência chegam com as atualizações do pacote, baixadas no site, que substituem esta pasta inteira.\n\nNÃO coloque aqui os seus modelos: eles seriam apagados na próxima atualização. Os seus modelos vão em meu_trabalho/meus_modelos.\n')
open(os.path.join(R,'sistema','VERSAO.txt'),'w',encoding='utf-8').write(f'Pacote Justiça Verde para IA · versão {VER} ({VDATA})\nProjeto Sinergia · TRF1\nhttps://sinergia-trf1.github.io/painel-Sinergia-justicaverde/\n')
json.dump({'versao':VER,'data':VDATA},open(os.path.join(R,'sistema','versao.json'),'w',encoding='utf-8'),ensure_ascii=False)
for p,n,t in [('entrada','COMO_USAR_ESTA_PASTA.txt','Coloque aqui as peças de cada processo, numa pasta com o número do processo.\nEx.: entrada/1001200-76.2023.4.01.3905/denuncia.pdf\n\nDepois, na conversa com a IA, basta dizer: "analisa o processo 1001200-76.2023.4.01.3905".\nProcesso sigiloso ou em segredo de justiça só depois de anonimizado.\n'),('saida','COMO_USAR_ESTA_PASTA.txt','Aqui a IA grava tudo o que produzir, uma pasta por processo: estudo, minuta, checklist e Word.\nA cabine (arquivo \"ABRIR - Cabine de minutas e estudos\", na raiz da pasta JusticaVerde_IA) lê esta pasta. As versões anteriores da minuta ficam em versoes/.\n'),('meus_modelos','COMO_USAR_ESTA_PASTA.txt','Coloque aqui as suas sentenças e decisões que devem servir de modelo (Word, PDF ou texto).\nDê nomes que digam o tipo e o tema, ex.: ACP_desmatamento_procedente.docx\n\nA IA consulta esta pasta antes de qualquer outro modelo e copia os trechos como estão.\nAs atualizações do pacote nunca alteram esta pasta.\n'),('memoria','COMO_USAR_ESTA_PASTA.txt','Aqui a IA anota as suas preferências de trabalho (preferencias.txt), quando você pedir.\n')]:
    os.makedirs(os.path.join(R,'meu_trabalho',p)); open(os.path.join(R,'meu_trabalho',p,n),'w',encoding='utf-8').write(t)
open(os.path.join(R,'LEIA-ME.txt'),'w',encoding='utf-8').write(f'''PACOTE JUSTIÇA VERDE PARA IA · PROJETO SINERGIA
Versão {VER} ({VDATA})

O QUE É
Um assessor ambiental para a sua IA agêntica (a que trabalha numa pasta do computador, como o Claude no computador ou o Codex).
Traz as instruções de análise processual, a base fechada de jurisprudência, normas, estatísticas e notícias, e uma cabine editável onde a minuta chega pronta, com o checklist de conferência.
Os arquivos ficam no seu computador. Só a conversa com a IA passa pela internet.

COMO COMEÇAR
1. Descompacte este arquivo numa pasta do seu computador (Documentos, por exemplo).
2. Na sua IA, indique a pasta JusticaVerde_IA como pasta de trabalho.
3. Coloque as peças em meu_trabalho/entrada/<número do processo>, ou anexe na conversa.
4. Escreva: "analisa o processo <número>". A IA segue o fluxo e conversa com você a cada etapa.
5. Abra o arquivo "ABRIR - Cabine de minutas e estudos.html" com dois cliques (no Edge ou no Chrome), escolha a pasta JusticaVerde_IA uma vez e acompanhe ali o estudo, a minuta e o checklist. O texto é salvo sozinho.

SEUS MODELOS
Coloque suas sentenças-modelo em meu_trabalho/meus_modelos. A IA usa esses textos antes de qualquer outro.

COMO ATUALIZAR
A cabine mostra a versão do pacote e avisa quando há versão nova no site; basta clicar em Atualizar. Ela troca só a pasta sistema, as instruções da IA e a própria cabine.
Sem a cabine, baixe no site o arquivo de atualização e descompacte por cima desta pasta. A atualização troca só a pasta sistema e os arquivos de instrução. Tudo o que está em meu_trabalho continua: entradas, saídas, seus modelos e preferências. Se ficar na pasta um arquivo antigo chamado CABINE.html, de versão anterior, pode apagá-lo: a cabine agora é o arquivo \"ABRIR - Cabine de minutas e estudos\".

O QUE TEM AQUI
- CLAUDE.md e AGENTS.md: a instrução que a IA lê sozinha.
- ABRIR - Cabine de minutas e estudos.html: a cabine de minutas e estudos, onde você acompanha, edita e copia o trabalho.
- sistema/habilidades: o detalhe de cada fase.
- sistema/base: jurisprudência do STJ e do TRF1, com citação pronta e link do inteiro teor.
- sistema/biblioteca: leis, CONAMA, súmulas, teses, STF, estatísticas oficiais, notícias e estudos, com links.
- sistema/sentencas_de_referencia: sentenças e decisões do Projeto Justiça Verde, em texto integral, com índice por classe, tema, resultado e local.
- meu_trabalho: entrada, saída, seus modelos e preferências.
''')

# zip de atualização: tudo menos meu_trabalho
ZA=os.path.join(os.path.dirname(ZIP),'atualizacao-pacote-justica-verde.zip')
if os.path.exists(ZA): os.remove(ZA)
with zipfile.ZipFile(ZA,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    L=[]
    for dp,dn,fn in os.walk(T):
        for f in fn:
            rel=os.path.relpath(os.path.join(dp,f),T)
            if rel.split(os.sep)[1]=='meu_trabalho': continue
            L.append(rel)
    L.sort(key=lambda r:(r.endswith('versao.json'),r))
    for rel in L: z.write(os.path.join(T,rel),rel)
print(ZA,round(os.path.getsize(ZA)/1e6,1),'MB')
if os.path.exists(ZIP): os.remove(ZIP)
with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for dp,dn,fn in os.walk(T):
        for f in fn:
            p=os.path.join(dp,f); z.write(p,os.path.relpath(p,T))
print(ZIP,round(os.path.getsize(ZIP)/1e6,1),'MB')
