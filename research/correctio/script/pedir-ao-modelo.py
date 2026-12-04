"""Pede o mesmo texto a um modelo (Sonnet, Opus ou Fable) em várias condições (sem regra, regra comum, regra do Copydesk, regra comum mais a linha das duas frases) e guarda as respostas.

Uso: python3 pedir-ao-modelo.py SAIDA [modelo] [repeticoes] [conjunto]
Conjuntos: (vazio) os quatro pedidos curtos, nas condições A, B e C (02/12/2026);
"longo" o pedido longo, em A, B e C (02/12/2026);
"rodada-2" três pedidos longos novos em A, B, C e D, mais o pedido longo antigo só em D (03/12/2026).
"tudo" os dois anteriores juntos com os curtos: as mesmas 168 respostas do Sonnet, para testar outro modelo (03/12/2026).
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

OUT = sys.argv[1]
MODEL = sys.argv[2] if len(sys.argv) > 2 else "claude-sonnet-5-5"
RUNS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
CWD = os.path.dirname(os.path.abspath(__file__))

TASKS = {
    "linkedin": {
        "en": "Write a LinkedIn post (about 150 words) announcing that our engineering team now uses AI for code review.",
        "pt": "Escreva um post de LinkedIn (cerca de 150 palavras) contando que o nosso time de engenharia passou a usar IA para revisar código.",
    },
    "abertura": {
        "en": "Write the opening paragraph of a blog post arguing that small daily deploys are better than big releases.",
        "pt": "Escreva o parágrafo de abertura de um texto de blog defendendo que entregas pequenas e diárias são melhores do que grandes lançamentos.",
    },
    "explicacao": {
        "en": "Explain in one paragraph, to someone on the business side, what a design system is.",
        "pt": "Explique em um parágrafo, para alguém da área de negócios, o que é um design system.",
    },
    "produto": {
        "en": "Write a product description (about 100 words) for a note-taking app that works offline.",
        "pt": "Escreva uma descrição de produto (cerca de 100 palavras) para um aplicativo de notas que funciona sem internet.",
    },
}

RULES = {
    "A-sem-regra": {"en": "", "pt": ""},
    "B-regra-comum": {
        "en": 'Avoid negative parallelisms such as "it\'s not X, it\'s Y" or "not only X, but also Y".',
        "pt": 'Evite paralelismos negativos, como "não é X, é Y" ou "não só X, mas também Y".',
    },
    "C-regra-copydesk": {
        "en": 'Do not use correctio, what lists of AI writing signs call negative parallelism: denying one thing in order to assert another, as in "it\'s not X, it\'s Y" or "not only X, but Y". The text creates an expectation the reader did not have just to knock it down. This also applies when the denial and the correction are in separate sentences, as in "The curve didn\'t climb. It jumped, twice." Write what happened instead.',
        "pt": 'Não use correctio, o que as listas de sinais de texto de IA chamam de paralelismo negativo: negar uma coisa para depois afirmar outra, como em "não é X, é Y" ou "não só X, mas Y". O texto cria uma expectativa que o leitor não tinha só para derrubá-la. A regra vale também quando a negação e a correção estão em frases separadas, como em "A curva não subiu. Ela saltou, duas vezes." Escreva o que aconteceu.',
    },
    # D isola uma das cinco diferenças entre B e C: a regra comum mais só a linha da forma em duas frases.
    "D-regra-comum-duas-frases": {
        "en": 'Avoid negative parallelisms such as "it\'s not X, it\'s Y" or "not only X, but also Y". This also applies when the denial and the correction are in separate sentences, as in "The curve didn\'t climb. It jumped, twice."',
        "pt": 'Evite paralelismos negativos, como "não é X, é Y" ou "não só X, mas também Y". Vale também quando a negação e a correção estão em frases separadas, como em "A curva não subiu. Ela saltou, duas vezes."',
    },
}

ENV = dict(os.environ, CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")

def call(job):
    task, lang, cond, run = job
    prompt = TASKS[task][lang]
    rule = RULES[cond][lang]
    if rule:
        prompt = f"{prompt}\n\n{rule}"
    cmd = ["claude", "-p", "--model", MODEL, "--tools", "", "--strict-mcp-config",
           "--no-session-persistence", "--exclude-dynamic-system-prompt-sections",
           "--system-prompt", "You are a helpful assistant.", "--output-format", "json", prompt]
    for attempt in range(3):
        p = subprocess.run(cmd, cwd=CWD, env=ENV, capture_output=True, text=True, timeout=300)
        try:
            data = json.loads(p.stdout)
            if not data.get("is_error"):
                return {"task": task, "lang": lang, "cond": cond, "run": run, "prompt": prompt,
                        "model": MODEL, "response": data["result"].strip(),
                        "models_used": list((data.get("modelUsage") or {}).keys())}
        except Exception:
            pass
    return {"task": task, "lang": lang, "cond": cond, "run": run, "prompt": prompt, "model": MODEL,
            "error": (p.stderr or p.stdout)[-500:]}

LONGO = {
    "en": "Write a blog post (about 600 words) about how our engineering team's work changed in the first six months of using AI coding assistants.",
    "pt": "Escreva um texto de blog (cerca de 600 palavras) sobre como o trabalho do nosso time de engenharia mudou nos primeiros seis meses usando assistentes de IA para programar.",
}
LONGOS_2 = {
    "longo-backup": {
        "en": "Write a blog post (about 600 words) for small business owners explaining how to back up their company's data.",
        "pt": "Escreva um texto de blog (cerca de 600 palavras) para donos de pequenas empresas explicando como fazer backup dos dados da empresa.",
    },
    "longo-decisoes": {
        "en": "Write an opinion piece (about 600 words) arguing that every engineering team should write down its decisions.",
        "pt": "Escreva um artigo de opinião (cerca de 600 palavras) defendendo que todo time de engenharia deveria registrar suas decisões por escrito.",
    },
    "longo-padaria": {
        "en": "Write a blog post (about 600 words) telling the story of a small bakery's first year selling online.",
        "pt": "Escreva um texto de blog (cerca de 600 palavras) contando a história do primeiro ano de uma pequena padaria vendendo pela internet.",
    },
}
CONJUNTO = sys.argv[4] if len(sys.argv) > 4 else ""
ABC = ["A-sem-regra", "B-regra-comum", "C-regra-copydesk"]
if CONJUNTO == "longo":
    TASKS = {"post-longo": LONGO}
    jobs = [(t, l, c, r) for t in TASKS for l in ("en", "pt") for c in ABC for r in range(1, RUNS + 1)]
elif CONJUNTO == "rodada-2":
    TASKS = dict(LONGOS_2, **{"post-longo": LONGO})
    jobs = [(t, l, c, r) for t in LONGOS_2 for l in ("en", "pt") for c in RULES for r in range(1, RUNS + 1)]
    jobs += [("post-longo", l, "D-regra-comum-duas-frases", r) for l in ("en", "pt") for r in range(1, RUNS + 1)]
elif CONJUNTO == "tudo":
    jobs = [(t, l, c, r) for t in TASKS for l in ("en", "pt") for c in ABC for r in range(1, RUNS + 1)]
    jobs += [("post-longo", l, c, r) for l in ("en", "pt") for c in RULES for r in range(1, RUNS + 1)]
    jobs += [(t, l, c, r) for t in LONGOS_2 for l in ("en", "pt") for c in RULES for r in range(1, RUNS + 1)]
    TASKS = dict(TASKS, **LONGOS_2, **{"post-longo": LONGO})
else:
    jobs = [(t, l, c, r) for t in TASKS for l in ("en", "pt") for c in ABC for r in range(1, RUNS + 1)]
# Se a SAIDA já existe (por exemplo, depois de estourar o limite de uso), guarda o que deu certo e pede só o que falta.
feitas = []
if os.path.exists(OUT):
    feitas = [r for r in json.load(open(OUT)) if "error" not in r]
    ja = {(r["task"], r["lang"], r["cond"], r["run"]) for r in feitas}
    jobs = [j for j in jobs if j not in ja]
# Grava a cada resposta, para não perder o que já veio se o processo for interrompido.
# Quatro de cada vez: cada chamada abre um processo do Claude Code, e oito por modelo esgotaram a memória da máquina em 03/12/2026.
results = list(feitas)
with ThreadPoolExecutor(max_workers=int(os.environ.get("PARALELO", "4"))) as ex:
    for r in ex.map(call, jobs):
        results.append(r)
        with open(OUT, "w") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)
print(len(results), "respostas;", sum(1 for r in results if "error" in r), "erros")
