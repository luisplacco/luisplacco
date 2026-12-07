"""Gera a animacao da cobrinha comendo o grafico de contribuicoes (SVG com SMIL).
Uso: python gerar_cobrinha.py calendario.json pasta_saida
"""
import json, sys, os

dados = json.load(open(sys.argv[1], encoding="utf-8"))
saida = sys.argv[2]
semanas = dados["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
NIVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

PASSO, CEL, MARGEM = 16, 12, 14
ncol = len(semanas)
largura = MARGEM * 2 + ncol * PASSO - (PASSO - CEL)
altura = MARGEM * 2 + 7 * PASSO - (PASSO - CEL)

# grade[(coluna, linha)] = nivel; semanas incompletas ficam sem celula
grade = {}
for c, sem in enumerate(semanas):
    for dia in sem["contributionDays"]:
        grade[(c, dia["weekday"])] = NIVEL[dia["contributionLevel"]]

# caminho em zigue-zague: desce uma coluna, sobe a seguinte
caminho = []
for c in range(ncol):
    linhas = range(7) if c % 2 == 0 else range(6, -1, -1)
    caminho += [(c, l) for l in linhas]
total = len(caminho) - 1
SEG_POR_CEL = 0.11
dur = round(total * SEG_POR_CEL, 2)

def centro(c, l):
    return MARGEM + c * PASSO + CEL / 2, MARGEM + l * PASSO + CEL / 2

d = "M" + " L".join("%g,%g" % centro(c, l) for c, l in caminho)

def svg(paleta):
    vazio, niveis, cobra, fundo = paleta
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
         % (largura, altura, largura, altura)]
    if fundo:
        p.append('<rect width="100%%" height="100%%" rx="8" fill="%s"/>' % fundo)
    for k, (c, l) in enumerate(caminho):
        if (c, l) not in grade:
            continue
        x, y = MARGEM + c * PASSO, MARGEM + l * PASSO
        n = grade[(c, l)]
        if n == 0:
            p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="2.5" fill="%s"/>' % (x, y, CEL, CEL, vazio))
            continue
        f = max(0.001, min(0.96, k / total))
        cor = niveis[n - 1]
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="2.5" fill="%s">'
                 '<animate attributeName="fill" dur="%gs" repeatCount="indefinite" calcMode="discrete" '
                 'values="%s;%s;%s" keyTimes="0;%.4f;0.985"/></rect>'
                 % (x, y, CEL, CEL, cor, dur, cor, vazio, cor, f))
    # cobra: cabeca + corpo, cada gomo uma celula atras do anterior
    tamanhos = [14, 12.5, 11, 9.5, 8]
    for i in reversed(range(len(tamanhos))):
        t = tamanhos[i]
        inicio = "0s" if i == 0 else "-%gs" % round(dur - i * SEG_POR_CEL, 3)
        p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s">'
                 '<animateMotion dur="%gs" begin="%s" repeatCount="indefinite" path="%s"/></rect>'
                 % (-t / 2, -t / 2, t, t, t / 3.2, cobra, dur, inicio, d))
    p.append("</svg>")
    return "\n".join(p)

claro = ("#ebedf0", ["#9be9a8", "#40c463", "#30a14e", "#216e39"], "#7c3aed", None)
escuro = ("#161b22", ["#0e4429", "#006d32", "#26a641", "#39d353"], "#a78bfa", None)
os.makedirs(saida, exist_ok=True)
open(os.path.join(saida, "github-snake.svg"), "w", encoding="utf-8").write(svg(claro))
open(os.path.join(saida, "github-snake-dark.svg"), "w", encoding="utf-8").write(svg(escuro))
com = sum(1 for v in grade.values() if v)
print("colunas", ncol, "celulas", len(grade), "com contribuicao", com, "duracao", dur, "s", "tamanho", largura, "x", altura)
