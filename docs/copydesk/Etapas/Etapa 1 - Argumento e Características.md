O objetivo deste documento é dizer o que o documento de argumento deve conter. Essa etapa é feita por quem pede a criação: uma pessoa ou um agente que usa o Copydesk. Nos documentos das etapas, "autor" é quem pede.

**Quando quem pede é um agente, ele segue as mesmas regras de uma pessoa.** Cada fato vem com a fonte, e o que ele não sabe fica marcado com `==FALTA: ...==`. Ele só escreve a opinião do autor quando a pessoa para quem trabalha a deu, com as palavras dela.
## Argumento

O argumento tem estas partes, nesta ordem:

- **Afirmação:** uma única ideia, tese ou fato, escrita em uma ou duas frases. 
- **Por que importa:** por quê o leitor deveria se importar com isso?
- **Razões:** por que a afirmação é verdadeira.
- **Provas:** Os fatos que sustentam as razões, cada um com a fonte de onde saiu.
- **Limite:** onde a afirmação não vale.
- **Opinião do autor:** (opcional) o que o autor acha ou sente sobre o assunto, escrito como opinião ("eu acho", "para mim"). Dispensa prova e fonte. Traz o motivo e, se houver, um exemplo. Fica fora da afirmação e das razões.
- **Fechamento:** (opcional) o que o leitor pode fazer com a informação: uma dica ou um próximo passo. Fica fora da afirmação. Se trouxer um fato, ele vem com a fonte.

Caveats:

- Quando o objetivo é convencer, a afirmação precisa ser contestável: se nenhuma pessoa sensata discordaria dela, ela é óbvia demais.
- Quando o objetivo é informar, afirmação, limite, razões e provas costumam bastar.
- A opinião do autor cabe em qualquer objetivo. Ao informar, ela fica separada dos fatos e vem depois deles.

Modelo:

```markdown
**Afirmação:**
...

**Por que importa:**
...

**Razões**
1. Razão: ...
   - Prova: ... (fonte: ...)
2. Razão: ...
   - Prova: ... (fonte: ...)

**Limite:**
...

**Opinião do autor:**
...

**Fechamento:**
... (fonte: ...)
```

## Argumento de guia

O guia ensina a resolver um problema. O que o sustenta são os caminhos e os passos, e a prova de cada passo do produto é o arquivo que o produto gerou. As partes do guia correspondem às do argumento, para que as etapas seguintes funcionem igual:

- **Problema:** o que a pessoa quer resolver, nas palavras de quem busca. Faz o papel do por que importa.
- **Resposta:** a resposta ao problema em duas frases. Faz o papel da afirmação.
- **Causa:** (opcional) por que o problema acontece, em três ou quatro frases, com a fonte. Entra quando saber a causa ajuda o leitor a escolher o caminho.
- **Caminhos:** cada jeito de resolver é uma razão. Primeiro a tentativa mais comum de quem tem o problema (copiar e colar, abrir direto no outro programa), mesmo quando ela falha, com o que chega e o que se perde; depois o caminho manual (o recurso nativo da ferramenta, outra ferramenta, um trecho de código); por último o caminho com o produto, quando houver. Cada caminho traz os passos, e cada passo traz a fonte (a documentação da ferramenta) ou o arquivo gerado em `_exemplo/`.
- **Tabela dos caminhos:** quando há dois caminhos ou mais, uma tabela com um caminho por linha e as mesmas colunas para todos: o que você faz, o que chega e o que não chega. Cada célula tem fonte ou prova, como um passo.
- **O que o produto enxerga:** (quando o caminho com o produto pede login ou permissão) o que o produto consegue ver, o que ele guarda e onde fica o acesso, conferido com a fonte do produto.
- **O que não faz:** o que cada caminho, e o produto em especial, não resolve, quando isso muda a resposta. Um limite por item. Faz o papel do limite.
- **Fonte do produto:** o documento que diz o que o produto faz. Toda afirmação sobre o produto confere com ele.
- **Testado em:** a data em que os passos foram seguidos na tela, a versão de cada ferramenta usada e, se houver, o que não foi testado. Passo a passo envelhece, e o texto mostra essa data.
- **Fechamento:** o próximo passo de quem seguiu o guia. No guia com caminho de produto, é obrigatório e traz o link para instalar ou abrir o produto e o arquivo de exemplo para baixar. Nos outros guias, é opcional.

**Guia que compara produtos usa a tabela com os critérios da comparação**, os mesmos para todos, incluindo as linhas em que o concorrente é melhor.

**Caminho com passos é testado na tela, ou cai para uma frase.** Antes da análise, alguém segue na tela cada caminho que o guia ensina passo a passo, a tentativa comum incluída, e guarda o resultado em `_exemplo/`. Caminho que ninguém testou entra no argumento como uma frase, com a fonte e sem passos, e o **testado em** diz que ele não foi testado. Quando quem pede é um agente e não consegue fazer o teste, ele escreve o roteiro dos cliques e manda para a pessoa para quem trabalha junto com o argumento, e não depois da análise.

**Código ou configuração que o leitor vai copiar entra inteiro no argumento**, igual ao do arquivo de exemplo, e não só a parte que o passo comenta.

Antes de passar para a análise, quem pede guarda em `_exemplo/`, na pasta da criação, o arquivo de entrada e o resultado de cada caminho testado: o documento gerado e uma imagem ou PDF que o agente da análise consegue abrir. Os arquivos do teste na tela começam com `tela-`.

Modelo:

```markdown
**Problema:**
...

**Resposta:**
...

**Causa:**
... (fonte: ...)

**Caminhos**
1. Tentativa comum: ...
   - Chega: ... Não chega: ... (prova: `_exemplo/tela-...`)
2. Caminho manual: ...
   1. Passo: ... (fonte: ...)
   2. Passo: ... (fonte: ...)
   - Resultado: `_exemplo/tela-...`
3. Caminho com o produto: ...
   1. Passo: ... (prova: `_exemplo/...`)

**Tabela dos caminhos**
| Caminho | O que você faz | O que chega | O que não chega |
|---|---|---|---|
| ... | ... | ... (prova: ...) | ... (prova: ...) |

**O que o produto enxerga:**
... (fonte do produto: ...)

**O que não faz:**
- ...
- ...

**Fonte do produto:**
...

**Testado em:**
Data; ferramenta e versão, uma por linha; o que não foi testado na tela

**Fechamento:**
Link para instalar ou abrir o produto; arquivo de exemplo para baixar
```

## Características

O frontmatter do documento de argumento traz as definições da criação:

- **Tipo:** Redação | Ensaio | Guia
- **Objetivo:** Informar (quando a afirmação é um fato, com dados) | Convencer (quando a afirmação é uma opinião) | Entreter
- **Tom:** Informal (primeira pessoa) | Formal (terceira pessoa). No guia, o texto fala com o leitor em segunda pessoa, e o tom só muda o registro
- **Título:** provisório
- **Audiência:** público-alvo da criação
- **Rigor**: Leve (ex. post de blog) | Apurado (como uma matéria ou relatório técnico) | Acadêmico (como um artigo)
- **Tamanho:** (opcional) Livre | uma faixa em palavras (ex. `600 a 900`). Livre quer dizer que o texto tem o tamanho que o conteúdo pede, sem piso nem teto, o que costuma servir ao texto feito para a busca. Sem o campo, vale a faixa do tipo, descrita na etapa 3
- **Idiomas:** o idioma do texto, que é sempre pt-br primeiro, e as versões em outros idiomas, se houver (ex. `pt-br, en`). Cada idioma além do primeiro passa pela etapa 5
- **Mídias:** (opcional) as redes em que o texto será divulgado, com o idioma de cada uma (ex. `X (en), LinkedIn pessoal (pt-br)`). As regras de cada rede ficam em `docs/Mídias/`, e o texto passa pela etapa 6
- **Publicação:** (opcional) onde o texto vai ser publicado (ex. site do produto) e, se a página pedir, os campos que ela usa, com os nomes do site (ex. `title`, `description`, `pubDate`). O rascunho e as versões preenchem esses campos no frontmatter
- **Palavras-chave:** (quando há publicação; um texto que vive da distribuição, como um de opinião, pode vir sem) por idioma, o termo principal primeiro e depois as variações. É o que a pessoa digita para chegar ao texto
- **Perguntas:** (opcional) por idioma, as perguntas vizinhas que o texto precisa responder

**A pesquisa de busca é de quem pede, e chega pronta no argumento.** Escolher as palavras-chave, ver quem ocupa a busca e decidir que página do site é dona de cada termo é trabalho do projeto que pede o texto, que conhece o site. O Copydesk não escolhe nem refina palavras-chave: o rascunho põe as que vieram nos lugares que contam, e a revisão confere.

Exemplo de frontmatter com publicação:

```yaml
Tamanho: Livre
Publicação: site do produto, em /how-to/ (campos: title, description, pubDate)
Palavras-chave:
  pt-br: [obsidian para google docs, markdown para google docs]
  en: [obsidian to google docs, markdown to google docs with formatting]
Perguntas:
  en: [how do i keep formatting when pasting markdown into google docs?]
```
