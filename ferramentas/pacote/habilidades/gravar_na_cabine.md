# Gravar na cabine

A cabine (`ABRIR - Cabine de minutas e estudos.html`, na raiz da pasta) lê a pasta `meu_trabalho/saida/`. Cada subpasta é um processo. Ela mostra o estudo, a minuta editável, o checklist, a revisão e as alterações propostas. Grave sempre com estes nomes e formatos.

## Pasta do processo
`meu_trabalho/saida/<número do processo>/`, com o número no formato do CNJ (ex.: 1001200-76.2023.4.01.3905). Crie a pasta se não existir.

## dados.json
Ficha de dados do processo, que a cabine mostra na aba Dados, soma no resumo da lista e exporta para a coordenação do projeto. Formato e regras em `ficha_de_dados.md`. Grave na análise e complete ao gravar a minuta. Preserve o que a pessoa corrigiu.

## processo.json
JSON válido, codificação UTF-8:
```
{
  "processo": "1001200-76.2023.4.01.3905",
  "classe": "Ação civil pública",
  "tema": "Desmatamento em unidade de conservação",
  "partes": "MPF x Fulano de Tal",
  "juizo": "9ª Vara Federal Ambiental e Agrária da SJPA",
  "fase": "Minuta",
  "atualizado": "2026-12-01 10:32"
}
```
`fase` é uma destas: "Estudo", "Questões", "Pesquisa", "Minuta", "Concluído". Atualize `fase` e `atualizado` a cada gravação.

## estudo.txt
Estrutura e marcas de formato definidas em `estudo_do_processo.md`: `## 1. TÍTULO` para seção numerada, `### ` para subtítulo, `#### ` para cada questão, `- **Rótulo:** conteúdo` para dado, `1. ` para lista numerada, `> ` para transcrição (as linhas de um mesmo julgado ficam juntas, sem linha em branco: cabeçalho da ementa, [...], item, CITAÇÃO e CONSULTA), `- **DD/MM/AAAA** · ato (Id)` para a evolução do processo. A cabine converte essas marcas em títulos, negrito, listas, linha do tempo e índice clicável. A pessoa edita o estudo na cabine (o texto é salvo sozinho em `estudo.txt`) e escreve as anotações dela na seção `## ANOTAÇÕES` e marca trechos com o botão direito: `{amarelo}...{/amarelo}`, `{verde}...{/verde}`, `{azul}...{/azul}`, `{i}...{/i}`, `{u}...{/u}` e `{nota: comentário}`. Essas marcas são dela e nunca saem do arquivo. Releia sempre o arquivo antes de gravar: as correções e anotações dela orientam o trabalho e nunca são apagadas. Fases seguintes acrescentam suas seções depois das anteriores e antes de `## ANOTAÇÕES`. Quando a cabine percebe uma gravação sua enquanto a pessoa editava, guarda a versão anterior em `versoes/estudo_antes_<data>.txt`.

## minuta.txt
Só o texto da minuta, limpo, pronto para colar no PJe. Nenhuma observação, nota ou marca fora do texto da decisão. Um parágrafo por linha, com uma linha em branco entre parágrafos. Três marcas de formato, que a cabine converte e não aparecem para o juiz:
- linha em maiúsculas e curta (SENTENÇA, I. RELATÓRIO, II. FUNDAMENTAÇÃO, III. DISPOSITIVO) vira título em negrito;
- linha que começa com `> ` vira transcrição recuada em itálico (ementa, trecho de lei, trecho de depoimento);
- linha que começa com `>> ` vira transcrição dentro de transcrição.

A cabine guarda a formatação que o juiz aplica (negrito, itálico, sublinhado) em `minuta.html` e mantém `minuta.txt` sempre igual ao texto da tela. Leia sempre `minuta.txt` antes de mexer, porque o juiz pode ter editado. Nunca grave nem altere `minuta.html`.

Antes de regravar `minuta.txt`, copie o arquivo atual para `versoes/minuta_AAAA-MM-DD_HHhMM.txt`. Regravar a minuta inteira apaga a formatação que o juiz aplicou; por isso, depois que a minuta existir, prefira propor alterações em `sugestoes.json` (abaixo), que o juiz aceita ou recusa uma a uma, sem perder nada.

## sugestoes.json
Alterações propostas para a minuta, que aparecem no texto da cabine como no controle de alterações do Word (riscado sai, sublinhado entra), com os botões aceitar, recusar, aceitar todas e recusar todas.
```
{
  "origem": "Revisão de 29/11/2026",
  "itens": [
    {"id": "F1", "original": "supressão de 12,4 hectares", "novo": "supressão de 120 hectares", "motivo": "A área diverge do relatório (Id 0000001, p. 2)."},
    {"id": "L1", "original": "em que sustenta ausência de autoria", "novo": "na qual sustenta a ausência de autoria", "motivo": "Regência e artigo definido."}
  ]
}
```
- `original`: trecho copiado exatamente de `minuta.txt`, dentro de um único parágrafo, sem as marcas `> ` e `>> `, com pelo menos quatro palavras e que apareça uma só vez na minuta. Se o trecho se repetir, amplie-o até ficar único.
- `novo`: o texto que entra no lugar. Para apagar, deixe vazio. Para acrescentar, inclua no `original` as palavras vizinhas e repita-as no `novo` com o acréscimo.
- `motivo`: uma ou duas frases, com o código do apontamento da revisão, quando houver.
- A cabine acrescenta `situacao` ("aceita" ou "recusada") a cada item decidido. Ao regravar o arquivo, mantenha os itens decididos como estão e acrescente os novos com códigos que ainda não existam.
- Proposta cujo trecho não for encontrado aparece para o juiz como "trecho não localizado". Refaça-a a partir do `minuta.txt` atual.

## checklist.json
JSON válido com a lista de tudo o que o juiz precisa conferir:
```
{
  "itens": [
    {"tipo": "Fato", "texto": "Auto de infração lavrado em 12/03/2021", "fonte": "Id 1234567, p. 3", "link": "", "origem": "autos", "conferido": false},
    {"tipo": "Julgado", "texto": "STJ, AgInt no AREsp 2.576.550 (transcrito no item 4 da fundamentação)", "fonte": "sistema/base/STJ/app/...", "link": "https://processo.stj.jus.br/...", "origem": "base", "conferido": false},
    {"tipo": "Norma", "texto": "Lei 12.651/2012, art. 4º", "fonte": "BIBLIOTECA.md", "link": "https://www.planalto.gov.br/...", "origem": "base", "conferido": false},
    {"tipo": "Modelo", "texto": "Fundamentação sobre responsabilidade objetiva", "fonte": "meus_modelos/ACP_desmatamento.txt", "link": "", "origem": "modelo", "conferido": false},
    {"tipo": "Sem modelo", "texto": "Parágrafo sobre a perícia de satélite (item 3)", "fonte": "", "link": "", "origem": "redação", "conferido": false},
    {"tipo": "Pendência", "texto": "Data da citação do réu não localizada nas peças", "fonte": "", "link": "", "origem": "autos", "conferido": false}
  ]
}
```
- `tipo`: "Fato", "Julgado", "Norma", "Estatística", "Modelo", "Sem modelo", "Internet" ou "Pendência".
- `origem`: "autos", "base", "modelo", "internet" ou "redação".
- `link`: para julgado da base, copie o endereço da linha CONSULTA. Para conteúdo da internet, o endereço que você abriu. Nunca monte link de memória.
- Todo fato citado na minuta, todo julgado, toda norma, toda estatística e todo trecho escrito sem modelo entram no checklist.
- Ao regravar, preserve o `"conferido": true` dos itens que o juiz já marcou.

## Word
Se a sua ferramenta souber gerar .docx, grave também `minuta_AAAA-MM-DD_HHhMM.docx` na pasta do processo, com o mesmo texto de `minuta.txt`, fonte Times New Roman 12, sem marca de autoria. Se não souber, não insista: a cabine tem o botão "Baixar", que gera o arquivo do Word.

## Conferência final
Releia os quatro arquivos depois de gravar. Confira que os dois JSON são válidos. Só então abra a resposta com: "**Gravei na cabine.** Para acompanhar melhor, abra o arquivo **ABRIR - Cabine de minutas e estudos**, na pasta JusticaVerde_IA, no Edge ou no Chrome."
