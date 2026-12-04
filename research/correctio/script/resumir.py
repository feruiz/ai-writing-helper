"""Junta as duas avaliações e gera as tabelas de _dados/. Conta como correctio o menor número entre os dois avaliadores em cada resposta."""
import csv, json, os
here = os.path.dirname(os.path.abspath(__file__))
dados = os.path.join(here, "..", "_dados")
o = json.load(open(os.path.join(dados, "avaliacao-opus.json")))
f = {(r["task"], r["lang"], r["cond"], r["run"]): r for r in json.load(open(os.path.join(dados, "avaliacao-fable.json")))}
split = lambda oc: sum(x["forma"] == "frases-separadas" for x in oc)
rows = []
for r in o:
    g = f[(r["task"], r["lang"], r["cond"], r["run"])]
    a, b = r["ocorrencias"], g["ocorrencias"]
    rows.append({"pedido": r["task"], "idioma": r["lang"], "condicao": r["cond"], "repeticao": r["run"],
                 "opus": len(a), "fable": len(b), "contagem": min(len(a), len(b)),
                 "duas_frases_opus": split(a), "duas_frases_fable": split(b), "duas_frases": min(split(a), split(b))})
with open(os.path.join(dados, "correctio-por-resposta.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
res = []
for tam in ("curto", "longo"):
    for idioma in ("todos", "en", "pt"):
        for cond in ("A-sem-regra", "B-regra-comum", "C-regra-copydesk"):
            rs = [r for r in rows if r["condicao"] == cond and (r["pedido"] == "post-longo") == (tam == "longo")
                  and idioma in ("todos", r["idioma"])]
            res.append({"tamanho": tam, "idioma": idioma, "condicao": cond, "respostas": len(rs),
                        "com_correctio_opus": sum(r["opus"] > 0 for r in rs), "com_correctio_fable": sum(r["fable"] > 0 for r in rs),
                        "com_correctio_os_dois": sum(r["opus"] > 0 and r["fable"] > 0 for r in rs),
                        "ocorrencias": sum(r["contagem"] for r in rs), "em_duas_frases": sum(r["duas_frases"] for r in rs),
                        "em_duas_frases_fable": sum(r["duas_frases_fable"] for r in rs)})
with open(os.path.join(dados, "correctio-resumo.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
for r in res:
    print(r)
