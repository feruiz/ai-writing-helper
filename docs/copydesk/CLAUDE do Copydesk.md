# Copydesk

Copydesk é uma skill de criação de redações, ensaios e guias que visa normalizar estilos de escrita garantindo qualidade e padrão.

Quem pede uma criação é o autor dela: uma pessoa ou um agente que usa o Copydesk. O autor escreve o argumento (etapa 1), e as outras etapas são feitas por agentes novos, sem contexto.
## Regras

As regras ficam em `docs/Regras`. 

- Toda criação deve ser feita em etapas.
- [[Regras]]: o guia central de escrita, que vale para toda criação. Ler antes de escrever, revisar ou simplificar qualquer texto.
- Os textos devem ser feitos em pt-br primeiro;

Código auxiliar fica em `~/Projects/ai-writing-helper`;

Outros agentes usam o Copydesk pela skill de usuário `copydesk` (`~/.claude/skills/copydesk/SKILL.md`). Ela só aponta para estes documentos e diz como lançar as etapas; quando o jeito de lançar mudar, ela muda junto.
## Etapas

Todo texto será construído em etapas. Os docs das etapas ficam em `docs/Etapas`. Quando estiver trabalhando em uma delas, leia o doc referente antes:

- [[Etapa 1 - Argumento e Características]]
- [[Etapa 2 - Análise do argumento]]
- [[Etapa 3 - Draft]]
- [[Etapa 4 - Revisão do Draft]]
- [[Etapa 5 - Versão em outro idioma]]: só quando a criação tem mais de um idioma
- [[Etapa 6 - Distribuição]]: só quando a criação tem mídias

As regras de cada rede social ficam em `docs/Mídias`, um documento por rede.
## Organização

Cada redação, ensaio ou guia é chamado de criação e vive em uma pasta própria dentro da pasta `Criações`. As criações do piloto ficam em `Piloto`.

Cada arquivo markdown dentro da pasta de uma criação é nomeado com o número e nome da etapa que representa. Exemplo: "01-Argumento". O número é o da etapa, mesmo quando uma etapa anterior é pulada.

Todo arquivo markdown deve ter um frontmatter com os pontos definidos em sua etapa.

Sempre que estiver pesquisando algo exigir que algum documento seja baixado, pode pedir para eu baixar para você.

Todo documento baixado da internet deve ser transformado em uma versão md, seja com o conteúdo na íntegra, seja com um resumo.
## Uso atual

- Textos para o meu site pessoal `~/Projects/website`.
- Guias do Typeset.page, pedidos pelo agente que trabalha no projeto (`~/vault/09-Typeset.page`).

## Outras informações

- Ignore a pasta 00-Inbox.
