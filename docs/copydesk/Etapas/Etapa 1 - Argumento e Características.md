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
- **Caminhos:** cada jeito de resolver é uma razão. Primeiro o caminho manual (o recurso nativo da ferramenta, outra ferramenta, um trecho de código), depois o caminho com o produto, quando houver. Cada caminho traz os passos, e cada passo traz a prova: a documentação da ferramenta, com a fonte, ou o arquivo gerado em `_exemplo/`.
- **O que não faz:** o que cada caminho, e o produto em especial, não resolve, quando isso muda a resposta. Faz o papel do limite.
- **Fonte do produto:** o documento que diz o que o produto faz. Toda afirmação sobre o produto confere com ele.
- **Testado em:** a data em que os passos foram seguidos e a versão de cada ferramenta usada. Passo a passo envelhece, e o texto mostra essa data.
- **Fechamento:** (opcional) o próximo passo de quem seguiu o guia.

**Guia que compara produtos traz uma tabela com os mesmos critérios para todos**, incluindo as linhas em que o concorrente é melhor. Cada célula tem fonte ou prova, como um passo.

Antes de passar para a análise, quem pede roda o produto e guarda em `_exemplo/`, na pasta da criação, o arquivo de entrada, o documento gerado e uma imagem ou PDF do resultado, que o agente da análise consegue abrir.

Modelo:

```markdown
**Problema:**
...

**Resposta:**
...

**Caminhos**
1. Caminho manual: ...
   1. Passo: ... (fonte: ...)
   2. Passo: ... (fonte: ...)
2. Caminho com o produto: ...
   1. Passo: ... (prova: `_exemplo/...`)

**O que não faz:**
...

**Fonte do produto:**
...

**Testado em:**
Data; ferramenta e versão, uma por linha

**Fechamento:**
...
```

## Características

O frontmatter do documento de argumento traz as definições da criação:

- **Tipo:** Redação | Ensaio | Guia
- **Objetivo:** Informar (quando a afirmação é um fato, com dados) | Convencer (quando a afirmação é uma opinião) | Entreter
- **Tom:** Informal (primeira pessoa) | Formal (terceira pessoa). No guia, o texto fala com o leitor em segunda pessoa, e o tom só muda o registro
- **Título:** provisório
- **Audiência:** público-alvo da criação
- **Rigor**: Leve (ex. post de blog) | Apurado (como uma matéria ou relatório técnico) | Acadêmico (como um artigo)
- **Idiomas:** o idioma do texto, que é sempre pt-br primeiro, e as versões em outros idiomas, se houver (ex. `pt-br, en`). Cada idioma além do primeiro passa pela etapa 5
- **Mídias:** (opcional) as redes em que o texto será divulgado, com o idioma de cada uma (ex. `X (en), LinkedIn pessoal (pt-br)`). As regras de cada rede ficam em `docs/Mídias/`, e o texto passa pela etapa 6
- **Publicação:** (opcional) onde o texto vai ser publicado (ex. site do produto) e, se a página pedir, os campos que ela usa, com os nomes do site (ex. `title`, `description`, `pubDate`). O rascunho e as versões preenchem esses campos no frontmatter
- **Palavras-chave:** (quando há publicação; um texto que vive da distribuição, como um de opinião, pode vir sem) por idioma, o termo principal primeiro e depois as variações. É o que a pessoa digita para chegar ao texto
- **Perguntas:** (opcional) por idioma, as perguntas vizinhas que o texto precisa responder

**A pesquisa de busca é de quem pede, e chega pronta no argumento.** Escolher as palavras-chave, ver quem ocupa a busca e decidir que página do site é dona de cada termo é trabalho do projeto que pede o texto, que conhece o site. O Copydesk não escolhe nem refina palavras-chave: o rascunho põe as que vieram nos lugares que contam, e a revisão confere.

Exemplo de frontmatter com publicação:

```yaml
Publicação: site do produto, em /how-to/ (campos: title, description, pubDate)
Palavras-chave:
  pt-br: [obsidian para google docs, markdown para google docs]
  en: [obsidian to google docs, markdown to google docs with formatting]
Perguntas:
  en: [how do i keep formatting when pasting markdown into google docs?]
```
