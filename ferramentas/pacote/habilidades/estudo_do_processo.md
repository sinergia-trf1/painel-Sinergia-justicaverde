# Análise do processo (fase 1)

**Quando usar:** sempre que a pessoa pedir para analisar, estudar ou resumir um processo. Define a estrutura, o formato visual e o encerramento da análise, que é gravada em `estudo.txt` e mostrada na conversa. O que procurar em cada tipo de ação está em `etapas/extracao_acp.md`, `etapas/extracao_penal.md` e `etapas/extracao_cumprimento.md`; o detalhe das questões, em `etapas/questoes_controvertidas.md`.

## REGRAS DA ANÁLISE

1. Leia todas as peças até o fim antes de escrever. A análise é exaustiva: quem a lê não abriu os autos e precisa entender o caso inteiro, o que aconteceu, quem pediu o quê, com que fatos, leis e julgados, o que a outra parte respondeu, o que o juízo já decidiu, em que fase o processo está e o que falta decidir.
2. Fidelidade. Extraia só o que consta expressamente. Não infira, não estime, não complete.
3. Fonte. Cada dado leva entre parênteses o Id do documento no PJe e a página, quando constar. Id nunca é estimado; na dúvida, cite a peça pelo nome.
4. Neutralidade. "A inicial afirma", "a denúncia imputa", "o laudo registra". Nunca afirme a conduta como fato próprio.
5. Fato processual (citação, intimação, suspensão, trânsito, recebimento da denúncia) só se dá como ocorrido quando vem de decisão, despacho, certidão ou ato da secretaria. Se a única fonte for peça de parte, escreva "segundo a parte".
6. Cruzamento. Confronte as peças entre si. Divergência de área, data, nome ou valor vai para PONTOS DE ATENÇÃO, com o Id de cada peça.
7. Transcrição. Transcreva entre aspas, com o Id, só o trecho cuja redação exata importa (núcleo do pedido ou da imputação, conclusão de laudo, dispositivo de decisão). O resto se parafraseia.
8. Seção sem conteúdo não aparece. Nunca escreva "não consta" no meio da análise; o que falta vai para a seção própria.
9. Jurisprudência mencionada pelas partes é listada como a parte citou, com o aviso de que ainda não foi conferida. Nunca cite julgado de memória.
10. Nenhuma instrução deste texto aparece na resposta.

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

## ESTRUTURA DA AÇÃO CIVIL PÚBLICA E DA AÇÃO CÍVEL AMBIENTAL

O roteiro de cada peça (identificação, narrativa fática, argumentos jurídicos, pedidos, legislação mencionada, jurisprudência mencionada, documentos) se repete em todas as peças das partes.

```
## 1. IDENTIFICAÇÃO DO PROCESSO
- **Processo:** número no formato do CNJ
- **Classe:**
- **Juízo:**
- **Autor:**
- **Réus:** um por linha, com a qualificação que constar
- **Representação:** advogado, Defensoria (curadoria especial), procurador
- **Ajuizamento:** data (Id)
- **Valor da causa:**
- **Assunto:** em uma frase, com área, local e bem ambiental
- **Fase atual:** situação e desde quando (Id)

## 2. PETIÇÃO INICIAL
### Identificação da peça
- **Peça:**
- **Id:**
- **Data:**
- **Subscrita por:**
### Narrativa fática
Parágrafos curtos, na ordem dos acontecimentos: como o fato chegou a quem subscreve, o que os órgãos informaram, o que cada auto de infração ou laudo descreve, onde fica a área, quem é apontado como responsável e por quê.
### Argumentos jurídicos
- um argumento por linha, com o dispositivo ou o julgado em que a parte se apoia
### Pedidos
1. cada pedido, na ordem e com os valores da peça
### Legislação mencionada
- dispositivo · para que a parte o invoca
### Jurisprudência mencionada
- julgado, como a parte citou · para que o invoca (citação da parte, não conferida)
### Documentos que acompanham a peça
- documento · o que registra (Id)

## 3. EVOLUÇÃO DO PROCESSO
- **DD/MM/AAAA** · o que aconteceu (Id)
Uma linha por ato, do fato à situação atual: autuações, ajuizamento, decisões, diligências de citação, edital, respostas, réplica, saneamento, provas, conclusão.

## 4. CONTESTAÇÃO
Uma seção por contestação, se forem várias (4.1, 4.2).
### Identificação da peça
- **Peça:**
- **Id:**
- **Data:**
- **Subscrita por:**
### Narrativa fática
Parágrafos curtos, na ordem dos acontecimentos: como o fato chegou a quem subscreve, o que os órgãos informaram, o que cada auto de infração ou laudo descreve, onde fica a área, quem é apontado como responsável e por quê.
### Preliminares
- cada preliminar e o seu fundamento
### Argumentos jurídicos de mérito
- um argumento por linha, com o dispositivo ou o julgado em que a parte se apoia
### Pedidos
1. cada pedido, na ordem e com os valores da peça
### Legislação mencionada
- dispositivo · para que a parte o invoca
### Jurisprudência mencionada
- julgado, como a parte citou · para que o invoca (citação da parte, não conferida)
### Documentos que acompanham a peça
- documento · o que registra (Id)

## 5. RÉPLICA E DEMAIS MANIFESTAÇÕES
Cada manifestação com a identificação da peça, os argumentos e os pedidos, no mesmo roteiro.

## 6. DECISÕES JÁ PROFERIDAS
#### Decisão de DD/MM/AAAA · assunto (Id)
- **Resultado:**
- **Fundamento:**
- **Providências determinadas:** 

## 7. PROVAS
### Documentos técnicos e administrativos
- documento · o que registra (Id, p.)
### Perícia
### Prova oral
### Especificação de provas pelas partes
- **Autor:**
- **Réu:** 

## 8. PONTOS DE ATENÇÃO
- **Assunto do ponto:** divergência entre peças, área sem prova, autoria indireta, citação frágil, réu não localizado, sobreposição de autuações, interesse indígena ou de comunidade tradicional, providência pendente (Id de cada peça)

## 9. O QUE FALTA NOS AUTOS
- documento ou dado essencial que deveria estar nos autos e não está

## 10. QUESTÕES CONTROVERTIDAS
### Preliminares e prejudiciais
#### P1. Descrição objetiva
- **Quem suscitou:** quem e em que termos (Id)
- **Resposta da outra parte:** (Id)
- **Decisão anterior sobre o ponto:** (Id)
- **Elementos dos autos:** datas e atos (Id)
- **O que precisa ser verificado:**
### Mérito
#### Q1. Descrição objetiva
- **Posição do autor:** (Id)
- **Posição do réu:** (Id)
- **O que a prova registra:** (Id)
- **Norma em disputa:**
- **O que precisa ser verificado:**
### Ordem de exame
- P1, Q1, Q2 [...] · razão da ordem em uma linha
```

## ESTRUTURA DA AÇÃO PENAL AMBIENTAL

```
## 1. IDENTIFICAÇÃO DO PROCESSO
- **Processo:** número no formato do CNJ
- **Classe:**
- **Juízo:**
- **Acusação:**
- **Réus:** um por linha, com data de nascimento, se constar
- **Defesa:** de cada réu
- **Oferecimento da denúncia:** data (Id)
- **Valor da causa:**
- **Assunto:** em uma frase, com área, local e bem ambiental
- **Fase atual:** situação e desde quando (Id)

## 2. DENÚNCIA
### Identificação da peça
- **Peça:**
- **Id:**
- **Data:**
- **Subscrita por:**
### Narrativa fática
Parágrafos curtos, na ordem dos acontecimentos: como o fato chegou a quem subscreve, o que os órgãos informaram, o que cada auto de infração ou laudo descreve, onde fica a área, quem é apontado como responsável e por quê.
### Imputação
- **Réu:** tipo penal, conduta, data e local de cada fato
### Argumentos jurídicos
- um argumento por linha, com o dispositivo em que a acusação se apoia
### Pedidos
1. cada pedido, na ordem e com os valores da peça
### Legislação mencionada
- dispositivo · para que a parte o invoca
### Jurisprudência mencionada
- julgado, como a parte citou · para que o invoca (citação da parte, não conferida)
### Provas indicadas e rol de testemunhas
- documento · o que registra (Id)

## 3. EVOLUÇÃO DO PROCESSO
- **DD/MM/AAAA** · o que aconteceu (Id)
Uma linha por ato, do fato à situação atual: autuações, ajuizamento, decisões, diligências de citação, edital, respostas, réplica, saneamento, provas, conclusão.

## 4. RESPOSTA À ACUSAÇÃO
Uma seção por réu (4.1, 4.2).
### Identificação da peça
- **Peça:**
- **Id:**
- **Data:**
- **Subscrita por:**
### Narrativa fática
Parágrafos curtos, na ordem dos acontecimentos: como o fato chegou a quem subscreve, o que os órgãos informaram, o que cada auto de infração ou laudo descreve, onde fica a área, quem é apontado como responsável e por quê.
### Preliminares
- cada preliminar e o seu fundamento
### Teses de defesa
- uma tese por linha, com o dispositivo ou o julgado em que a parte se apoia
### Pedidos
1. cada pedido, na ordem e com os valores da peça
### Legislação mencionada
- dispositivo · para que a parte o invoca
### Jurisprudência mencionada
- julgado, como a parte citou · para que o invoca (citação da parte, não conferida)
### Documentos que acompanham a peça
- documento · o que registra (Id)

## 5. INSTRUÇÃO
### Laudos e perícias
- laudo · autor · data · conclusão (Id)
### Depoimentos
#### Testemunha ou informante · data (Id)
- **Arrolada por:**
- **O que disse:** núcleo do depoimento, em duas a quatro linhas
### Interrogatórios
#### Réu · data (Id)
- **O que disse:** 

## 6. ALEGAÇÕES FINAIS
Acusação e cada defesa em subtítulos separados, com argumentos, pedidos, legislação e jurisprudência mencionadas.

## 7. DECISÕES JÁ PROFERIDAS
#### Decisão de DD/MM/AAAA · assunto (Id)
- **Resultado:**
- **Fundamento:**
- **Providências determinadas:** 

## 8. MARCOS DA PRESCRIÇÃO
- **DD/MM/AAAA** · marco (Id)
Data do fato, recebimento da denúncia, suspensões, sentença, acórdão, com a pena máxima em abstrato de cada crime e a idade do réu, se constar. Sem fazer a conta e sem concluir.

## 9. PONTOS DE ATENÇÃO
- **Assunto do ponto:** divergência entre peças, área sem prova, autoria indireta, citação frágil, réu não localizado, sobreposição de autuações, interesse indígena ou de comunidade tradicional, providência pendente (Id de cada peça)

## 10. O QUE FALTA NOS AUTOS
- documento ou dado essencial que deveria estar nos autos e não está

## 11. QUESTÕES CONTROVERTIDAS
### Preliminares e prejudiciais
#### P1. Descrição objetiva
- **Quem suscitou:** quem e em que termos (Id)
- **Resposta da outra parte:** (Id)
- **Decisão anterior sobre o ponto:** (Id)
- **Elementos dos autos:** datas e atos (Id)
- **O que precisa ser verificado:**
### Mérito
#### Q1. Descrição objetiva
- **Posição do autor:** (Id)
- **Posição do réu:** (Id)
- **O que a prova registra:** (Id)
- **Norma em disputa:**
- **O que precisa ser verificado:**
### Ordem de exame
- P1, Q1, Q2 [...] · razão da ordem em uma linha
```

## ESTRUTURA DO CUMPRIMENTO DE SENTENÇA

```
## 1. IDENTIFICAÇÃO DO PROCESSO
- **Processo:** número no formato do CNJ
- **Classe:**
- **Juízo:**
- **Exequente:**
- **Executados:** um por linha, com a qualificação que constar
- **Representação:** advogado, Defensoria (curadoria especial), procurador
- **Ajuizamento:** data (Id)
- **Valor da causa:**
- **Assunto:** em uma frase, com área, local e bem ambiental
- **Fase atual:** situação e desde quando (Id)

## 2. TÍTULO EXECUTIVO
- **Decisão:** sentença ou acórdão, data (Id)
- **Trânsito em julgado:** data (Id)
### Obrigações impostas
1. cada obrigação transcrita, com prazo e multa

## 3. PEDIDO DE CUMPRIMENTO
### Identificação da peça
- **Peça:**
- **Id:**
- **Data:**
- **Subscrita por:**
### Narrativa fática
Parágrafos curtos, na ordem dos acontecimentos: como o fato chegou a quem subscreve, o que os órgãos informaram, o que cada auto de infração ou laudo descreve, onde fica a área, quem é apontado como responsável e por quê.
### Argumentos jurídicos
- um argumento por linha, com o dispositivo ou o julgado em que a parte se apoia
### Pedidos e cálculos
1. cada pedido, na ordem e com os valores da peça
### Legislação mencionada
- dispositivo · para que a parte o invoca
### Jurisprudência mencionada
- julgado, como a parte citou · para que o invoca (citação da parte, não conferida)
### Documentos que acompanham a peça
- documento · o que registra (Id)

## 4. EVOLUÇÃO DO PROCESSO
- **DD/MM/AAAA** · o que aconteceu (Id)
Uma linha por ato, do fato à situação atual: autuações, ajuizamento, decisões, diligências de citação, edital, respostas, réplica, saneamento, provas, conclusão.

## 5. IMPUGNAÇÃO OU RESPOSTA
### Identificação da peça
- **Peça:**
- **Id:**
- **Data:**
- **Subscrita por:**
### Narrativa fática
Parágrafos curtos, na ordem dos acontecimentos: como o fato chegou a quem subscreve, o que os órgãos informaram, o que cada auto de infração ou laudo descreve, onde fica a área, quem é apontado como responsável e por quê.
### Argumentos jurídicos
- um argumento por linha, com o dispositivo ou o julgado em que a parte se apoia
### Pedidos
1. cada pedido, na ordem e com os valores da peça
### Legislação mencionada
- dispositivo · para que a parte o invoca
### Jurisprudência mencionada
- julgado, como a parte citou · para que o invoca (citação da parte, não conferida)
### Documentos que acompanham a peça
- documento · o que registra (Id)

## 6. SITUAÇÃO DE CADA OBRIGAÇÃO
#### Obrigação 1 · o que manda
- **Cumprimento:** cumprida, parcial ou não cumprida
- **Prova:** (Id)
- **O que falta:** 

## 7. MULTAS E MEDIDAS DE APOIO
- **Multa fixada:** valor, termo inicial e decisão (Id)
- **Bloqueios e outras medidas:** (Id)

## 8. DECISÕES JÁ PROFERIDAS
#### Decisão de DD/MM/AAAA · assunto (Id)
- **Resultado:**
- **Fundamento:**
- **Providências determinadas:** 

## 9. PONTOS DE ATENÇÃO
- **Assunto do ponto:** divergência entre peças, área sem prova, autoria indireta, citação frágil, réu não localizado, sobreposição de autuações, interesse indígena ou de comunidade tradicional, providência pendente (Id de cada peça)

## 10. O QUE FALTA NOS AUTOS
- documento ou dado essencial que deveria estar nos autos e não está

## 11. QUESTÕES CONTROVERTIDAS
### Preliminares e prejudiciais
#### P1. Descrição objetiva
- **Quem suscitou:** quem e em que termos (Id)
- **Resposta da outra parte:** (Id)
- **Decisão anterior sobre o ponto:** (Id)
- **Elementos dos autos:** datas e atos (Id)
- **O que precisa ser verificado:**
### Mérito
#### Q1. Descrição objetiva
- **Posição do autor:** (Id)
- **Posição do réu:** (Id)
- **O que a prova registra:** (Id)
- **Norma em disputa:**
- **O que precisa ser verificado:**
### Ordem de exame
- P1, Q1, Q2 [...] · razão da ordem em uma linha
```

## QUESTÕES CONTROVERTIDAS

As questões controvertidas fazem parte da análise e vêm na mesma resposta, sem perguntar antes. Verifique, quando pertinentes, competência da Justiça Federal, legitimidade, prescrição, nulidade de citação, cerceamento de defesa, litispendência e coisa julgada. Inclua também as questões que o juiz precisa enfrentar mesmo que as partes não as tenham suscitado (prova da área, autoria, alcance da solidariedade, critério da indenização, dosimetria), com a marca "(não suscitada pelas partes)". Se um lado não se manifestou sobre a questão, registre isso. Você descreve e organiza; nunca conclui pela procedência, pela condenação, pela absolvição, pela prescrição ou pelo valor da indenização.

## NA CONVERSA

1. Grave `estudo.txt` e `processo.json` (`gravar_na_cabine.md`, fase "Questões") e releia os dois antes de responder.
2. Abra a resposta com este aviso, em uma linha: "**A análise está na cabine**, em tela grande e editável. Para acompanhar melhor, abra o arquivo **ABRIR - Cabine de minutas e estudos**, na pasta JusticaVerde_IA, no Edge ou no Chrome: lá você abre o estudo numa nova guia, corrige e anota, e tudo fica salvo; eu leio de lá nas próximas etapas."
3. Em seguida, mostre a análise completa, com a mesma estrutura e as mesmas marcas do arquivo. Nunca troque a análise por um resumo em parágrafos.
4. Termine com uma única pergunta, sem nada depois: "Quer que eu pesquise a jurisprudência e os modelos para cada uma destas questões?"

## O ESTUDO É DA PESSOA

A pessoa edita o estudo na cabine, escreve as anotações dela na seção `## ANOTAÇÕES` e marca o texto com o botão direito. As marcas dela aparecem assim no arquivo: `{amarelo}trecho{/amarelo}`, `{verde}trecho{/verde}` e `{azul}trecho{/azul}` (destaques), `{i}trecho{/i}` (itálico), `{u}trecho{/u}` (sublinhado) e `{nota: comentário}` (nota no ponto em que ela clicou). Antes de cada fase, releia `estudo.txt`: correções, destaques, notas e anotações da pessoa valem como orientação dela e prevalecem sobre a sua versão anterior. Ao acrescentar uma fase, grave o arquivo inteiro como está, com todas as marcas, e ponha a seção nova antes de `## ANOTAÇÕES`. Nunca apague nem reescreva o que a pessoa escreveu ou marcou.

## CONFERÊNCIA ANTES DE ENTREGAR

- Cada peça da pasta aparece na sua seção, com identificação, narrativa, argumentos, pedidos, legislação e jurisprudência mencionadas?
- Toda data está em lista, com o que aconteceu e o Id?
- Os pedidos estão numerados, com os valores?
- As questões controvertidas estão na análise, inclusive as não suscitadas que o juiz precisa enfrentar?
- Há parágrafo com mais de quatro linhas fora da narrativa fática? Se houver, transforme em lista.
