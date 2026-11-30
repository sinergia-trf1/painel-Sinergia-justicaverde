# Jurisprudência e modelos por questão (fase 2)

**Quando usar:** depois da análise, quando a pessoa responder que quer a pesquisa. As regras de leitura da base estão em `pesquisa_jurisprudencia.md`; normas e estatísticas, em `biblioteca_e_estatisticas.md`. Modelos: primeiro `meu_trabalho/meus_modelos/`, depois `sistema/sentencas_de_referencia/`.

## REGRAS

1. Pesquise cada questão controvertida, na ordem de exame, e responda a ela com o que encontrou: julgado e modelo, lado a lado, questão por questão.
2. Transcrição literal, caractere a caractere, sem corrigir e sem resumir: primeiro o cabeçalho da ementa, em caixa alta, como está na base (ele indica o caso); depois [...] e o item da ementa que trata do ponto, com o número do item. Supressão no meio do trecho é marcada com [...].
3. Logo abaixo, no mesmo bloco, a linha CITAÇÃO, exatamente como consta do arquivo, e a linha CONSULTA com o endereço. Cabeçalho, item e fonte formam um bloco único, sem linha em branco, para ser copiado inteiro.
4. Antes de cada julgado, o parágrafo que explica o que ele decidiu e por que se aplica ao caso, terminado em dois-pontos (por exemplo, "...como se vê do seguinte julgado:"). O julgado vem logo abaixo e nunca aparece solto nem depois de frase terminada em ponto.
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

Parágrafo de uma a três linhas que diz o que o tribunal decidiu e por que se aplica a este processo, ou em que a situação difere, terminado em dois-pontos (por exemplo, "...como se vê do seguinte julgado:"). O julgado vem logo abaixo; nunca solto nem depois de frase terminada em ponto.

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
"**Para a minuta, como prefere dar a sua posição?**
1. **Questão por questão:** eu apresento cada questão com as opções de decisão e o que a pesquisa encontrou, e você responde uma de cada vez.
2. **Tudo de uma vez:** você escreve a sua posição em todas as questões numa só mensagem, e eu organizo e pergunto só o que faltar.
3. **Juntar mais documentos** antes de decidir.

Responda com o número ou com suas palavras."

## DEPOIS DA RESPOSTA

### Modo questão por questão
Apresente uma questão por mensagem, na ordem de exame, neste formato, e aguarde a resposta antes de passar à seguinte:

```
**P1 · Validade da citação por edital** (questão 1 de 9)
O que está em jogo, em duas linhas, com o dado dos autos (Id).

O que decidir:
1. **Rejeitar a preliminar** · fundamento: [dado dos autos que apoia esta opção] (Id); [julgado da pesquisa que apoia esta opção, pelo nome curto]
2. **Acolher a preliminar e anular os atos desde a citação** · fundamento: [dado dos autos ou alegação da parte que apoia esta opção] (Id); [julgado da pesquisa, se houver]
3. **Outra posição** (escreva)

Responda com o número. Se quiser, troque ou complemente o fundamento na mesma mensagem (ex.: "1, e acrescente que a DPU não indicou endereço novo").
```

- Cada opção traz, numa linha objetiva, o fundamento que será usado se for escolhida: o dado dos autos, com o Id, e o julgado da pesquisa que a apoia, pelo nome curto. Escolher a opção já escolhe o fundamento; a pessoa só escreve se quiser trocar ou acrescentar.
- Se a sua ferramenta oferecer perguntas com opções clicáveis, use-as: o nome da opção é a decisão e a descrição é o fundamento objetivo; o campo livre serve para outra posição ou para complementar o fundamento. Um card por questão; quando ajudar, junte no mesmo card a pergunta sobre o dado que faltar para aquele capítulo (valor, prazo, multa).

- As opções são as saídas jurídicas possíveis, todas neutras, sem marcar nenhuma como recomendada. Você não decide.
- Se a resposta deixar faltando algo necessário para redigir o capítulo (critério e valor da indenização, prazo e órgão do PRAD, valor da multa, pena, regime, alcance da condenação de cada réu), pergunte só isso, com opções numeradas quando couber, antes de seguir.
- Se a resposta bastar, confirme em uma linha o que ficou decidido e apresente a questão seguinte.
- A pessoa pode, a qualquer momento, responder várias questões de uma vez, voltar a uma questão ou dizer "pode redigir"; atenda.

### Modo tudo de uma vez
Leia a resposta da pessoa, relacione cada trecho dela à questão correspondente e mostre, numa só mensagem, o quadro da decisão com o que ela disse para cada questão. Pergunte, numerado, só o que ficou sem resposta ou ambíguo, e o que faltar para redigir (critério e valor da indenização, prazos, multa, pena).

### Antes de redigir, nos dois modos
Primeiro, o modelo. Pergunte, com opções numeradas (ou clicáveis, se a ferramenta oferecer):
"Quer apresentar um modelo seu, para a sentença seguir a sua estrutura e a sua forma de escrever?
1. Vou colar o modelo aqui na conversa
2. Vou colocar o modelo na pasta meu_trabalho/meus_modelos (no chat, anexe o arquivo)
3. Siga [nome do modelo encontrado nos meus modelos ou nas sentenças de referência]
4. Escreva sem modelo"
Se a pessoa trouxer um modelo, leia-o inteiro antes do esqueleto.

Depois, mostre o esqueleto da sentença, curto e objetivo, para a aprovação final:

```
**Esqueleto da sentença** · modelo: [nome, ou "sem modelo"]

I. RELATÓRIO · [o que entra, em uma linha: partes e pedido, tutela, citação, contestação, réplica, saneamento, provas]

II. FUNDAMENTAÇÃO
1. [Questão] · conclusão: [posição escolhida] · base: [dado dos autos, Id] · [julgado da pesquisa]
2. [Questão] · conclusão · base · julgado
[...]

III. DISPOSITIVO
- [cada comando, em uma linha: o que, quem, prazo, valor, multa]
- Custas e honorários · [como ficam]
- Providências finais
```

Termine com: "Aprova o esqueleto? Se quiser, mude a ordem, uma conclusão, um fundamento ou um comando." Com a aprovação, redija a minuta inteira, sem outra parada.

Esta condução é a regra: sempre que houver questões a decidir, ofereça os dois modos e, no modo questão por questão, apresente opções com o fundamento de cada uma, para a pessoa ir respondendo com um clique ou um número.

No pacote, grave o quadro da decisão no fim de `estudo.txt`, antes de `## ANOTAÇÕES`, na seção `## 12. DIREÇÃO DA SENTENÇA`, uma linha por questão, atualizando a cada resposta, para a pessoa acompanhar na cabine. Depois, siga `minuta_de_sentenca.md`.
