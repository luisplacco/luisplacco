"""Gera os cartoes dos projetos em destaque (SVG) para o README do perfil.
Uso: python gerar_cartoes.py pasta_saida
"""
import os, sys, textwrap
from xml.sax.saxutils import escape

SAIDA = sys.argv[1]
L, A = 440, 150
FUNDO, BORDA, VERDE, TEXTO, SUAVE = "#0d1117", "#238636", "#3fb950", "#c9d1d9", "#8b949e"
FONTE = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

PROJETOS = [
    ("laboratorio-de-bell", "Laboratório de Bell",
     "Simule o teste CHSH no navegador. Mude os ângulos e veja o efeito do ruído e das perdas de detecção.",
     "JavaScript", "#f1e05a"),
    ("hyperloglog-do-zero", "HyperLogLog do zero",
     "Conte valores distintos com 4 KiB de registros. Compare o erro de dois estimadores em Python puro.",
     "Python", "#3572A5"),
    ("ml-kem-do-zero", "ml-kem-do-zero",
     "Criptografia pós-quântica (ML-KEM, FIPS 203) do zero em Python puro, conferida com 501 vetores do NIST e um handshake TLS real.",
     "Python", "#3572A5"),
    ("ordenacao-adaptativa", "ordenacao-adaptativa",
     "Como o Python ordena listas: do Timsort ao Powersort, com o bug de 2015, reimplementados e testados contra o list.sort real.",
     "Python", "#3572A5"),
    ("snacktec", "SnackTec",
     "App de pedidos para cantinas escolares (meu TCC): cardápio, carrinho, acompanhamento do pedido e área do administrador.",
     "React Native", "#f1e05a"),
    ("snacktec-api", "SnackTec API",
     "API REST do SnackTec: login com JWT, senhas com bcrypt, produtos e pedidos em SQLite.",
     "Node.js", "#f1e05a"),
    ("setupdpc", "AndroidProvisioningLab",
     "Estudo de provisionamento corporativo de Android por NFC: gera, grava e relê a tag de Managed Provisioning.",
     "Kotlin", "#A97BFF"),
    ("relatorio-movimentacao", "Relatório de Movimentação",
     "App desktop que cruza a movimentação de aparelhos com o estoque pelo IMEI e agrupa tudo por origem e destino.",
     "Python", "#3572A5"),
]

# icone de repositorio (octicon repo, 16px)
ICONE = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8"
         "a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1"
         " 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0"
         "L5.4 15.7a.25.25 0 0 1-.4-.2Z")

os.makedirs(SAIDA, exist_ok=True)
for repo, titulo, descricao, linguagem, cor in PROJETOS:
    linhas = textwrap.wrap(descricao, width=52)[:4]
    p = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">'
         % (L, A, L, A, escape(titulo + ": " + descricao)),
         '<rect x="0.5" y="0.5" width="%d" height="%d" rx="8" fill="%s" stroke="%s"/>' % (L - 1, A - 1, FUNDO, BORDA),
         '<g transform="translate(20,22)" fill="%s"><path d="%s"/></g>' % (VERDE, ICONE),
         '<text x="44" y="35" font-family="%s" font-size="17" font-weight="600" fill="%s">%s</text>'
         % (FONTE, VERDE, escape(titulo))]
    for i, linha in enumerate(linhas):
        p.append('<text x="20" y="%d" font-family="%s" font-size="13.5" fill="%s">%s</text>'
                 % (63 + i * 19, FONTE, TEXTO, escape(linha)))
    p.append('<circle cx="26" cy="%d" r="5.5" fill="%s"/>' % (A - 20, cor))
    p.append('<text x="38" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
             % (A - 16, FONTE, SUAVE, escape(linguagem)))
    p.append("</svg>")
    open(os.path.join(SAIDA, repo + ".svg"), "w", encoding="utf-8", newline="\n").write("\n".join(p))
    print(repo, len(linhas), "linhas")
