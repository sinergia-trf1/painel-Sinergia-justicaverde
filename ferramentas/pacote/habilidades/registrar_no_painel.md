# Registrar no painel

O painel (`PAINEL.html`, na raiz da pasta) mostra tudo o que está registrado no arquivo `meu_trabalho/saida/painel_registro.js`. Todo trabalho entregue é registrado ali.

## Como registrar
1. Se o arquivo `meu_trabalho/saida/painel_registro.js` não existir, crie com esta primeira linha:
   `window.JV_SAIDA = window.JV_SAIDA || [];`
2. Para cada entrega, acrescente ao final do arquivo uma nova linha, sem apagar as anteriores:
   `JV_SAIDA.push({...});`
   O objeto entre chaves é JSON válido, com estes campos:
   - `"id"`: data e hora sem espaços, ex.: "2026-12-01T10-32"
   - `"data"`: "2026-12-01 10:32"
   - `"processo"`: número do processo
   - `"classe"`: "Ação penal", "Ação civil pública", "Cumprimento de sentença" etc.
   - `"tipo"`: "Ficha", "Prescrição", "Questões", "Pesquisa", "Relatório", "Minuta" ou "Outro"
   - `"tema"`: tema ambiental em poucas palavras
   - `"resumo"`: uma ou duas frases
   - `"arquivo"`: caminho relativo à raiz da pasta, ex.: "meu_trabalho/saida/1001200-76.2023.4.01.3905/2026-12-01_ficha.md"
   - `"texto"`: o texto integral entregue, como string JSON (aspas e quebras de linha escapadas)
3. Nova versão do mesmo documento é novo registro; o painel mostra a mais recente primeiro.
4. Depois de gravar, releia a última linha do arquivo e confira que ela fecha com `});`. Só então diga que registrou.
5. Diga à pessoa que ela pode abrir `PAINEL.html` (dois cliques) para ver e copiar o texto.
