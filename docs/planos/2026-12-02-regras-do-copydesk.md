# Plano: as regras do Copydesk entram no repositório, e os guias herdam delas

Data: 2 de dezembro de 2026. Versão de partida: `c20e203` (depois da PR 4).

## Por que

O piloto do Copydesk levou um texto do argumento até o site pela primeira vez (o caso de produtividade com IA, publicado em 30/11/2026). No caminho, o autor encontrou vícios que os guias deixavam passar, e as regras foram para documentos próprios, no vault. Dois problemas apareceram no código:

- **A lista "Never…" perde linhas sem avisar.** O campo guarda até 6 linhas de até 120 caracteres. O piloto pôs 9 regras ali, e o guia recebeu 5 inteiras e 1 cortada no meio da frase. O site não dizia nada.
- **O guia lírico pede frases picadas.** Com o eixo lírico em 4 ou 5, o guia dizia "short sentences against long ones", e o rascunho do colunista saiu com frases curtas de efeito ("The curve didn't climb. It jumped, twice."), que o autor rejeitou.

## Decisões

| Tema | Decisão |
|---|---|
| Linhas perdidas | O campo "Never…" diz quantas linhas ficaram de fora do guia e quantas foram cortadas. O limite continua o mesmo, por causa do link |
| Frases no guia lírico | Continua pedindo variação, mas sem fragmentos de efeito: uma frase curta também traz um fato |
| Regras do Copydesk | Os documentos vão para `docs/copydesk/`, como cópia versionada da pasta do vault |
| Guias do piloto | `scripts/build-candidates.mjs` gera os guias e põe as regras centrais no começo de cada um, então todo estilo herda delas. Os trechos de outros autores usados como exemplo ficam fora do repositório |
