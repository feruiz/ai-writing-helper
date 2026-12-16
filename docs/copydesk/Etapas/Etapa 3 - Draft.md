O objetivo deste documento é dizer como se escreve o rascunho a partir do argumento. Essa etapa é feita por um agente de IA.

## Como lançar

Este bloco é para quem lança o agente. O agente que estiver lendo este documento já foi lançado e pode pular para as regras.

- Agente Opus, esforço High, novo, sem a conversa e sem a memória da pasta. De contexto, ele recebe só os `CLAUDE.md` e este documento;
- Para ele subir sem a memória, rodar pelo `claude -p` com `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, a partir da pasta do Copydesk. O agente lançado de dentro da conversa recebe o índice da memória.

## Regras para o rascunho

- Só começa com o argumento aprovado na etapa 2;
- Ler o `01-Argumento` e as [[Regras]] antes de escrever. A análise da etapa 2 fica de fora: o que o autor aceitou dela já está no argumento;
- O argumento é a única fonte de conteúdo: nenhum fato, número, nome, citação ou opinião entra no texto sem estar nele;
- A afirmação e o limite entram com o mesmo alcance que têm no argumento;
- Quando faltar algo para o texto fechar, marcar com `==FALTA: ...==`. O agente não inventa;
- Não alterar o documento da etapa 1;
- Colocar o rascunho em um arquivo `03-Draft`.

## Do argumento para o texto

- **Por que importa:** abre o texto, no primeiro parágrafo. É ele que faz o leitor decidir se vai ler o resto, então o parágrafo é escrito para fisgar quem é da audiência, sem passar do alcance que tem no argumento.
- **Afirmação:** vem logo depois do por que importa, ainda na abertura.
- **Razões:** todas entram, cada uma em um bloco do texto, na ordem do argumento.
- **Provas:** entram as mais fortes de cada razão. As outras vão para "Ficou de fora".
- **Limite:** entra depois das razões, no tamanho que o rigor pede.
- **Opinião do autor:** quando o argumento tem, entra depois do limite e antes do fechamento, em um bloco só dela. Vem marcada como opinião ("eu acho", "para mim"; no tom Formal, "na avaliação do autor"), com o motivo que o argumento traz. O agente não dá a ela palavra de fato nem vai além do que o autor escreveu.
- **Fechamento:** quando o argumento tem fechamento, o texto termina com ele, no tamanho de uma dica. Sem ele, o texto termina na opinião do autor ou, sem ela, no limite. Nada de parágrafo que resume o que já foi dito.
- **Título:** o provisório, ou um melhor.

### Palavras-chave

Quando o argumento traz **palavras-chave**, o rascunho as põe em poucos lugares certos, sem repetir pelo corpo do texto: cobrir bem o assunto pesa mais do que repetir a palavra, e texto "otimizado demais para palavras-chave" é um erro comum (base em `~/vault/07-KnowledgePools/01-SEO/`, notas 03, 04, 05 e 08).

- **Título:** o termo principal perto do começo, num título de até cerca de 60 caracteres, que é o que o Google mostra.
- **Abertura:** o termo principal no primeiro parágrafo; no guia, na resposta.
- **Subtítulos:** uma variação em um ou dois deles, quando couber (na redação, que não tem subtítulo, não vale).
- **Perguntas:** cada pergunta do argumento tem um trecho que responde a ela. A pergunta pode virar subtítulo, com a resposta na primeira frase abaixo.
- **Descrição:** quando há publicação, o frontmatter traz uma descrição de até 155 caracteres que diz o que o leitor resolve e, no guia, o limite que muda a resposta, com o termo principal se couber. Ela serve para ganhar o clique.
- **Campos da página:** quando a **Publicação** lista campos, o frontmatter os preenche, com os nomes do site.
- **Texto alternativo das imagens:** descreve a imagem e só leva o termo quando a imagem mostra o assunto.

### No guia

- **Resposta:** abre o texto, nas duas primeiras frases. O guia não começa pelo problema: quem chegou pela busca já sabe qual é. A primeira frase se sustenta sozinha e fica abaixo de 30 palavras, porque é o trecho com mais chance de ser citado por um buscador.
- **Problema:** vem logo depois da resposta, curto, nas palavras de quem busca.
- **Tabela dos caminhos:** vem logo depois do problema, inteira. O leitor compara os caminhos antes de ler qualquer um. No guia que compara produtos, ela traz as linhas em que o concorrente é melhor.
- **Testado em:** uma linha perto do começo diz a data do teste, as versões das ferramentas e, se houver, o que não foi testado. É o único lugar em que o texto fala do teste.
- **Causa:** quando o argumento traz, entra antes dos caminhos, numa seção curta com subtítulo próprio.
- **Caminhos:** cada um em uma seção com subtítulo, na ordem do argumento. O subtítulo diz a ferramenta e a ação ("Copiar do modo de leitura", "Exportar pelo próprio Obsidian", "Com o Pandoc"), e não só "Caminho manual". Os passos entram todos, numerados, um por item, no imperativo. Comando, código e texto para colar vão em bloco de código, inteiros, como estão no argumento. Caminho que o argumento traz como uma frase, sem passos, continua uma frase.
- **Exemplo:** no caminho com o produto, a imagem do documento gerado e o link para o arquivo de exemplo, os dois de `_exemplo/`.
- **O que o produto enxerga:** quando o argumento traz, entra logo depois dos passos do caminho com o produto, num bloco curto: um parágrafo por pergunta (o que ele vê, o que guarda, onde fica o acesso), cada um aberto pela resposta em negrito.
- **O que não faz:** entra no caminho a que se refere, logo depois dos passos, ou numa seção própria quando vale para todos os caminhos. Um limite por parágrafo, com a afirmação na primeira frase, em negrito. A seção traz só limites: caminho ou concorrente alternativo fica na tabela e, se tiver passos, na sua própria seção.
- **Fechamento:** no guia com caminho de produto, o texto termina com o link para instalar ou abrir o produto e o arquivo de exemplo para baixar, no tamanho de uma dica. Nos outros guias, como nos outros tipos.
- **Título:** diz o problema com o termo principal.

## Características

- **Tipo:** Redação não tem subtítulos. Ensaio tem subtítulos. Guia tem um subtítulo por caminho, passos numerados e blocos de código.
- **Tamanho:** quem decide é o argumento. Com uma faixa, o texto fica dentro dela. Com Livre, o texto tem o tamanho que o conteúdo pede, sem enchimento e sem cortar o que o leitor precisa; o Google diz que não existe tamanho ideal de página (base em `~/vault/07-KnowledgePools/01-SEO/`, nota 22), e o que conta é a resposta logo no começo. Sem o campo, vale a faixa do tipo: redação de 600 a 900 palavras, ensaio de 1.500 a 2.500, guia Livre.
- **Objetivo:** ao informar, o texto relata o que as provas mostram, e a opinião do autor só entra quando o argumento traz o campo, no bloco dela. Ao convencer, o texto defende a afirmação, e a opinião aparece como opinião.
- **Tom:** Informal em primeira pessoa, Formal em terceira. O guia fala com o leitor em segunda pessoa em qualquer tom.
- **Audiência:** o texto parte do que a audiência já sabe. Termo que ela não conhece é explicado ou trocado, conforme o rigor.

## Calibragem do Rigor

### Leve

Definições: Os termos são usados sem definir
Fontes: Citadas pelo nome no corpo do texto, com link quando houver
Limite: Um parágrafo, com as ressalvas que mudam o que o leitor entende
Método: Fica fora do texto
### Apurado

Definições: Termo técnico explicado em linguagem simples para quem é de fora
Fontes: Todo fato com a fonte ao lado, que o leitor pode abrir
Limite: Todas as ressalvas do argumento
Método: Descrito em linguagem simples
### Acadêmico

Definições: Definição formal dos termos principais
Fontes: Referências completas no fim
Limite: Seção própria
Método: Seção própria
## Formato do rascunho

Modelo:

```markdown
---
Título: ...
Palavras: 0
Modelo: ...
Data: YYYYMMDD
---
# Título

Texto.

---
**Ficou de fora**
- Prova ou ressalva do argumento que não entrou, uma linha cada.
```

**Quando o rascunho é refeito, o anterior vai para `_outros-testes/`.**