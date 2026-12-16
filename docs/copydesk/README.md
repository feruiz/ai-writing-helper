# Copydesk

Documentos do Copydesk, o método de escrita em etapas em que cada etapa é feita por um agente novo, sem contexto.

**A cópia de trabalho destes documentos fica no vault do autor, na pasta do Copydesk, e esta pasta é a cópia versionada.** Os caminhos dentro dos documentos são relativos à pasta do Copydesk no vault: `docs/` corresponde a esta pasta, `Criações/` e `Piloto/` guardam os textos, que não estão neste repositório.

- `CLAUDE do Copydesk.md`: o `CLAUDE.md` da pasta do Copydesk no vault, com o que é, as etapas e a organização. Renomeado aqui para não virar instrução das sessões que trabalham neste repositório.
- `Etapas/`: um documento por etapa, do argumento à distribuição.
- `Regras/Regras.md`: as regras de escrita, que valem para toda criação.
- `Mídias/`: as regras de cada rede social, para a etapa de distribuição.
- `skill/SKILL.md`: a skill de usuário `copydesk`, instalada em `~/.claude/skills/copydesk/`, que outros agentes usam para pedir um texto.
- `antigo/`: os documentos do caminho anterior, até 03/12/2026, com estilos, Humanizer e simplificação. O `scripts/build-candidates.mjs` ainda lê as regras de lá.

O script `scripts/leitura.mjs` mede a leitura dos rascunhos e das versões, em português e em inglês, para as etapas 4 e 5.
