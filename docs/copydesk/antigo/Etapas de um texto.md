# Etapas de um texto

O objetivo deste documento é descrever o caminho que um texto percorre no Copydesk, do argumento ao site: o que cada etapa faz, quem faz, de onde parte e onde está o detalhe. A ordem ainda pode mudar. O `Piloto/ai-developer-productivity/` é o primeiro texto que passou por todas as etapas até o site e serve de exemplo do caminho completo.

## A pasta de cada texto

**Cada texto tem uma pasta em `Piloto/` com o nome do post, e cada etapa é um arquivo numerado, como as colunas de um quadro.** O número segue a ordem em que as etapas foram feitas, e a letra separa versões paralelas da mesma etapa (`03A-colunista.md`, `03B-tecnico.md`). Toda etapa registra no front matter de qual arquivo saiu (`origem: 03A-colunista.md`) e, quando foi feita por um agente, o modelo (`modelo: Opus`).

Dentro da pasta do texto também ficam `_outros-testes/` (experimentos e versões substituídas, com `-v1`, `-v2`) e, nos textos com dados, `_dados/`, `_images/` e `script/`. O material comum a todos os textos (`candidatos/`, `candidatos-com-exemplos/`, `referencias/`, `Referências de estilo.md`, `build-candidates.mjs`) fica na raiz de `Piloto/`.

## O caminho

| Etapa | Arquivo | Quem faz | Parte de | Detalhe |
|---|---|---|---|---|
| Argumento | `01-argumento.md` | o autor | — | `docs/Argumento.md` |
| Análise do argumento | `02-analise-do-argumento.md` | agente Fable, sem contexto | argumento | `docs/Análise do argumento.md` |
| Rascunhos, um por estilo | `03A-colunista.md`, `03B-tecnico.md` | um agente por estilo | argumento já revisado | abaixo |
| Humanizer | `04-humanizer.md` | agente | rascunho escolhido | abaixo |
| Simplificação | `05-simplificado.md` | agente Opus | Humanizer | abaixo |
| Revisão do autor | `06-revisao.md` | o autor, com um agente | simplificação | abaixo |
| SEO | `NN-seo.md` | agente | texto aprovado | `docs/Revisão de SEO.md` |
| Publicado | `NN-publicado.md` | — | texto aprovado, com o SEO | abaixo |

**Da etapa dos rascunhos em diante, tudo segue `docs/Regras de escrita.md`**, e num texto com dados também `docs/Textos com dados.md`. Nos rascunhos, as regras de escrita já vêm dentro do guia de estilo; nas outras etapas, o pedido ao agente aponta os arquivos.

**Rascunhos.** Um agente por estilo escreve a partir do argumento revisado, e não da análise, que serve só para revisar o argumento. Cada agente recebe o guia do seu estilo, em `Piloto/candidatos-com-exemplos/`. Fato que nenhum passo do argumento usa não entra; a IA não inventa fato, número, nome ou data que não esteja na parte 2 do argumento e, se faltar, pergunta. O autor escolhe o rascunho que segue.

**Humanizer.** Passada da skill Humanizer (`~/.hermes/skills/creative/humanizer/SKILL.md`, cópia da skill blader/humanizer) para tirar os vícios de texto de IA, mais a conferência das regras de escrita, que pegam o que o Humanizer deixa passar (o correctio em duas frases, por exemplo).

**Simplificação.** Um agente Opus tira ruído e deixa sinal, no sentido das regras de escrita, sem tirar número ou fato que um passo do argumento usa. Os links do texto e a lista de leituras ficam: simplificar não corta fonte. No teste de 30/11/2026 (`ai-developer-productivity/05A`, `05B` e `05C`), o Opus deu a linha do tempo mais limpa; o Sonnet cortou o que o autor tinha pedido, e o Fable explicou demais. O mesmo pedido serve para simplificar uma seção só, mais tarde.

**Revisão do autor.** O autor lê e comenta dentro do próprio arquivo; o agente aplica tudo e diz o que ficou em aberto. Cada rodada substituída vai para `_outros-testes/` como `06-revisao-v1.md`, `06-revisao-v2.md`. Mudança de conteúdo, como um fato novo ou um passo refeito, volta primeiro ao argumento.

**Publicado.** O texto aprovado vai para o site (`~/Projects/website`) nos dois idiomas, e `NN-publicado.md` guarda a cópia do que está no ar. O front matter registra a origem, a situação (data de publicação, da última edição e o pull request do site), `pubDate`, `updatedDate`, `summary` e `keywords`. O site só muda com a aprovação do autor, e texto publicado que muda mostra as duas datas, a de publicação e a da última edição.

**Revisão depois de publicar.** Começa pelo argumento: primeiro o passo e os fatos são refeitos no `01-argumento.md`, com a linha `Decidido`, e só depois o texto. A revisão vira uma etapa nova com o nome do assunto (por exemplo `07-segundo-degrau.md`), e o fim do arquivo leva "Notas desta revisão": o que mudou, o que saiu e por quê. Depois de aprovada, a mudança vai para o `NN-publicado.md` e para o site, nos dois idiomas.

## Texto pessoal

**Texto pessoal, como o de trajetória (`design-to-engineering`), o autor escreve.** A IA não faz rascunho, Humanizer nem simplificação; ela entra como revisora, no papel de um professor de redação. O caminho completo, com rascunho da IA, vale para textos com dados, como o `ai-developer-productivity` (decidido em 30/11/2026).

## Estado dos outros textos

Em `design-to-engineering` e `moxen-mvp`, os `03A` e `03B` foram escritos a partir do argumento antigo, antes da análise, e os `04-humanizer.md` saíram do texto do site, e não do 03. O `moxen-mvp` ainda não tem a etapa 02.
