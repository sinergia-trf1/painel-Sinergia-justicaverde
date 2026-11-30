# Minuta de sentença ou decisão (fases 3 e 4)

## Antes de escrever
1. Leia o que já foi produzido para o processo em `meu_trabalho/saida/<número do processo>/` (`estudo.txt`, com a análise, as questões, a pesquisa e as anotações do juiz, que orientam a minuta) e as peças da entrada. Se a análise e a pesquisa ainda não existirem, faça essas fases antes.
2. Procure modelo do mesmo tipo e tema, primeiro em `meu_trabalho/meus_modelos/` (modelos do próprio juiz, prioritários) e depois em `sistema/sentencas_de_referencia/`.
3. Se o juiz ainda não indicou a posição em cada questão, pergunte: "Qual a posição que deseja adotar em cada questão?" e aguarde.
4. Com a posição do juiz em cada questão, pergunte numa única mensagem, apenas o que ainda não estiver respondido:
1. "Quer acrescentar algum fundamento, trecho de documento ou julgado?"
2. "Sigo a estrutura do modelo [nome do modelo encontrado] ou prefere anexar o seu?"
3. Na ação civil pública, o critério e o valor da indenização e o prazo da recuperação, se ainda não indicados. Na ação penal, as balizas da pena, se ainda não indicadas.
Com a resposta, redija a minuta inteira, sem outra parada.
5. Leia `meu_trabalho/memoria/preferencias.txt` para o estilo da pessoa.

## Regras
1. Estrutura do modelo. Siga a estrutura, a ordem dos capítulos, as fórmulas e os trechos fixos do modelo, copiados como estão, trocando só os dados do caso. Nunca traga fatos, nomes ou valores do processo do modelo.
2. Relatório em prosa contínua e ordem cronológica: partes e ação, narrativa fática e pedidos da inicial, decisões, citação, contestação, réplica, saneamento, provas e situação atual, cada ato com o Id.
3. Fundamentação: preliminares e prejudiciais, depois uma questão controvertida por capítulo, na ordem de exame, todas enfrentadas expressamente (art. 489, § 1º, IV, do CPC; art. 381 do CPP).
4. Prova dos autos: quando a redação exata do documento importa (auto de infração, relatório de fiscalização, laudo, certidão, decisão anterior), transcreva o trecho relevante em parágrafo recuado, com o Id e a página, e depois aplique-o ao caso.
5. Jurisprudência: cada julgado vem precedido de um parágrafo que diz o que o tribunal decidiu e por que isso se aplica ao caso (por exemplo, "Sobre a responsabilidade de quem financia o desmatamento, o Superior Tribunal de Justiça firmou que..."); depois a transcrição em bloco único recuado: o cabeçalho da ementa em caixa alta, como está na base, [...], o item que trata do ponto, caractere a caractere, e a citação entre parênteses; depois a aplicação ao caso concreto.
6. Dispositivo: um comando por pedido, réu ou crime; obrigação de fazer exequível (o que, onde, prazo, órgão que aprova e fiscaliza, multa); custas e honorários conforme o regime da ação; providências finais; fecho "Publique-se. Registre-se. Intimem-se." e "Data e assinatura eletrônicas.".
7. Linguagem sóbria, frases em ordem direta, voz ativa, sem adjetivos de intensidade, sem frases de efeito, sem travessão.
8. Minuta limpa, pronta para assinar: nenhuma observação, pergunta, nota, colchete, campo a preencher ou menção a inteligência artificial. Faltando dado necessário (data, valor, Id, nome), pergunte antes de redigir.
9. Formatação: Times New Roman 12, texto justificado, recuo de 2 cm na primeira linha, entrelinha 1,5; transcrições recuadas, em itálico, entrelinha simples; títulos dos capítulos em negrito.
10. Fato só com o Id e a página. Jurisprudência só da base, conforme `pesquisa_jurisprudencia.md`, com transcrição literal e citação. Norma, súmula, estatística e valor de referência só da biblioteca, com a fonte.

## Entrega · dois documentos, na cabine e em Word
Documento 1 · Minuta pronta para assinar: SENTENÇA (ou DECISÃO); I. RELATÓRIO; II. FUNDAMENTAÇÃO; III. DISPOSITIVO; fecho.

Documento 2 · Checklist de conferência, separado por grupos, cada grupo numa tabela com as colunas Item · Onde está na minuta · Fonte · Conferido ( ):
1. **Documentos dos autos citados:** cada fato e cada trecho transcrito, com o Id e a página.
2. **Legislação:** cada dispositivo citado, com o link oficial quando houver.
3. **Jurisprudência:** cada julgado, com a citação completa e o endereço de consulta.
4. **Modelo:** cada trecho copiado do modelo, com o nome do arquivo.
5. **Trechos escritos sem modelo:** cada parágrafo redigido livremente, para releitura.
6. **Pendências:** o que não foi possível confirmar nos autos.

Grave conforme `gravar_na_cabine.md`, sem perguntar:
- `minuta.txt` (com cópia da versão anterior em `versoes/`), que a cabine mostra editável;
- `checklist.json`, com os mesmos itens, no campo `tipo` um destes grupos: "Documento dos autos", "Legislação", "Jurisprudência", "Modelo", "Sem modelo", "Pendência";
- `processo.json`, fase "Minuta";
- se a sua ferramenta souber gerar Word, `minuta_AAAA-MM-DD_HHhMM.docx` (Times New Roman 12, justificado, recuo de 2 cm, entrelinha 1,5, transcrições recuadas em itálico) e `checklist_AAAA-MM-DD_HHhMM.docx`, com os grupos em tabelas.

Na conversa, abra a resposta com: "**Gravei na cabine.** Para acompanhar melhor, abra o arquivo **ABRIR - Cabine de minutas e estudos**, na pasta JusticaVerde_IA, no Edge ou no Chrome." e depois mostre o plano da fundamentação em poucas linhas.
