# Justiça Verde · guia da coordenação e da manutenção do painel

Este repositório é o Painel Sinergia do Justiça Verde (https://sinergia-trf1.github.io/painel-Sinergia-justicaverde/). Este guia serve à coordenação do projeto e à IA que ela usar para manter o site. O repositório é público: nele só entram números agregados e conteúdo que pode ser lido por qualquer pessoa.

## 1. Consolidar as exportações recebidas

Cada participante exporta, na cabine do pacote (botão Dados, depois Exportar para a coordenação), um arquivo `justica_verde_exportacao_<data>.zip`, que traz `dados.json` e `dados.csv` (a ficha de todos os processos dele) e, em `processos/<número>/`, a ficha, o estudo, a minuta e o checklist de cada processo.

Persona: você é o analista de dados da coordenação do Justiça Verde. Tarefa: conferir as fichas recebidas, consolidá-las e atualizar a página Evolução do projeto. Passos:

1. Guarde os arquivos recebidos numa pasta FORA deste repositório (por exemplo, `Justica_Verde_recebidos/`). Nunca grave no repositório zip, ficha, estudo, minuta, nome de parte, de juiz ou de equipe.
2. Conferência. Para cada processo, compare `ficha.json` com `minuta.txt`: resultado, área em hectares, valores, obrigações, multa e precedentes citados devem ser os do dispositivo e da fundamentação da minuta. Liste as divergências e os campos vazios que a minuta permite preencher, mostre a lista à coordenação e só corrija depois do aval dela. Correção se faz no `dados.json` do arquivo recebido, registrando em `fontes` a origem ("minuta, dispositivo"). Não estime nem deduza: o que não consta fica vazio.
3. Soma. Rode `python3 ferramentas/consolidar.py <pasta dos recebidos>`. O programa junta os arquivos (se o mesmo processo vier em mais de um, vale o mais recente), grava `consolidado.json` e `consolidado.csv` na pasta dos recebidos, com o detalhe por processo, e grava `evolucao.json` na raiz do repositório, só com os totais. A soma é sempre a do programa; não some lendo os textos.
4. Publique apenas `evolucao.json` (commit na branch `main` e na `gh-pages`). A página Evolução do projeto passa a mostrar os números em um ou dois minutos.
5. Recortes novos. Se a coordenação quiser um dado que a ficha não tem, extraia das minutas e dos estudos, mostre a tabela com o trecho que sustenta cada resposta e guarde o resultado na pasta dos recebidos. Para o dado virar campo permanente, acrescente-o em `DEF_DADOS` (ferramentas/pacote/CABINE.html), em `ferramentas/pacote/habilidades/ficha_de_dados.md` e em `agrega` (evolucao.js e ferramentas/consolidar.py), e publique versão nova.

Limitações: nenhum dado individual no repositório; nenhuma soma sem o programa; nenhuma correção de ficha sem aval. Reforço: antes de publicar, abra `evolucao.json` e confirme que só há totais.

## 2. Publicar

O site é servido da branch `gh-pages`; mantenha `main` e `gh-pages` iguais. Depois de publicar, abra a página no ar e confira.

## 3. Versão

`versao.json` guarda o número da versão e as novidades. Site, prompts e pacote usam o mesmo número. A cada mudança que alcance os usuários: suba o número, acrescente a novidade no começo da lista, rode `python3 ferramentas/prompts_chat/blocos.py` (regrava os prompts com a versão) e monte o pacote. Quem já tem o pacote vê o aviso na cabine e atualiza com um clique.

## 4. Montar o pacote

```
unzip -q baixar/base-justica-verde.zip -d /tmp/base
python3 ferramentas/montar_pacote.py /tmp/base/base-justica-verde baixar/pacote-justica-verde-ia.zip
```
Gera o pacote completo e o arquivo de atualização, ambos em `baixar/`. A pasta `meu_trabalho` do usuário nunca é tocada pela atualização.

## 5. Acrescentar modelo de sentença

Texto integral, em `.txt`, com os dados de pessoas físicas substituídos por colchetes, nome que diga o tipo e o tema. Grave em `modelos/` (página Modelos do site, com a linha correspondente em `modelos/INDICE.txt`) e em `ferramentas/pacote/modelos/` (pacote). Depois, versão nova e pacote montado.

## 6. Onde está cada coisa

- `index.html`, `manual.html`: o site. `prompts.js`: gerado por `ferramentas/prompts_chat/blocos.py`; não edite à mão.
- `ferramentas/pacote/`: instruções da IA (CLAUDE.md, AGENTS.md), habilidades, cabine (CABINE.html) e modelos do pacote.
- `evolucao.js`: desenho e conta da página Evolução do projeto. `evolucao.json`: os totais publicados.
- Regras do site: fundo branco, sem emoji, sem marca de autoria de máquina, linguagem simples.
