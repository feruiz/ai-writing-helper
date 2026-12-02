# Textos com dados

O objetivo deste documento é reunir o que vale a mais para os textos baseados em dados, como o `ai-developer-productivity`. Estas regras se somam a `docs/Regras de escrita.md`, e o pedido a quem escreve ou revisa um texto com dados aponta os dois arquivos.

## No argumento

- **Cada número da parte 2 diz de onde saiu e como foi contado.** As tabelas ficam em `_dados/`, o script da contagem em `script/` e os gráficos em `_images/`, todos na pasta do texto. O front matter do argumento aponta a pasta dos dados (`dados: _dados/`).
- **Uma referência externa conhecida ajuda a situar os números**, como a pesquisa DORA no texto de produtividade. Ela entra primeiro no argumento, como fato com a fonte conferida no original, e só depois vai para o texto.

## No texto

- **A metodologia fica num lugar só.** Como foi contado e por que essa medida, e não outra, ficam na mesma seção, e o começo do texto diz onde ela está.
- **O que mexe na medida fica registrado no texto, mesmo que pareça pequeno.** O pedido de entregas diárias voltou para a introdução porque muda a quantidade de commits.
- **Muitos números seguidos viram gráfico.** A descrição do gráfico (o texto alternativo da imagem) diz os números que ele mostra.
