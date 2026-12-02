# Regras de escrita

O objetivo deste documento é reunir as regras de escrita que valem para todo texto do Copydesk, em qualquer estilo. É o guia central: os guias de estilo herdam dele. As regras valem para o rascunho e para todas as etapas depois dele (Humanizer, simplificação, revisão, SEO). Saíram do texto `ai-developer-productivity`, entre 30/11 e 02/12/2026.

**Os guias de estilo trazem a seção "As regras" inteira, e ela vence o guia quando os dois brigam.** O `Piloto/build-candidates.mjs` copia essa seção para o começo de cada guia, então uma regra nova vale para todos os estilos sem mexer em guia por guia. Ao mudar a seção, gerar os guias de novo, dentro de `Piloto/`:

```
node build-candidates.mjs candidatos
node build-candidates.mjs candidatos-com-exemplos columnist,explainer,fan,technical --examples
```

Nas etapas que não usam guia de estilo (Humanizer, simplificação, revisão), o pedido ao agente aponta este arquivo. Num texto com dados, valem também as regras de `docs/Textos com dados.md`.

## As regras

- **Tom descritivo, mesmo no colunista.** O texto é relato com dados e reflexões, sem querer provar nada. Nada de frase curta de efeito nem de aforismo no começo ou no fim do parágrafo ("That matters.", "Commits bend too.", "That was housekeeping."): toda frase traz um fato ou uma ligação entre fatos.
- **Nada de correctio, o que as listas de sinais de texto de IA chamam de paralelismo negativo.** É negar uma coisa para depois afirmar outra: "não é X, é Y", "não só X, mas Y". O texto cria uma expectativa que o leitor não tinha só para derrubá-la. A regra vale também quando a negação e a correção estão em frases separadas: "The curve didn't climb. It jumped, twice." escapou da regra do guia justamente por estar em duas frases. Escreva o que aconteceu: "a curva subiu em dois momentos, e cada um levou a equipe a um novo patamar".
- **Simplificar é tirar ruído e deixar sinal, e não explicar para leigo.** Não explicar o que o leitor já sabe (commit, pull request, Claude Code). Tirar o número ou detalhe que levanta uma pergunta que o texto não responde: "as ferramentas geraram 587 alertas e eu abri 491" faz o leitor perguntar pelos outros 96, e virou "transformei os alertas de duas ferramentas em 491 tarefas pequenas". Nome de ferramenta que não importa para o argumento sai. Data exata só quando o dia importa ("no fim de março", e não "na semana de 23 de março"). Tudo no texto tem que estar lá por um motivo.
- **O intertítulo diz o que aconteceu.** "A chegada do Claude Code", e não "The first change, in March": ordinal com data não diz nada, e a vírgula antes da data é padrão de texto de IA. A primeira frase da seção também não serve só para dar a data.
- **No máximo uma metáfora por texto, de preferência num intertítulo, e só se a imagem carregar o argumento sem distorcer.** "Fuel for the engine" e "Pondo a casa em ordem" funcionaram; "uma avalanche de tarefas" dava a ideia de soterrar a equipe. Ao sugerir, oferecer opções numa tabela, com o que cada imagem passa.
- **O texto não encena objeção nem tenta tapar todos os furos.** Nada de leitor cético imaginário, de "a objeção mais forte" ou de "não tenho como provar". O texto diz a mensagem, mostra os dados com rigor e cita em poucas linhas os outros fatores que mudaram junto. Crítica do leitor é bem-vinda: o fechamento convida a conversa e não dá conselho.
- **Sem autoelogio, nem disfarçado.** "And I created most of them myself" pede elogio e não acrescenta nada ao argumento.
- **Não afirmar causa que os dados não mostram.** Quando a leitura é do autor, o texto diz isso ("na minha leitura") e diz o que mais pode explicar o número, mesmo que o guia de estilo peça certeza. "Isso me dá uma pista de como trabalhar daqui para a frente" saiu porque os dados não sustentavam a pista.
