# Painel Sinergia · Justiça Verde

Jurisprudência ambiental para ferramentas de IA e prompts de análise de processo, do Projeto Sinergia para o Justiça Verde (TRF1).

Página: https://sinergia-trf1.github.io/painel-Sinergia-justicaverde/

- `baixar/base-justica-verde.zip`: base em pasta, com um arquivo de instruções na raiz (CLAUDE.md e AGENTS.md) e um LEIA-ME.txt.
- `baixar/base-justica-verde-por-tema.zip`: um arquivo de texto por tema, abaixo de 500 mil palavras cada.
- `dados/`: ementas do STJ e do TRF1 e textos das sentenças do projeto, usados pelo buscador da página.
- `modelos/sentencas/`: 627 sentenças, decisões e despachos do Projeto Justiça Verde em texto integral, como publicados no PJe; índice em `modelos/INDICE_SENTENCAS.txt`.
- `ferramentas/sentencas/`: extração (com OCR das cópias digitalizadas), organização e publicação das sentenças do projeto.
- `ferramentas/`: `recorte.py` (recorte dos dois tribunais) e `construir_base.py` (pacotes, citação e dados da página).

Fontes: Portal de Dados Abertos do Superior Tribunal de Justiça e base de jurisprudência do Tribunal Regional Federal da 1ª Região. O texto das ementas é o da fonte. A seleção e a distribuição por tema são feitas por vocabulário e devem ser conferidas no inteiro teor antes de citar.

Página de trabalho, sem caráter oficial. Este repositório contém apenas jurisprudência pública e prompts.
