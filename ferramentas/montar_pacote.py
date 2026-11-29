"""Monta o pacote Justiça Verde para IA (Claude, Codex): instruções, habilidades, base, biblioteca, modelos e painel.
Uso: python3 ferramentas/montar_pacote.py <pasta da base descompactada> <saida.zip>"""
import json,os,re,shutil,sys,zipfile,datetime
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE,ZIP=sys.argv[1],sys.argv[2]
HOJE=datetime.date.today().strftime('%d/%m/%Y')
T='/tmp/pacote_jv'; shutil.rmtree(T,ignore_errors=True)
R=os.path.join(T,'JusticaVerde_IA'); os.makedirs(R)
src=os.path.join(RAIZ,'ferramentas','pacote')
for f in ['CLAUDE.md','AGENTS.md','PAINEL.html']: shutil.copy(os.path.join(src,f),R)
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
os.makedirs(os.path.join(R,'sistema','modelos'))
open(os.path.join(R,'sistema','modelos','LEIA-ME.txt'),'w',encoding='utf-8').write('Modelos de sentença do Projeto Justiça Verde.\n\nAqui entram sentenças assinadas e publicadas, depois de anonimizadas, uma por arquivo, com o tipo e o tema no nome (ex.: ACP_desmatamento_procedente.txt). A IA consulta esta pasta antes de minutar.\n\nOs modelos chegam com as atualizações do pacote, baixadas no site.\n')
open(os.path.join(R,'sistema','VERSAO.txt'),'w',encoding='utf-8').write(f'Pacote Justiça Verde para IA · versão de {HOJE}\nProjeto Sinergia · TRF1\nhttps://sinergia-trf1.github.io/painel-Sinergia-justicaverde/\n')
for p,t in [('entrada','Coloque aqui as peças de cada processo, numa pasta com o número do processo.\nEx.: entrada/1001200-76.2023.4.01.3905/denuncia.pdf\n\nProcesso sigiloso ou em segredo de justiça só depois de anonimizado.\n'),('saida','Aqui a IA grava tudo o que produzir, uma pasta por processo, e o registro que alimenta o PAINEL.html.\nNão apague o arquivo painel_registro.js.\n'),('memoria','Aqui a IA anota suas preferências de trabalho (preferencias.md), quando você pedir.\n')]:
    os.makedirs(os.path.join(R,'meu_trabalho',p)); open(os.path.join(R,'meu_trabalho',p,'LEIA-ME.txt'),'w',encoding='utf-8').write(t)
open(os.path.join(R,'LEIA-ME.txt'),'w',encoding='utf-8').write(f'''PACOTE JUSTIÇA VERDE PARA IA · PROJETO SINERGIA
Versão de {HOJE}

COMO INSTALAR
1. Descompacte este arquivo numa pasta do seu computador (por exemplo, Documentos).
2. No Claude (aplicativo para computador), indique a pasta JusticaVerde_IA como pasta de trabalho.
   No Codex, abra a mesma pasta. (Uso no Codex em teste.)
3. Escreva o que precisa. Ex.: "analisa a ação penal 1001200-76.2023.4.01.3905, as peças estão na entrada".

COMO VER O QUE FOI FEITO
Abra PAINEL.html com dois cliques. Ali aparecem as fichas, pesquisas, relatórios e minutas, com botão de copiar.

COMO ATUALIZAR
Baixe o pacote novo no site e descompacte por cima desta pasta. A atualização troca só a pasta sistema e os arquivos de instrução. Seus documentos em meu_trabalho continuam onde estão.

O QUE TEM AQUI
- CLAUDE.md e AGENTS.md: instruções que a IA lê sozinha.
- sistema/habilidades: como fazer cada tarefa.
- sistema/base: jurisprudência do STJ e do TRF1, com citação pronta.
- sistema/biblioteca: leis, súmulas, teses, decisões do STF, estatísticas oficiais, notícias e estudos, com links.
- sistema/modelos: modelos de sentença do projeto, anonimizados.
- meu_trabalho: suas entradas, saídas e preferências.
''')
if os.path.exists(ZIP): os.remove(ZIP)
with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for dp,dn,fn in os.walk(T):
        for f in fn:
            p=os.path.join(dp,f); z.write(p,os.path.relpath(p,T))
print(ZIP,round(os.path.getsize(ZIP)/1e6,1),'MB')
