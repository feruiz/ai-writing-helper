O objetivo deste documento é dizer como se faz a análise do argumento e suas características. Essa etapa é feita por um agente de IA.

## Como lançar

Este bloco é para quem lança o agente. O agente que estiver lendo este documento já foi lançado e pode pular para as regras.

- Agente Sonnet, esforço High, novo, sem a conversa e sem a memória da pasta. De contexto, ele recebe só os `CLAUDE.md` e este documento;
- Para ele subir sem a memória, rodar pelo `claude -p` com `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, a partir da pasta do Copydesk. O agente lançado de dentro da conversa recebe o índice da memória.

## Regras para análise

- Analisar do ponto de vista da audiência;
- Analisar se o argumento representa uma única ideia, tese ou fato ou se o argumento pode ser melhor elaborado (sugerir);
- Analisar o argumento de acordo com o ponto de vista da audiência;
- Não alterar o documento da etapa 1;
- Colocar sua análise em um arquivo `02-Análise do Argumento`;
- O agente deve fazer uma pesquisa prévia na internet para analisar o argumento. Salvar as fontes no documento de output.
- No guia, a pesquisa confere os passos do caminho manual na documentação atual de cada ferramenta.
- Conferir cada número e citação contra a fonte que o autor citou;
- Atribuir uma severidade a cada ponto levantado e dar o veredito (ver "Severidade e veredito").
- Que possíveis dúvidas a audiência pode ficar a partir do argumento?

## Possíveis questionamentos

As perguntas avaliam o que o autor escreveu na etapa 1. Quando um campo estiver vazio ou fraco, o agente aponta o problema na análise, mas não escreve o conteúdo no lugar do autor.

1. A **afirmação** é contestável? Uma pessoa sensata discordaria dela? (só quando o objetivo é convencer)
2. O **limite** escrito pelo autor diz mesmo onde a afirmação não vale?
3. Cada **razão** responde "por quê?" à afirmação? Alguma razão repete outra? Juntas elas bastam?
4. Cada razão tem **prova**? A prova depende só da palavra do autor, ou há algo que outra pessoa poderia conferir (um número, um resultado, a decisão de alguém)? Há qualidade que o autor afirma sobre si sem um caso concreto?
5. O **por que importa** convence? O que o leitor leva para si, além de uma opinião sobre o autor? (quando o objetivo é informar, só se o autor escreveu)
6. As características combinam entre si e com o argumento?
7. O **fechamento**, se houver, promete só o que a prova dele mostra? Ele não conta como segunda ideia.
8. A **opinião do autor**, se houver, está escrita como opinião e traz o motivo? Ela não conta como razão nem como segunda ideia, e dispensa prova. Vira ponto quando traz um fato sem fonte, quando contradiz as provas ou quando alguma razão depende dela.

### No guia

No guia, o problema faz o papel do por que importa, a resposta o da afirmação, os caminhos o das razões e o que não faz o do limite. As perguntas acima valem com essa troca, menos a 1, e valem também estas:

9. A **resposta** responde ao termo principal das **palavras-chave** em duas frases, do jeito que quem buscou entende? O argumento responde às **perguntas**, quando houver? A análise não questiona a escolha das palavras-chave, que é de quem pede.
10. Cada passo do caminho com o produto confere com a **fonte do produto** e com o que se vê em `_exemplo/`? Abrir a imagem ou o PDF do resultado e conferir passo a passo. Passo ou promessa que o arquivo não mostra é ponto de severidade alta; `_exemplo/` vazio, também.
11. Cada passo do caminho manual confere com a documentação da ferramenta? O passo existe na versão atual dela?
12. O caminho manual está mostrado com honestidade? Falta um caminho que a audiência conhece e que resolve, ou algo em que um concorrente é melhor? Falta a tentativa mais comum de quem tem o problema, mesmo que ela falhe?
13. O **o que não faz** traz tudo o que muda a resposta para quem buscou?
14. Cada caminho com passos tem o teste na tela em `_exemplo/`? Caminho com passos e sem teste é ponto de severidade alta: ou ele é testado, ou vira uma frase sem passos.
15. Cada célula da **tabela dos caminhos** tem prova, e ela bate com o que se vê em `_exemplo/`? Quando o caminho com o produto pede login ou permissão, o **o que o produto enxerga** está no argumento e confere com a fonte do produto?

Liberdade para fazer outros questionamentos.

## Calibragem do Rigor

### Leve

Que prova vale: A experiência do autor, desde que venha com um caso concreto
Definições: Os termos são usados sem definir
Pesquisa: Leve, só para conferir se a ideia se sustenta
### Apurado

Que prova vale: Todo fato tem uma fonte que outra pessoa pode conferir, e os números são checados
Definições: Termo técnico explicado em linguagem simples para quem é de fora
Pesquisa: Apuração de cada afirmação
### Acadêmico

Que prova vale: Fontes primárias
Definições: Definição formal dos termos principais
Pesquisa: Levantamento do que já foi publicado sobre o tema
## Severidade e veredito

A pergunta que define a severidade: se o texto for escrito a partir deste argumento, o que acontece?

- **Crítica:** a afirmação cai: é falsa, ou as razões não a sustentam.
- **Alta:** o leitor sairia acreditando em algo que as provas não mostram: fato que a fonte desmente, razão sem prova, afirmação que vai além das provas sem o limite avisar.
- **Média:** o argumento se sustenta, mas perde força ou deixa o leitor da audiência com dúvida.
- **Leve:** imprecisão ou redação que não muda o que o leitor entende.

O que conta como prova vem da calibragem do rigor: a mesma falha pode ser média no rigor Leve e alta no Apurado.

**Aprovado** é o argumento sem ponto de severidade alta ou crítica; com um deles, é **Reprovado**.

## Formato da análise

A análise não passa do tamanho do argumento. Para caber:

- Pontos de severidade crítica e alta entram todos, com até três frases cada.
- Médios: no máximo cinco, com até duas frases cada. Leves: no máximo três, com uma frase cada. Se houver mais, ficam os que mais mudam o texto.
- Da conferência de números e citações, só entra o que não confere.
- A análise não repete o argumento nem traz tabela de resumo.
- O que falta entra marcado com `==FALTA: ...==`, e o que o autor precisa escolher com `==DECIDIR: ...==`.
- A letra de cada ponto é a severidade (C, A, M, L), seguida de um número.

Modelo:

```markdown
---
Veredito: Aprovado | Reprovado
Crítica: 0
Alta: 0
Média: 0
Leve: 0
Modelo: ...
Data: YYYYMMDD
---
**Veredito:** uma ou duas frases.

**Pontos**
- **A1 · Afirmação:** ... ==DECIDIR: ...==
- **M1 · Limite:** ... ==FALTA: ...==
- **L1 · Provas:** ...

**Conferência:** quantos números e citações foram conferidos e quais não conferem.

**Fontes**
- ...

**Documentos para baixar**
- ...
```

## Depois da análise

- **Aprovado:** segue para o rascunho. Os pontos médios e leves ficam a critério do autor.
- **Reprovado:** o autor corrige os pontos de severidade alta e crítica.

**Depois de uma revisão grande do argumento, a análise é refeita por um agente novo, sem contexto.** A análise anterior vai para `_outros-testes/`.