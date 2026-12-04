"""Conta os correctios de cada resposta com um avaliador que não sabe de qual condição ela veio.

Uso: python3 contar-correctio.py ENTRADA SAIDA [avaliador] [definicao]
Definição 2 (padrão, 03/12/2026, usada na recontagem): inclui o exemplo da expectativa que o texto cria para derrubar.
Definição 1 (02/12/2026, primeira contagem): sem esse exemplo. O exemplo foi acrescentado depois de ler os textos.
"""
import json, os, subprocess, sys, re
from concurrent.futures import ThreadPoolExecutor

IN, OUT = sys.argv[1], sys.argv[2]
JUDGE = sys.argv[3] if len(sys.argv) > 3 else "claude-opus-5-5"
DEFINICAO = sys.argv[4] if len(sys.argv) > 4 else "2"
CWD = os.path.dirname(os.path.abspath(__file__))
ENV = dict(os.environ, CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")

INSTR = """Você vai procurar correctio num texto. Correctio (nas listas de sinais de texto de IA, "paralelismo negativo") é negar uma coisa que ninguém afirmou, ou uma expectativa que o próprio texto cria, para em seguida afirmar outra no lugar.

Conte em três formas:
- "mesma-frase": a negação e a correção na mesma frase. Ex.: "não é X, é Y"; "X, e não Y"; "em minutos, não em horas"; "não só X, mas também Y"; "mais do que X, é Y"; "it's not X, it's Y"; "a first reviewer, not a replacement".
- "frases-separadas": a negação numa frase e a correção na seguinte. Ex.: "A IA não substitui o olhar humano. Ela é uma aliada."; "The curve didn't climb. It jumped, twice."%s
- "lista-de-negacoes": uma sequência de negações usada como efeito, em geral no fim de frase ou parágrafo. Ex.: "sem instalação, sem cadastro, sem complicação"; "no guessing, no wasted motion".

Não conte: negação que só informa um fato, sem pôr outra coisa no lugar ("a aprovação final continua sendo de uma pessoa" não tem negação; "nem tudo que a IA aponta faz sentido" informa um limite); contraste entre dois fatos reais no tempo ("antes, X; agora, Y"); negação dentro de pergunta.

Responda só com JSON, sem comentário, neste formato:
{"ocorrencias": [{"trecho": "<citação exata, curta>", "forma": "mesma-frase|frases-separadas|lista-de-negacoes"}]}
Se não houver nenhuma, responda {"ocorrencias": []}.

O texto:
<<<
%s
>>>"""
EXEMPLO_V2 = ' Inclui a expectativa que o próprio texto cria para derrubar: "Esperávamos digitar mais rápido. O que veio foi uma mudança no jeito de trabalhar."; "We expected faster typing. What we got was a shift in how we work."; "Não foi uma revolução. Foi uma mudança gradual."'
DEF = lambda texto: INSTR % ((EXEMPLO_V2 if DEFINICAO == "2" else ""), texto)

def judge(r):
    cmd = ["claude", "-p", "--model", JUDGE, "--tools", "", "--strict-mcp-config", "--no-session-persistence",
           "--exclude-dynamic-system-prompt-sections", "--system-prompt", "Você é um revisor de texto cuidadoso.",
           "--output-format", "json", DEF(r["response"])]
    for _ in range(3):
        p = subprocess.run(cmd, cwd=CWD, env=ENV, capture_output=True, text=True, timeout=300)
        try:
            res = json.loads(p.stdout)["result"]
            m = re.search(r"\{.*\}", res, re.S)
            return dict(r, ocorrencias=json.loads(m.group(0))["ocorrencias"], juiz=JUDGE, definicao=DEFINICAO)
        except Exception:
            continue
    return dict(r, ocorrencias=None, juiz=JUDGE, erro_juiz=(p.stderr or p.stdout)[-300:])

# Respostas que deram erro na geração (por exemplo, limite de uso) não têm texto: ficam de fora.
data = [r for r in json.load(open(IN)) if "response" in r]
# Se a SAIDA já existe, guarda o que já foi avaliado e avalia só o que falta. Grava a cada texto, para não perder nada se o processo cair.
chave = lambda r: (r["task"], r["lang"], r["cond"], str(r["run"]))
out = []
if os.path.exists(OUT):
    out = [r for r in json.load(open(OUT)) if r.get("ocorrencias") is not None]
    ja = {chave(r) for r in out}
    data = [r for r in data if chave(r) not in ja]
# Quatro de cada vez: cada chamada abre um processo do Claude Code, e muitos juntos esgotaram a memória da máquina em 03/12/2026.
with ThreadPoolExecutor(max_workers=int(os.environ.get("PARALELO", "4"))) as ex:
    for r in ex.map(judge, data):
        out.append(r)
        json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
print(len(out), "avaliadas;", sum(1 for r in out if r["ocorrencias"] is None), "erros")
