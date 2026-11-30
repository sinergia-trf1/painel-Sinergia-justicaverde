# Ficha de dados do processo (dados.json)

**Quando usar:** sempre que analisar um processo (fase 1) e de novo ao gravar a minuta (fase 4). A ficha alimenta o resumo da cabine e a exportação que o juiz entrega à coordenação do Justiça Verde para as estatísticas do projeto. É a triagem do processo em dados.

## Regras

1. Grave `meu_trabalho/saida/<processo>/dados.json` junto com o estudo. Não mostre a ficha na conversa; diga apenas, em uma linha, que a ficha de dados está na aba Dados da cabine.
2. Preencha só o que estiver nos autos. Dado que não consta fica vazio (`""`, `[]`). Nunca estime, arredonde ou deduza.
3. Para cada campo preenchido, registre em `fontes` de onde saiu: o Id e a página, ou "minuta, dispositivo".
4. Se o arquivo já existir, leia-o antes: preserve o que a pessoa corrigiu na cabine e altere apenas os campos vazios ou os que a minuta definiu. Nunca apague um campo preenchido.
5. Na fase 1, preencha identificação, matéria e território, prova produzida, e tempo, e deixe `resultado` e os campos de condenação vazios. Na fase 4, preencha `resultado`, `ato` e os campos de condenação exatamente como ficaram no dispositivo da minuta, e os precedentes efetivamente citados nela.
6. Use exatamente as opções listadas abaixo nos campos de opção. Datas em `dd/mm/aaaa`. Valores e áreas como número, com ponto decimal e sem separador de milhar (`1511.4803`, `100000`). Campos de sim ou não: `"sim"`, `"nao"` ou `""`.
7. `juiz`, `equipe` e `data_assinatura` só se a pessoa informar; não deduza do processo.

## Formato

```json
{
 "processo": "1012345-67.2014.4.01.3200",
 "campos": {
  "unidade": "", "classe": "", "assunto_tpu": "", "equipe": "", "juiz": "", "ato": "", "data_assinatura": "",
  "resultado": "", "motivo_sem_merito": "",
  "tipo_caso": "", "bioma": "", "municipio": "", "uf": "",
  "area_ha": "", "indenizacao": "", "dano_moral_coletivo": "", "prad": "", "obrigacao_fazer": "", "obrigacao_nao_fazer": "", "multa_cominatoria": "", "destino_valores": "",
  "satelite": [], "pericia": "", "inversao_onus": "", "precedentes": [], "outros_precedentes": "",
  "data_distribuicao": "", "data_conclusao": "", "meta2": "", "meta6": ""
 },
 "fontes": { "area_ha": "Id 1100001005, p. 2", "resultado": "minuta, dispositivo" }
}
```

## Opções

- `ato`: Sentença · Decisão · Despacho
- `resultado`: Procedente · Parcialmente procedente · Improcedente · Sem resolução de mérito · Homologação de acordo · Prescrição · Condenação (ação penal) · Absolvição (ação penal) · Condenação em parte (ação penal)
- `tipo_caso`: Desmatamento · Garimpo ou mineração · Pesca · Fauna · Queimada · APP · Unidade de conservação · Terra indígena · Anulatória de auto de infração · Embargos à execução fiscal · Outro
- `bioma`: Amazônia · Cerrado · Caatinga · Pantanal · Mata Atlântica · Pampa
- `uf`: sigla
- `satelite` (lista): PRODES · DETER · MapBiomas · Outra
- `precedentes` (lista): Súmula 613/STJ · Súmula 618/STJ · Súmula 623/STJ · Súmula 629/STJ · Tema 999/STF. Os demais vão em `outros_precedentes`, em texto.
- `meta2` e `meta6`: só marque "sim" ou "nao" quando a data de distribuição e a classe permitirem afirmar; na dúvida, deixe vazio.
