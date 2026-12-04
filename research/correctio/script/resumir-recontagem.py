"""Junta as duas avaliações da recontagem (03/12/2026, definição 2) e gera as tabelas de _dados/.

Lê _dados/recontagem-opus.json e _dados/recontagem-fable.json: as 90 respostas de 02/12, as 78 da rodada 2 e os 12 trechos escritos por gente.
Em cada texto e em cada forma, vale o menor número entre os dois avaliadores. Palavras contadas por espaços.
Gera _dados/recontagem-por-texto.csv e _dados/recontagem-resumo.csv.
"""
import csv, json, os
here = os.path.dirname(os.path.abspath(__file__))
dados = os.path.join(here, "..", "_dados")
FORMAS = ("mesma-frase", "frases-separadas", "lista-de-negacoes")
CURTOS = ("linkedin", "abertura", "explicacao", "produto")

chave = lambda r: (r["task"], r["lang"], r["cond"], str(r["run"]))
o = json.load(open(os.path.join(dados, "recontagem-opus.json")))
f = {chave(r): r for r in json.load(open(os.path.join(dados, "recontagem-fable.json")))}

def grupo(task):
    if task in CURTOS:
        return "curto"
    if task.startswith("gente-"):
        return "gente"
    return "longo"

rows = []
for r in o:
    g = f[chave(r)]
    a, b = r["ocorrencias"], g["ocorrencias"]
    conta = lambda oc, forma: sum(x["forma"] == forma for x in oc)
    row = {"grupo": grupo(r["task"]), "pedido": r["task"], "idioma": r["lang"], "condicao": r["cond"], "repeticao": r["run"],
           "palavras": r["palavras"], "opus": len(a), "fable": len(b), "contagem": min(len(a), len(b))}
    for forma in FORMAS:
        row[forma] = min(conta(a, forma), conta(b, forma))
    rows.append(row)
with open(os.path.join(dados, "recontagem-por-texto.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def resumo(nome, rs, **extra):
    palavras = sum(r["palavras"] for r in rs)
    oc = sum(r["contagem"] for r in rs)
    d = {"recorte": nome, **extra, "textos": len(rs), "com_padrao": sum(r["contagem"] > 0 for r in rs),
         "ocorrencias": oc, "palavras": palavras, "por_mil_palavras": round(1000 * oc / palavras, 1) if palavras else ""}
    for forma in FORMAS:
        d[forma] = sum(r[forma] for r in rs)
    return d

conds = sorted({r["condicao"] for r in rows if r["grupo"] != "gente"})
res = []
for gr in ("curto", "longo"):
    for idioma in ("todos", "en", "pt"):
        for c in conds:
            rs = [r for r in rows if r["grupo"] == gr and r["condicao"] == c and idioma in ("todos", r["idioma"])]
            if rs:
                res.append(resumo(gr, rs, idioma=idioma, condicao=c, pedido="todos"))
for t in sorted({r["pedido"] for r in rows if r["grupo"] == "longo"}):
    for c in conds:
        rs = [r for r in rows if r["pedido"] == t and r["condicao"] == c]
        if rs:
            res.append(resumo("longo", rs, idioma="todos", condicao=c, pedido=t))
# Os trechos escritos por gente só existem na cópia do vault; a cópia pública não os tem (direitos reservados).
gente = sorted({r["pedido"] for r in rows if r["grupo"] == "gente"})
for t in (["todos"] + gente) if gente else []:
    rs = [r for r in rows if r["grupo"] == "gente" and t in ("todos", r["pedido"])]
    res.append(resumo("gente", rs, idioma="en", condicao="gente", pedido=t))
with open(os.path.join(dados, "recontagem-resumo.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
for r in res:
    print({k: v for k, v in r.items() if k not in ("recorte",)} | {"recorte": r["recorte"]})
