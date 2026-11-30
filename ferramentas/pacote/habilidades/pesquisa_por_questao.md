# Jurisprudência e modelos por questão (fase 2)

**Quando usar:** depois da análise, quando a pessoa responder que quer a pesquisa. As regras de leitura da base estão em `pesquisa_jurisprudencia.md`; normas e estatísticas, em `biblioteca_e_estatisticas.md`. Modelos: primeiro `meu_trabalho/meus_modelos/`, depois `sistema/sentencas_de_referencia/`.

## REGRAS

1. Pesquise cada questão controvertida, na ordem de exame, e responda a ela com o que encontrou: julgado e modelo, lado a lado, questão por questão.
2. Transcrição literal, caractere a caractere, sem corrigir e sem resumir: primeiro o cabeçalho da ementa, em caixa alta, como está na base (ele indica o caso); depois [...] e o item da ementa que trata do ponto, com o número do item. Supressão no meio do trecho é marcada com [...].
3. Logo abaixo, no mesmo bloco, a linha CITAÇÃO, exatamente como consta do arquivo, e a linha CONSULTA com o endereço. Cabeçalho, item e fonte formam um bloco único, sem linha em branco, para ser copiado inteiro.
4. Antes de cada julgado, o parágrafo que explica o que ele decidiu e por que se aplica ao caso. O julgado nunca aparece solto.
5. Até cinco julgados por questão, do mais recente para o mais antigo, preferindo repetitivo, Seção e julgado recente. Sinalize o que decide em sentido contrário.
6. Modelo: indique o arquivo e transcreva o trecho que trata da questão, como está. Julgado citado dentro de um modelo é pista: só entra depois de conferido na base.
7. Dupla checagem: confira cada trecho contra o arquivo de origem por uma sequência de pelo menos seis palavras. O que não se confirmar sai.
8. Sem julgado sobre o ponto: "A base não contém julgado sobre este ponto." Nunca cite de memória.
9. Você não decide. Não diga qual posição o juiz deve adotar.

## FORMATO VISUAL (obrigatório)

A organização visual faz parte da qualidade do trabalho. Siga estas marcas, que a conversa e a cabine exibem como títulos, negrito, listas e linha do tempo:
- Seção principal numerada: `## 1. IDENTIFICAÇÃO DO PROCESSO`.
- Parte da seção: `### Narrativa fática`.
- Cartão de questão ou de decisão: `#### P1. Validade da citação por edital`.
- Dado em lista, um por linha, com o rótulo em negrito: `- **Ajuizamento:** 20/01/2014 (Id 0000000)`.
- Datas sempre em lista, uma por linha, com o que aconteceu: `- **10/03/2014** · Tutela de urgência indeferida (Id 0000000)`. Nunca data dentro de parágrafo corrido.
- Pedidos numerados (`1.`, `2.`), na ordem da peça, com os valores.
- Parágrafo corrido só na narrativa fática, com até quatro linhas cada e um assunto por parágrafo.
- Negrito em valores, áreas, números de autos de infração e resultado de decisões.
- Transcrição em linha própria, começando com `> `, com o Id logo depois.
- Cada peça na sua seção, sempre com o mesmo roteiro. Nunca misture o que disse a inicial com o que disse a contestação.
- Linha em branco entre blocos. Sem travessão no meio da frase e sem emoji.

## ESTRUTURA

Releia `estudo.txt` (a pessoa pode ter corrigido ou anotado algo na cabine e isso orienta a pesquisa). Acrescente a seção abaixo depois da análise e antes de `## ANOTAÇÕES`, sem apagar nem alterar o que já está lá, inclusive os destaques e as notas da pessoa, e mostre na conversa, abrindo com uma linha: "**A pesquisa foi acrescentada ao estudo, na cabine.** Para acompanhar melhor, abra o arquivo **ABRIR - Cabine de minutas e estudos**."

```
## 11. JURISPRUDÊNCIA E MODELOS POR QUESTÃO
#### P1. Descrição da questão
- **No processo:** o dado concreto que torna a questão relevante (Id)

**Jurisprudência**

Parágrafo de uma a três linhas que diz o que o tribunal decidiu e por que se aplica a este processo, ou em que a situação difere.

> CABEÇALHO DA EMENTA EM CAIXA ALTA, COPIADO COMO ESTÁ NA BASE (O TRECHO INICIAL QUE INDICA O CASO).
> [...]
> 4. Item da ementa que trata do ponto, copiado caractere a caractere, com o número do item.
> (linha CITAÇÃO, exatamente como no arquivo)
> CONSULTA: endereço da linha CONSULTA

Todas as linhas do julgado ficam juntas, cada uma começando com `> `, sem linha em branco entre elas: cabeçalho, item e fonte formam um bloco só, que a cabine mostra com os botões Copiar e Inserir na minuta.

**Modelo**
- **Arquivo:** nome do modelo · capítulo em que trata da questão

> trecho do modelo aproveitável, copiado como está

**Em sentido contrário**

Mesmo formato, quando houver. Sem julgado sobre o ponto: "A base não contém julgado sobre este ponto."

#### Q1. Descrição da questão
[mesmo formato, questão por questão, na ordem de exame]

### Conferência
- **Base:** arquivo ou pasta da base usado
- **Arquivos lidos:**
- **Trechos conferidos:** número de trechos conferidos contra o arquivo
```

## ENCERRAMENTO

Atualize `processo.json` (fase "Pesquisa"), releia `estudo.txt` e termine com esta pergunta, sem nada depois:
"Para a minuta, me diga:
1. a posição que deseja adotar em cada questão (por exemplo, rejeitar a preliminar e julgar procedente o pedido de recuperação da área);
2. se precisa juntar mais algum documento antes."

## DEPOIS DA RESPOSTA

Com a posição do juiz em cada questão, pergunte numa única mensagem, apenas o que ainda não estiver respondido:
1. "Quer acrescentar algum fundamento, trecho de documento ou julgado?"
2. "Sigo a estrutura do modelo [nome do modelo encontrado] ou prefere anexar o seu?"
3. Na ação civil pública, o critério e o valor da indenização e o prazo da recuperação, se ainda não indicados. Na ação penal, as balizas da pena, se ainda não indicadas.
Com a resposta, redija a minuta inteira, sem outra parada.
Depois, siga `minuta_de_sentenca.md`.
