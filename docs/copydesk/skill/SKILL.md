---
name: copydesk
description: Escrever um texto para publicar (guia, redação, ensaio, artigo de blog, página de ajuda) pelo Copydesk, o método de escrita em etapas do Felipe, com argumento, análise, rascunho e revisão feitos por agentes separados. Use quando pedirem um texto pelo Copydesk, ou um guia, redação ou ensaio para publicar num site ou nas redes.
---

# Copydesk

O Copydesk escreve textos em etapas, cada uma feita por um agente novo, sem contexto. Você, que está usando esta skill, é **quem pede**: escreve o argumento e lança as outras etapas. Você não escreve o texto.

**As regras moram no vault, e não nesta skill.** Leia sempre a versão atual:

- `~/vault/04-Profissional/06-Copydesk.pages/CLAUDE.md`: o que é, as etapas e a organização das pastas;
- `~/vault/04-Profissional/06-Copydesk.pages/docs/Regras/Regras.md`: as regras de escrita;
- `~/vault/04-Profissional/06-Copydesk.pages/docs/Etapas/`: um documento por etapa, lido na hora de fazer cada uma;
- `~/vault/04-Profissional/06-Copydesk.pages/docs/Mídias/`: as regras de cada rede social.

## Como usar

1. **Ler o `CLAUDE.md` do Copydesk e o documento da etapa 1.**
2. **Criar a pasta da criação** em `~/vault/04-Profissional/06-Copydesk.pages/Criações/<nome-da-criação>/`.
3. **Escrever o `01-Argumento`** no modelo da etapa 1, com as características no frontmatter. Cada fato vem com a fonte; o que você não sabe fica marcado com `==FALTA: ...==`. Opinião do autor só entra quando a pessoa para quem você trabalha a deu.
   - **Palavras-chave chegam prontas.** Pesquisar a busca, escolher os termos e decidir que página do site é dona de cada termo é trabalho seu, antes do argumento. O Copydesk não escolhe nem refina termos.
   - **No guia de um produto**, rode o produto antes e guarde em `_exemplo/` o arquivo de entrada, o documento gerado e uma imagem ou PDF do resultado.
   - **No guia, todo caminho com passos é testado na tela antes da análise**, a tentativa mais comum de quem tem o problema incluída. Se você não consegue clicar (tela com login), mande o roteiro dos cliques para a pessoa junto com o argumento. Caminho sem teste entra como uma frase, sem passos.
4. **Lançar cada etapa seguinte com um agente novo**, na ordem, sem pular. O modelo e as ferramentas de cada uma estão no bloco "Como lançar" do documento da etapa. Pare quando uma etapa reprovar e corrija como o documento manda.
5. **Decidir o que é do autor.** Os `==DECIDIR: ...==` de redação são seus; os de produto, de estratégia ou de promessa ao leitor vão para a pessoa para quem você trabalha.
6. **Ao terminar, ou se algo travar**, deixe uma nota em `~/vault/04-Profissional/06-Copydesk.pages/00-Inbox/` com o que funcionou, o que faltou e o conserto que você sugere.

## Como lançar um agente de etapa

O agente roda pelo `claude -p`, a partir da pasta do Copydesk e com a memória desligada. Lançado pela ferramenta Agent, ele recebe o índice da memória e a conversa, e a etapa perde a independência.

```bash
cd ~/vault/04-Profissional/06-Copydesk.pages && \
CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude -p \
  --model <modelo da etapa> --effort high \
  --tools "Read,Glob,Grep,Write,WebSearch,WebFetch" \
  --allowedTools "Read" "Glob" "Grep" "Write" "WebSearch" "WebFetch" \
  --strict-mcp-config --no-session-persistence --output-format json \
  < pedido.txt
```

Modelos: Opus é `claude-opus-5-5`, Sonnet é `claude-sonnet-5-5`. O `pedido.txt` fica fora da pasta da criação e diz só: qual etapa o agente faz, o caminho do documento dela, a pasta da criação e, quando o documento pede, a saída do script de leitura (`node ~/Projects/ai-writing-helper/scripts/leitura.mjs`, com `--en` para inglês). Não ponha no pedido a sua opinião sobre o texto nem o resultado de outras etapas que o documento manda deixar de fora.
