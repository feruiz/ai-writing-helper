# Análise do argumento

O objetivo deste documento é dizer como se faz a análise do argumento, a segunda etapa de um texto (`02-analise-do-argumento.md`). As outras etapas estão em `docs/Etapas de um texto.md`.

**A análise de um argumento é feita por um agente com o modelo Fable, sem o contexto da conversa.** Na comparação de 26/11/2026 (`Piloto/design-to-engineering/02-analise-do-argumento.md`), Fable foi o único que leu como o leitor, e não só como editor; Opus achou os problemas principais de forma estável; Sonnet cortou demais. O agente recebe só o caminho do arquivo, o que é um argumento e as perguntas, nunca a opinião de quem pediu, para não puxar a leitura dele.

O pedido ao agente: ler o argumento inteiro sem alterar nada; dizer se tudo sustenta a tese; para cada parte que desvia, se repete ou puxa para outra ideia, dizer qual é, por quê, e sugerir manter, cortar, mover ou reescrever; dizer se a tese bate com o que o leitor deve sair pensando; e terminar com o que falta para convencer. Resposta em português, começando por um veredito de uma ou duas frases.

O agente também responde a estas perguntas (tiradas de `Piloto/referencias/20261126 - Literatura sobre argumento.md`):

1. A tese é contestável? Uma pessoa sensata discordaria dela?
2. A tese diz onde ela não vale?
3. Cada passo responde "por quê?" à tese? Algum passo repete outro? Juntos eles bastam?
4. Para cada passo: qual fato o prova, e por que esse fato prova isso? O leitor aceitaria essa ligação sem precisar de mais apoio?
5. Há alguma qualidade que o autor afirma sobre si sem um caso concreto nos fatos?
6. A prova depende só da palavra do autor, ou há algo que outra pessoa poderia conferir (um número, um resultado, a decisão de alguém)?
7. Cada mudança de rumo tem um motivo explícito que liga uma etapa à seguinte?
8. Qual é a objeção mais forte, escrita de modo que o leitor cético a assinaria? O que o autor concede antes de responder?
9. Algum trecho soa como falsa modéstia ou elogio disfarçado de queixa?
10. Por que o leitor deveria se importar? O que ele leva para si, além de uma opinião sobre o autor?
11. Há no argumento algum fato que não está na parte 2, ou algum fato da parte 2 que nenhum passo usa?

A análise é salva como `02-analise-do-argumento.md`, na pasta do texto. Os fatos que ela mostrar que faltam entram no argumento marcados com `==FALTA: ...==`, e as escolhas do autor com `==DECIDIR: ...==`.

**Depois de uma revisão grande do argumento, a análise é refeita por um agente novo, sem contexto.** A análise anterior vai para `_outros-testes/`.
