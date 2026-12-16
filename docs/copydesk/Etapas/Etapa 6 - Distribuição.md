O objetivo deste documento é dizer como se escreve a versão do texto para cada rede social. Essa etapa é feita por um agente de IA e só acontece quando a característica **Mídias** traz alguma rede.

## Como lançar

Este bloco é para quem lança o agente. O agente que estiver lendo este documento já foi lançado e pode pular para as regras.

- Agente Opus, esforço High, novo, sem a conversa e sem a memória da pasta. De contexto, ele recebe só os `CLAUDE.md`, este documento e os documentos de `docs/Mídias/` das redes da característica;
- Para ele subir sem a memória, rodar pelo `claude -p` com `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, a partir da pasta do Copydesk.

## Regras para a distribuição

- Só começa com o texto final: o `03-Draft` aprovado e, quando houver, as versões `05-Versão` aprovadas;
- Ler o `01-Argumento`, o texto no idioma de cada rede, as [[Regras]] e o documento de cada rede em `docs/Mídias/`;
- Cada post sai do texto no idioma que a característica **Mídias** dá para a rede, e não da tradução de outro post;
- O post só traz o que está no texto: nenhum fato, número, passo ou promessa novo. O alcance da afirmação e do limite fica o mesmo, mesmo no espaço curto;
- O que o produto não faz pode ficar fora do post, mas o post não promete o contrário;
- As [[Regras]] valem no post, incluindo os sinais de texto de IA. A regra da rede vence o costume de redes em geral;
- Não alterar os documentos das etapas anteriores;
- Colocar a distribuição em um arquivo `06-Distribuição`.

## Formato da distribuição

Uma seção por rede, com tudo o que é preciso para agendar sem voltar ao texto.

```markdown
---
Redes: X (en), LinkedIn pessoal (pt-br), ...
Link: endereço da página publicada
Modelo: ...
Data: YYYYMMDD
---
## X (en)

**Post:**
...

**Resposta com o link:**
...

**Caracteres:** 0 de 280

## LinkedIn pessoal (pt-br)

**Post:**
...

**Primeiro comentário:**
...

**Imagem:** `_exemplo/...`, com o texto alternativo.
```

## Depois da distribuição

O autor lê e aprova cada post antes de agendar. Post refeito vai para `_outros-testes/`.
