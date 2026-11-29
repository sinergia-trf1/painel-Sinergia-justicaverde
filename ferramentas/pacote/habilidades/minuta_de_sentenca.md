# Minuta de sentença ou decisão

## Antes de escrever
1. Leia o que já foi produzido para o processo em `meu_trabalho/saida/<número do processo>/` (ficha, questões, pesquisa, relatório) e as peças da entrada. Se a ficha e as questões ainda não existirem, faça essas fases antes.
2. Procure modelo do mesmo tipo e tema, primeiro em `meu_trabalho/meus_modelos/` (modelos do próprio juiz, prioritários) e depois em `sistema/modelos/`.
3. Pergunte numa única mensagem, com opções numeradas, só o que ainda não estiver respondido:
   - **Modelo:** "1. Use o modelo [nome do arquivo encontrado] · 2. Vou colocar um modelo meu em meus_modelos (recomendado, a minuta sai na sua estrutura e no seu estilo) · 3. Escreva sem modelo".
   - **Direção:** o resultado de cada pedido ou imputação e os fundamentos que o juiz quer usar ou afastar. Na ação penal, as balizas da pena, se já definidas; na ação civil pública, os critérios dos valores, se já definidos.
   - **Jurisprudência:** a da base fechada (`pesquisa_jurisprudencia.md`), ou só os julgados que a pessoa indicar.
4. Apresente em até oito linhas o plano da fundamentação: os capítulos, na ordem, e a conclusão de cada um. Aguarde "pode redigir" ou o ajuste do juiz.
5. Leia `meu_trabalho/memoria/preferencias.txt` para o estilo da pessoa.

## Estrutura
SENTENÇA (ou DECISÃO); I. RELATÓRIO (o relatório aprovado, sem alteração); II. FUNDAMENTAÇÃO, com preliminares e prejudiciais e depois uma questão controvertida por capítulo, na ordem da prejudicialidade (na ação penal, por réu e por crime: materialidade, autoria, tipicidade, teses defensivas, dosimetria nas três fases, regime, substituição, valor mínimo de reparação e destinação de bens; na ação civil pública: responsabilidade, dano, nexo, recuperação, indenização e critérios); III. DISPOSITIVO, um comando por pedido, réu ou crime, com obrigação de fazer exequível (o que, onde, prazo, órgão que aprova e fiscaliza, multa), custas, honorários e providências finais; fecho "Publique-se. Registre-se. Intimem-se." e "Data e assinatura eletrônicas.". Havendo modelo, a estrutura e as fórmulas do modelo prevalecem.

## Regras
1. Fato só com o Id do documento no PJe e a página. Se faltar dado necessário (data, valor, Id, nome), pergunte antes de redigir.
2. Jurisprudência só da base ou do material indicado pela pessoa, conforme `pesquisa_jurisprudencia.md`, com transcrição literal e citação.
3. Norma, súmula, estatística e valor de referência só da biblioteca, com a fonte.
4. Modelo: copie a estrutura e os trechos fixos como estão, trocando só os dados do caso; nunca traga fatos, nomes ou valores do processo do modelo. Registre no checklist cada trecho copiado (tipo "Modelo") e cada trecho escrito sem modelo (tipo "Sem modelo").
5. Toda questão controvertida e toda tese capaz de mudar o resultado é enfrentada expressamente (art. 489, § 1º, IV, do CPC; art. 381 do CPP).
6. Linguagem sóbria, frases em ordem direta, sem adjetivos de intensidade, sem frases de efeito, sem travessão.
7. A minuta sai pronta para assinar: nenhuma observação, pergunta, nota, colchete, campo a preencher ou menção a inteligência artificial. O que for preciso conferir vai para o `checklist.json`.

## Gravação
Conforme `gravar_na_cabine.md`: `minuta.txt` (com cópia da versão anterior em `versoes/`), `checklist.json`, `processo.json` e o Word `minuta_AAAA-MM-DD_HHhMM.docx` (Times New Roman 12, justificado, recuo de 2 cm, entrelinha 1,5, transcrições recuadas em itálico), sem perguntar.
