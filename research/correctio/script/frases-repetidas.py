"""Conta em quantos textos aparece cada frase repetida citada no argumento, por modelo, condição, pedido e idioma.

Uso: python3 frases-repetidas.py
Procura no texto inteiro de todas as respostas (Sonnet, Opus e Haiku; todas as condições), sem avaliador: é busca de texto.
As frases foram achadas lendo as ocorrências marcadas pelo Opus e procurando trechos de seis palavras iguais em respostas diferentes (03/12/2026).
Gera _dados/frases-repetidas.csv (uma linha por texto em que a frase aparece) e imprime o resumo.
"""
import collections, csv, json, os, re
here = os.path.dirname(os.path.abspath(__file__))
dados = os.path.join(here, "..", "_dados")
FONTES = {"sonnet": ["respostas-sonnet.json", "respostas-sonnet-rodada-2.json"], "opus": ["respostas-opus.json"], "haiku": ["respostas-haiku.json"]}
FRASES = {
    "in minutes, not hours": r"in minutes,? not hours",
    "Data loss rarely comes from a single dramatic event": r"Data loss rarely comes from (a single|one) dramatic event",
    "We expected faster typing. What we got was": r"expected faster typing\. What we got was",
    "a expectativa era simples: escrever código mais rápido": r"a expectativa era simples: escrever código mais rápido",
    "doesn't require an IT department": r"(doesn't|does not) require an IT department",
    "não exige um departamento de TI": r"não exige um departamento de TI",
    "A expectativa era alta, e o ceticismo também": r"A expectativa era alta, e o ceticismo também",
    "AI is a collaborator": r"AI is a collaborator",
    "Shipping more often doesn't mean": r"Shipping (more often|frequently) doesn't mean",
}

rows = []
for modelo, arqs in FONTES.items():
    for arq in arqs:
        for r in json.load(open(os.path.join(dados, arq))):
            for nome, pat in FRASES.items():
                m = re.search(pat, r["response"], re.I)
                if m:
                    ini = r["response"].rfind(".", 0, m.start()) + 1
                    fim = r["response"].find(".", m.end())
                    rows.append({"frase": nome, "modelo": modelo, "condicao": r["cond"], "pedido": r["task"], "idioma": r["lang"],
                                 "repeticao": r["run"], "trecho": r["response"][ini:fim + 1].strip().replace("\n", " ")[:300]})
with open(os.path.join(dados, "frases-repetidas.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

for nome in FRASES:
    rs = [r for r in rows if r["frase"] == nome]
    por = collections.Counter((r["modelo"], r["condicao"][0], r["pedido"], r["idioma"]) for r in rs)
    print(f"{nome}: {len(rs)} textos")
    for k, n in sorted(por.items()):
        print("   ", *k, n)
