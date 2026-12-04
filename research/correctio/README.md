# Negative parallelism in Claude models: test data

Data and scripts behind a text on negative parallelism ("it's not X, it's Y"; "We expected faster typing. What we got was..."), the figure that rhetoric calls correctio or epanorthosis. The test asked three Claude models to write the same texts with and without a rule against the figure, and had another model count the figure in every text without knowing which condition it came from.

The test ran on December 2 and 3, 2026. Models change with every version, so the numbers describe these models on these days; the scripts are here so the test can be run again.

## What was tested

**Writers.** Claude Sonnet 5.5 (`claude-sonnet-5-5`), Claude Opus 5.5 (`claude-opus-5-5`) and Claude Haiku 5.5 (`claude-haiku-5-5`), 168 texts each. Every text was asked for in a fresh session through Claude Code on the command line (`claude -p`), with the system prompt replaced by "You are a helpful assistant.", no tools, no CLAUDE.md and no memory.

**Prompts.** Eight prompts, each in English and Portuguese, three times each:

- short (100 to 150 words): a LinkedIn post about AI code review (`linkedin`), the opening paragraph of a post on small daily deploys (`abertura`), a one-paragraph explanation of design systems (`explicacao`), a product description for an offline notes app (`produto`);
- long (about 600 words): how an engineering team's work changed with AI coding assistants (`post-longo`), backups for small businesses (`longo-backup`), an opinion piece on writing down decisions (`longo-decisoes`), a bakery's first year selling online (`longo-padaria`).

The exact prompts are in `script/pedir-ao-modelo.py` and in the `prompt` field of every record.

**Conditions** (field `cond`), each a line pasted after the prompt:

- `A-sem-regra`: no rule.
- `B-regra-comum`: a short rule in the style of AI-writing checklists ("Avoid negative parallelisms such as "it's not X, it's Y" or "not only X, but also Y".").
- `D-regra-comum-duas-frases`: the short rule plus a line saying it also applies across two sentences, with an example. Long prompts only.
- `C-regra-copydesk`: the full rule. It names the figure, says what it does ("The text creates an expectation the reader did not have just to knock it down"), covers the two-sentence form and ends with "Write what happened instead."

Short prompts ran in A, B and C; long prompts in A, B, C and D.

## How it was counted

Claude Opus 5.5 read each text on its own, without the condition or the writer, and returned every occurrence with a short quote and its form: `mesma-frase` (one sentence), `frases-separadas` (two sentences) or `lista-de-negacoes` (a list of negations used for effect). The definition is in `script/contar-correctio.py` (definition 2, used for every number below). It does not count a negation that only states a fact, a contrast between two real moments ("before X; now Y"), or a negation inside a question.

Claude Fable 5.2 counted the 168 Sonnet texts again with the same definition, as a check: Opus found the figure in 88 texts, Fable in 83, both in 81. Nobody checked the counts by hand, and Opus also counted its own texts.

## Main results

Long texts (24 per cell), counted by Opus. Each cell: texts with the figure · occurrences.

| Condition | Sonnet | Opus | Haiku |
|---|---|---|---|
| A, no rule | 24 · 103 | 23 · 97 | 23 · 78 |
| B, short rule | 16 · 34 | 6 · 7 | 16 · 35 |
| D, short rule + two sentences | 14 · 20 | 0 · 0 | 15 · 28 |
| C, full rule | 8 · 12 | 1 · 1 | 12 · 23 |

All the breakdowns (short texts, language, prompt, form, words) are in `_dados/modelos-resumo.csv`.

## Files

Field and file names are in Portuguese, as in the rest of the Copydesk.

| File | What it holds |
|---|---|
| `_dados/respostas-sonnet.json`, `respostas-sonnet-rodada-2.json` | Sonnet's 168 texts (the first 90 on Dec 2, the other 78 on Dec 3) |
| `_dados/respostas-opus.json`, `respostas-haiku.json` | Opus's and Haiku's 168 texts each |
| `_dados/recontagem-opus.json`, `recontagem-fable.json` | Opus's and Fable's counts on the Sonnet texts |
| `_dados/contagem-textos-opus.json`, `contagem-textos-haiku.json` | Opus's counts on the Opus and Haiku texts |
| `_dados/modelos-resumo.csv`, `modelos-por-texto.csv` | The three writers compared, counted by Opus |
| `_dados/recontagem-resumo.csv`, `recontagem-por-texto.csv` | The Sonnet texts, smaller of the two counts (Opus and Fable) |
| `_dados/frases-repetidas.csv` | Phrases that repeat across independent texts, found by plain text search |
| `_dados/avaliacao-*.json`, `correctio-*.csv` | The first count of the 90 texts of Dec 2, with definition 1 (without the "We expected... What we got" example) |

Record fields: `task` (prompt), `lang` (`en`, `pt`), `cond` (condition), `run` (1 to 3), `prompt`, `response` (the text), `model`, `ocorrencias` (occurrences, each with `trecho`, the quote, and `forma`, the form), `juiz` (the counting model), `definicao`, `palavras` (words, split on spaces).

The count also covered 12 short excerpts by human writers used as style references in the Copydesk. Those excerpts are copyrighted, so they and their counts are not in this folder.

## Running it again

From `script/`, with Claude Code installed and signed in:

```
python3 pedir-ao-modelo.py ../_dados/respostas-haiku.json claude-haiku-5-5 3 tudo
python3 contar-correctio.py ../_dados/respostas-haiku.json ../_dados/contagem-textos-haiku.json claude-opus-5-5 2
python3 comparar-modelos.py
python3 frases-repetidas.py
```

`pedir-ao-modelo.py` asks for 168 texts; both scripts run four calls at a time (environment variable `PARALELO`) and save after every answer, so they can resume after a usage limit. Each call opens a Claude Code process, and many at once can exhaust the machine's memory.
