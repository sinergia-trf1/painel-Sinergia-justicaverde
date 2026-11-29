# Gravar na cabine

A cabine (`CABINE.html`) lê a pasta `meu_trabalho/saida/`. Cada subpasta é um processo. Ela mostra o estudo, a minuta editável e o checklist. Grave sempre com estes nomes e formatos.

## Pasta do processo
`meu_trabalho/saida/<número do processo>/`, com o número no formato do CNJ (ex.: 1001200-76.2023.4.01.3905). Crie a pasta se não existir.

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
Texto simples, em seções com título em maiúsculas: IDENTIFICAÇÃO, FICHA, MARCOS DA PRESCRIÇÃO (só ação penal), QUESTÕES CONTROVERTIDAS, PESQUISA. Cada fase acrescenta ou atualiza a sua seção.

## minuta.txt
Só o texto da minuta, limpo, pronto para colar no PJe. Nenhuma observação, nota ou marca fora do texto da decisão. Antes de regravar, copie o arquivo atual para `versoes/minuta_AAAA-MM-DD_HHhMM.txt` (o juiz pode ter editado na cabine; nunca descarte a edição dele sem cópia). Se o juiz editou e você vai ajustar, parta do texto atual do arquivo, não da sua versão anterior.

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
Se a sua ferramenta souber gerar .docx, grave também `minuta_AAAA-MM-DD_HHhMM.docx` na pasta do processo, com o mesmo texto de `minuta.txt`, fonte Times New Roman 12, sem marca de autoria. Se não souber, não insista: a cabine tem o botão "Baixar para o Word".

## Conferência final
Releia os quatro arquivos depois de gravar. Confira que os dois JSON são válidos. Só então diga: "Gravei na cabine. Abra o CABINE.html para ler, editar e copiar."
