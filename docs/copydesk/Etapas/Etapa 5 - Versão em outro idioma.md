O objetivo deste documento é dizer como se faz a versão do texto em outro idioma. Essa etapa é feita por dois agentes de IA: um escreve a versão, outro confere. Ela só acontece quando a característica **Idiomas** traz mais de um idioma, e uma vez para cada idioma além do primeiro.

## Como lançar

Este bloco é para quem lança o agente. O agente que estiver lendo este documento já foi lançado e pode pular para as regras.

- Versão: agente Opus, esforço High, novo, sem a conversa e sem a memória da pasta. De contexto, ele recebe só os `CLAUDE.md` e este documento;
- Conferência: agente Sonnet, esforço High, novo, que não escreveu a versão. De contexto, ele recebe só os `CLAUDE.md`, este documento e a saída do script de leitura da versão;
- Para os dois subirem sem a memória, rodar pelo `claude -p` com `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, a partir da pasta do Copydesk;
- Antes de lançar a conferência, rodar `node ~/Projects/ai-writing-helper/scripts/leitura.mjs --en "<pasta da criação>/05-Versão en.md"` (sem `--en` para português) e colar a saída no pedido.

## Regras para a versão

- Só começa com o rascunho aprovado na etapa 4 e lido pelo autor;
- Ler o `01-Argumento`, o `03-Draft` e as [[Regras]] antes de escrever;
- A versão diz o mesmo que o rascunho, com as palavras de quem fala o idioma. Frase que soa traduzida é reescrita no jeito do idioma, sem mudar o que diz;
- Nenhum fato, número, nome, passo ou ressalva entra ou sai. O alcance da afirmação e do limite fica o mesmo;
- As [[Regras]] valem no idioma da versão, incluindo os sinais de texto de IA;
- Nome de menu, botão e comando aparece como está na tela no idioma da versão. Quando a ferramenta não tiver o idioma, fica o nome original;
- A versão usa as **palavras-chave** do seu idioma, nos mesmos lugares em que o rascunho usa as dele (título, abertura, subtítulos, descrição), e não a tradução das palavras-chave em português. Fora desses lugares, usa o nome mais comum no idioma, sem forçar palavra-chave;
- Link para fonte que tem versão no idioma aponta para ela;
- Colocar a versão em um arquivo `05-Versão <idioma>` (ex. `05-Versão en`), com o mesmo frontmatter do rascunho e o campo `Idioma`.

## Regras para a conferência

- Ler o `03-Draft`, a versão e as [[Regras]];
- Conferir parágrafo a parágrafo se a versão diz o mesmo que o rascunho: fato, número, passo, ressalva e opinião;
- Conferir se alguma frase soa traduzida ou quebra uma regra no idioma da versão;
- A leitura entra como na etapa 4, com os tetos do rigor. Para o inglês, o script usa o Flesch-Kincaid original;
- O agente só aponta, com o trecho e o caminho da correção em uma frase. Não alterar os documentos das etapas anteriores;
- Colocar a conferência em um arquivo `05-Conferência <idioma>`.

## Severidade e veredito

- **Crítica:** a versão diz outra coisa: fato, número, passo, ressalva ou opinião mudou, entrou ou saiu.
- **Alta:** regra das [[Regras]] quebrada no idioma da versão, ou nome de menu, botão ou comando diferente do que aparece na tela.
- **Média:** frase que soa traduzida ou que pede releitura, ano escolar acima do teto.
- **Leve:** ajuste de redação que não muda o que o leitor entende.

**Aprovada** é a versão sem ponto de severidade alta ou crítica; com um deles, é **Reprovada**, e os pontos são corrigidos na versão. A versão anterior vai para `_outros-testes/`.

## Formato da conferência

Segue o formato da revisão da etapa 4, com os mesmos limites de tamanho.

```markdown
---
Veredito: Aprovada | Reprovada
Crítica: 0
Alta: 0
Média: 0
Leve: 0
Idioma: en
Palavras: 0
Ano escolar: 0
Modelo: ...
Data: YYYYMMDD
---
**Veredito:** uma ou duas frases.

**Pontos**
- **C1 · Parágrafo 3:** "trecho" ...

**Leitura:** o ano escolar e o teto do rigor, os parágrafos mais difíceis e quantas frases longas há.
```
