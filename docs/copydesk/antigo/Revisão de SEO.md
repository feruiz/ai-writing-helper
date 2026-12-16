# Revisão de SEO

O objetivo deste documento é dizer como se faz a revisão de SEO, a última etapa antes do site (`NN-seo.md`, com o número seguinte ao último arquivo da pasta do texto). As outras etapas estão em `docs/Etapas de um texto.md`.

**A revisão de SEO escolhe os termos de busca do texto e confere se eles estão nos lugares que contam, sem reescrever o texto.** Ela parte do texto aprovado e é feita para cada idioma, porque quem busca em inglês usa outras palavras, e não a tradução das palavras em português.

**Repetir o termo pelo corpo do texto não ajuda.** A base em `~/vault/07-KnowledgePools/01-SEO/` (notas 03, 04, 05 e 08) diz que cobrir bem o assunto pesa mais do que repetir a palavra, e põe o texto "otimizado demais para palavras-chave" entre os erros comuns. Repetir também briga com o tom descritivo dos textos. O que conta é o termo estar em poucos lugares certos e o texto chamar a mesma coisa sempre pelo mesmo nome.

O que a revisão faz:

1. **Escolher, por idioma, o termo principal e dois ou três secundários**: o que alguém digitaria para chegar ao texto. Buscar cada termo e ver o que aparece; se os resultados são do mesmo tipo do texto (relato com dados, guia, notícia), o termo serve. Sem ferramenta paga não há volume de busca, então a escolha é por julgamento e pela busca.
2. **Conferir os lugares que contam.** O título vira o título da página, com " — Felipe Ruiz" no fim, e o Google mostra cerca de 60 caracteres. Os primeiros 155 caracteres do resumo (`summary` nos casos, `description` nos textos do blog) viram a descrição no Google e no LinkedIn, e o resto é cortado. Conferir também o primeiro parágrafo, um ou dois intertítulos, a descrição dos gráficos e o endereço da página.
3. **Conferir o nome das coisas**: se o texto usa sinônimos para o assunto principal, propor o termo que as pessoas buscam.
4. **Apontar os parágrafos que se sustentam sozinhos**, com o número e o contexto na mesma frase. São os trechos que os buscadores com IA citam. A revisão aponta esses parágrafos, mas não os reescreve.
5. **Conferir os links**: todos abrem, levam à fonte original (e não a uma cópia), e o texto do link diz o que há do outro lado. Link para boa fonte não atrapalha a busca, e o Google recomenda texto de link que descreva o destino; "aqui" e "neste link" desperdiçam esse lugar.

**A revisão não acrescenta fato nem frase de efeito.** Se um termo pedir conteúdo novo (por exemplo, comparar com um estudo conhecido), isso volta ao argumento como `==DECIDIR: ...==`. O endereço de uma página já publicada só muda se o ganho compensar o redirecionamento.

**A saída é `NN-seo.md`**: os termos por idioma, onde cada um aparece hoje, as mudanças propostas (antes e depois) e o que ficou de fora. As mudanças só vão para o texto depois que o autor aprova. Exemplo: `Piloto/ai-developer-productivity/08-seo.md`.

**Os termos ficam registrados no front matter, no campo `keywords`, com o termo principal em primeiro.** O `NN-seo.md` guarda os dois idiomas (`keywords:` com `pt:` e `en:`), e no site cada arquivo leva os termos do próprio idioma (`keywords:` como lista). O campo serve só de registro e não vira `<meta name="keywords">`, que o Google ignora.

**A descrição que aparece no Google e no LinkedIn não tem campo próprio.** Ela é o `summary` dos casos e o `description` dos textos do blog, os mesmos que aparecem embaixo do título na página. Por isso os primeiros 155 caracteres desse campo levam o termo principal e o número principal (passo 2).

**Umas quatro semanas depois de publicar, conferir no Search Console quais buscas mostraram o texto.** Se o termo real for outro, ajustar o título e o resumo.
