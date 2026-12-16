O objetivo deste documento é dizer como se revisa o rascunho. Essa etapa é feita por um agente de IA, com uma medida de leitura feita por script.

## Como lançar

Este bloco é para quem lança o agente. O agente que estiver lendo este documento já foi lançado e pode pular para as regras.

- Agente Opus, esforço High, novo, sem a conversa e sem a memória da pasta. De contexto, ele recebe só os `CLAUDE.md`, este documento e a saída do script de leitura. O agente que escreveu o rascunho não faz a revisão;
- Para ele subir sem a memória, rodar pelo `claude -p` com `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, a partir da pasta do Copydesk. O agente lançado de dentro da conversa recebe o índice da memória;
- Antes de lançar, rodar `node ~/Projects/ai-writing-helper/scripts/leitura.mjs "<pasta da criação>/03-Draft.md"` e colar a saída no pedido. O agente usa os números do script, sem refazer a conta.

## Regras para a revisão

- Ler o `01-Argumento`, o `03-Draft` e as [[Regras]] antes de revisar. A análise da etapa 2 fica de fora: o que o autor aceitou dela já está no argumento;
- Revisar do ponto de vista da audiência;
- A revisão tem três partes, nesta ordem: fidelidade ao argumento, construção do texto e leitura;
- O agente só aponta. Cada ponto traz o trecho, o problema e, quando couber, o caminho da correção em uma frase. A reescrita fica para depois da revisão;
- Não alterar os documentos das etapas 1 e 3;
- Atribuir uma severidade a cada ponto levantado e dar o veredito (ver "Severidade e veredito");
- Colocar a revisão em um arquivo `04-Revisão do Draft`.

## Parte 1: Fidelidade ao argumento

Esta parte confere se o rascunho cumpriu o que a etapa 3 pediu.

1. O **por que importa** abre o texto, no primeiro parágrafo, com o mesmo alcance do argumento? Lendo só esse parágrafo, o leitor da audiência quer ler o resto?
2. A **afirmação** vem logo depois do por que importa, ainda na abertura, com o mesmo alcance do argumento? Palavras como "todo", "sempre", "a maioria" e "prova" entraram ou saíram no caminho?
3. Todas as **razões** entraram, cada uma em um bloco, na ordem do argumento?
4. Cada fato, número, nome e citação do texto está no argumento? Conferir um a um: o número é o mesmo, mede a mesma coisa e vem com a mesma fonte.
5. O **limite** entrou depois das razões, com as ressalvas que o rigor pede? Alguma ressalva ficou mais branda no texto do que no argumento?
6. A **opinião do autor**, quando o argumento tem, entrou depois do limite e antes do fechamento, em um bloco só dela e marcada como opinião? Alguma frase dela virou fato ("é feio" no lugar de "eu acho feio")? Há opinião no texto que o argumento não traz?
7. O **fechamento** promete só o que o argumento promete? O texto termina nele ou, sem fechamento, na opinião do autor ou no limite, sem parágrafo de resumo?
8. As **características** foram respeitadas? Tamanho conforme o campo **Tamanho** (ou a faixa do tipo, sem ele), subtítulos conforme o tipo, opinião conforme o objetivo, pessoa do verbo conforme o tom, definições, fontes e método conforme o rigor.
9. O texto cumpre cada uma das [[Regras]]? Citar a regra quebrada e o trecho.
10. O **"Ficou de fora"** lista tudo o que não entrou? Alguma prova mais forte do que as que entraram foi parar lá?
11. Sobrou marca `==FALTA==` no texto?
12. Quando o argumento traz **palavras-chave**: o termo principal está no título e na abertura? As **perguntas** têm resposta no texto? Algum termo foi repetido pelo corpo do texto só por ser palavra-chave? A descrição tem até 155 caracteres e diz o que o leitor resolve?
13. No guia: quem segue só o caminho manual resolve o problema? É o que separa o guia útil da página que existe para levar ao produto. A resposta está nas duas primeiras frases? Todos os passos do argumento entraram, na mesma ordem, numerados e no imperativo? A imagem e o arquivo de exemplo estão no texto e existem em `_exemplo/`? A tabela dos caminhos vem logo depois do problema, e cada alternativa tem a sua linha? Algum caminho com passos está sem teste na tela? Alguma frase fala do argumento ou de como o teste foi feito ("os passos 3 a 6 seguem a ajuda do Google", "não gravei essa tela") em vez de falar com o leitor? Cumpre as regras para guias das [[Regras]]?

O tamanho do item 8 é o do texto inteiro, com as citações em bloco, e vem do script. Com uma faixa, texto fora dela é ponto de severidade alta. Com **Tamanho** Livre, o número nunca reprova: texto curto que resolve está certo, e a revisão só aponta até três trechos que podem sair sem o leitor perder nada (no guia, sem perder nenhum passo), quando houver.

## Parte 2: Construção do texto

Esta parte olha o texto como o leitor da audiência vai ler, sem o argumento ao lado.

1. Cada parágrafo trata de uma ideia só? A primeira frase diz qual é?
2. Lendo só a primeira frase de cada parágrafo, o leitor entende o caminho do texto?
3. Cada parágrafo se liga ao anterior, ou o leitor precisa adivinhar por que o assunto mudou?
4. Alguma frase precisa ser lida duas vezes? Costuma acontecer com sujeito longe do verbo, com muita intercalada e com duas informações novas na mesma frase.
5. A mesma coisa tem o mesmo nome do começo ao fim do texto?
6. Há termo que a audiência não conhece e que o texto não explica nem troca?
7. Cada número vem com o que ele mede: de quê, em quê e comparado com quê?
8. Há frase ou parágrafo que pode sair sem o leitor perder nada? Alguma informação aparece duas vezes?
9. O título diz do que o texto trata?

Liberdade para fazer outros questionamentos.

## Parte 3: Leitura

O script mede o tamanho das frases e das palavras do rascunho. A conta é o teste de Flesch-Kincaid na versão adaptada ao português (Moreno e outros, "ALT: um software para análise de legibilidade de textos em Língua Portuguesa", 2022). A saída traz:

- **Ano escolar:** quantos anos de estudo o leitor precisa para ler o texto com conforto. O número sobe com frases longas e com palavras longas;
- **Parágrafos:** o ano escolar de cada parágrafo, para achar os que puxam o número para cima;
- **Frases longas:** as frases com 30 palavras ou mais.

As citações em bloco ficam fora da medida, porque o texto delas não é do autor.

Teto do ano escolar, conforme o rigor. São valores de partida, a calibrar com as criações do piloto:

- **Leve:** 9
- **Apurado:** 12
- **Acadêmico:** sem teto; o número só é registrado

Como a medida entra na revisão:

- Texto acima do teto vira um ponto de severidade média, que diz quais parágrafos puxam o número;
- O agente lê cada frase longa da lista. Ela vira ponto quando custa ao leitor. Frase que é longa por carregar o nome de uma obra, de uma pessoa ou de uma fonte fica como está;
- Parágrafo com ano escolar bem acima dos outros merece uma segunda leitura, mesmo com o texto abaixo do teto;
- A medida olha só o tamanho. Um texto abaixo do teto ainda pode estar confuso, e isso é assunto da parte 2;
- A medida sozinha nunca reprova um rascunho;
- Picar frases só para baixar o número piora o texto. A correção vale para a frase que custa ao leitor.

## Severidade e veredito

A pergunta que define a severidade: se o texto for publicado como está, o que acontece?

- **Crítica:** o leitor recebe o que o argumento não diz: afirmação ou limite com outro alcance, fato, número, nome ou citação que não está no argumento ou não confere com ele, ou opinião que não está no argumento ou que aparece como fato.
- **Alta:** o texto descumpre o que foi definido: razão ou ressalva que deveria ter entrado e ficou de fora, característica desrespeitada, regra das [[Regras]] quebrada, marca `==FALTA==` pendente.
- **Média:** o texto é fiel ao argumento, mas o leitor da audiência tropeça: parágrafo com duas ideias, frase que pede releitura, termo sem explicação, ano escolar acima do teto.
- **Leve:** ajuste de redação que não muda o que o leitor entende.

**Aprovado** é o rascunho sem ponto de severidade alta ou crítica; com um deles, é **Reprovado**.

## Formato da revisão

A revisão não passa da metade do tamanho do rascunho. Para caber:

- Pontos de severidade crítica e alta entram todos, com até três frases cada.
- Médios: no máximo cinco, com até duas frases cada. Leves: no máximo três, com uma frase cada. Se houver mais, ficam os que mais mudam o texto.
- Da conferência de fatos, números e citações, só entra o que não confere.
- Cada ponto diz onde está (o parágrafo ou a parte do argumento) e cita o trecho em poucas palavras, entre aspas.
- A revisão não repete o rascunho nem traz o texto reescrito.
- O que o autor precisa escolher entra marcado com `==DECIDIR: ...==`.
- A letra de cada ponto é a severidade (C, A, M, L), seguida de um número.

Modelo:

```markdown
---
Veredito: Aprovado | Reprovado
Crítica: 0
Alta: 0
Média: 0
Leve: 0
Palavras: 0
Ano escolar: 0
Modelo: ...
Data: YYYYMMDD
---
**Veredito:** uma ou duas frases.

**Pontos**
- **C1 · Afirmação:** "trecho" ...
- **A1 · Regras:** "trecho" ...
- **M1 · Parágrafo 4:** "trecho" ... ==DECIDIR: ...==
- **L1 · Título:** ...

**Conferência:** quantos fatos, números e citações do rascunho foram conferidos contra o argumento e quais não conferem.

**Leitura:** o ano escolar e o teto do rigor, os parágrafos mais difíceis e quantas frases longas há.
```

## Depois da revisão

- **Aprovado:** o texto segue para a leitura final do autor. Os pontos médios e leves ficam a critério dele. Depois da leitura, segue para as etapas 5 e 6, conforme as características.
- **Reprovado:** os pontos de severidade alta e crítica são corrigidos no rascunho. O rascunho anterior vai para `_outros-testes/`.

**Depois de uma correção grande do rascunho, a revisão é refeita por um agente novo, sem contexto.** A revisão anterior vai para `_outros-testes/`.
