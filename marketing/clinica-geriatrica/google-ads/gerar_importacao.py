#!/usr/bin/env python3
"""Gera um único CSV para importar a campanha de Pesquisa no Google Ads Editor
(Conta > Importar > De arquivo). A campanha entra PAUSADA para revisão antes de publicar."""
import csv, runpy
g = runpy.run_path("gerar_campanha.py")
CAMP, URL = g["CAMP"], g["URL"]
COLS = ["Campaign", "Campaign Type", "Networks", "Budget", "Budget type", "Bid Strategy Type", "Languages",
        "Location", "Campaign Status", "Ad Group", "Ad Group Status", "Max CPC", "Keyword", "Criterion Type",
        "Ad type"] + [f"Headline {i}" for i in range(1, 16)] + [f"Description {i}" for i in range(1, 5)] + \
       ["Description 1 position", "Path 1", "Path 2", "Final URL", "Status"]
linhas = []
def L(**k): linhas.append({c: k.get(c.replace(" ", "_"), "") for c in COLS})
L(Campaign=CAMP, Campaign_Type="Search", Networks="Google search", Budget="25.00", Budget_type="Daily",
  Bid_Strategy_Type="Maximize clicks", Languages="pt", Campaign_Status="Paused")
L(Campaign=CAMP, Location="Vitoria da Conquista, State of Bahia, Brazil")
for nome, d in g["GRUPOS"].items():
    if d["status"] != "Enabled":
        continue  # grupo de geriatria não é importado (decisão ética)
    L(Campaign=CAMP, Ad_Group=nome, Ad_Group_Status="Enabled", Max_CPC="2.50")
    for kw, tipo in d["kw"]:
        L(Campaign=CAMP, Ad_Group=nome, Keyword=kw, Criterion_Type=tipo, Status="Enabled")
    ad = dict(Campaign=CAMP, Ad_Group=nome, Ad_type="Responsive search ad", Description_1_position="1",
              Path_1="saude-do-idoso", Path_2="whatsapp", Final_URL=URL, Status="Enabled")
    for i, t in enumerate(g["TITULOS"], 1): ad[f"Headline_{i}"] = t
    for i, t in enumerate(g["DESCRICOES"], 1): ad[f"Description_{i}"] = t
    L(**ad)
for n in g["NEGATIVAS"] + ["geriatra", "geriatria", "especialista"]:
    L(Campaign=CAMP, Keyword=n, Criterion_Type="Campaign Negative Phrase")
with open("campanha-pesquisa-IMPORTAR.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(linhas)
print("OK:", len(linhas), "linhas")
