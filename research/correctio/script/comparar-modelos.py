"""Compara Sonnet, Opus e Haiku escrevendo os mesmos 168 textos, contados pelo mesmo avaliador (o Opus, definição 2).

Uso: python3 comparar-modelos.py
Lê _dados/recontagem-opus.json (a contagem do Opus sobre os textos do Sonnet, sem os trechos de gente),
_dados/contagem-textos-opus.json e _dados/contagem-textos-haiku.json (a contagem do Opus sobre os textos de cada um).
Aqui vale a contagem de um avaliador só, para os três escritores serem medidos do mesmo jeito; por isso os números do Sonnet
ficam um pouco acima dos da recontagem, que usa o menor entre Opus e Fable.
Gera _dados/modelos-por-texto.csv e _dados/modelos-resumo.csv. Palavras contadas por espaços.
"""
import csv, json, os
here = os.path.dirname(os.path.abspath(__file__))
dados = os.path.join(here, "..", "_dados")
FORMAS = ("mesma-frase", "frases-separadas", "lista-de-negacoes")
CURTOS = ("linkedin", "abertura", "explicacao", "produto")
FONTES = {"sonnet": "recontagem-opus.json", "opus": "contagem-textos-opus.json", "haiku": "contagem-textos-haiku.json"}

rows = []
for escritor, arq in FONTES.items():
    caminho = os.path.join(dados, arq)
    if not os.path.exists(caminho):
        print("falta", arq)
        continue
    for r in json.load(open(caminho)):
        if r["cond"] == "gente" or r.get("ocorrencias") is None:
            continue
        oc = r["ocorrencias"]
        row = {"escritor": escritor, "grupo": "curto" if r["task"] in CURTOS else "longo", "pedido": r["task"],
               "idioma": r["lang"], "condicao": r["cond"], "repeticao": r["run"],
               "palavras": r.get("palavras") or len(r["response"].split()), "contagem": len(oc)}
        for forma in FORMAS:
            row[forma] = sum(x["forma"] == forma for x in oc)
        rows.append(row)
with open(os.path.join(dados, "modelos-por-texto.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def resumo(rs, **chaves):
    palavras = sum(r["palavras"] for r in rs)
    oc = sum(r["contagem"] for r in rs)
    d = {**chaves, "textos": len(rs), "com_padrao": sum(r["contagem"] > 0 for r in rs), "ocorrencias": oc,
         "palavras": palavras, "palavras_por_texto": round(palavras / len(rs)), "por_mil_palavras": round(1000 * oc / palavras, 1)}
    for forma in FORMAS:
        d[forma] = sum(r[forma] for r in rs)
    return d

res = []
for gr in ("curto", "longo"):
    for c in sorted({r["condicao"] for r in rows if r["grupo"] == gr}):
        for idioma in ("todos", "en", "pt"):
            for escritor in FONTES:
                rs = [r for r in rows if r["escritor"] == escritor and r["grupo"] == gr and r["condicao"] == c and idioma in ("todos", r["idioma"])]
                if rs:
                    res.append(resumo(rs, grupo=gr, condicao=c, idioma=idioma, escritor=escritor))
with open(os.path.join(dados, "modelos-resumo.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
for r in res:
    if r["idioma"] == "todos":
        print(r["grupo"], r["condicao"][:1], r["escritor"].ljust(6), f'{r["com_padrao"]}/{r["textos"]}', "oc", r["ocorrencias"],
              "/mil", r["por_mil_palavras"], "pal/texto", r["palavras_por_texto"], "| uma frase", r["mesma-frase"],
              "duas frases", r["frases-separadas"], "lista", r["lista-de-negacoes"])
