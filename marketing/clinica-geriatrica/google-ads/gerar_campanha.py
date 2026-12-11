#!/usr/bin/env python3
"""Gera os CSVs da campanha de Pesquisa para importação no Google Ads Editor e valida os limites de caracteres."""
import csv, sys

CAMP = "Pesquisa | Dra. Lays Reis | Vitória da Conquista"
# Endereço do site: passe o domínio próprio como argumento quando existir
# (ex.: python3 gerar_campanha.py https://www.dralaysreis.com.br/)
BASE = sys.argv[1] if len(sys.argv) > 1 else "https://thiagopereira16-gif.github.io/site-dra-lays-reis/"
URL = BASE + "?utm_source=google-ads&utm_medium=cpc&utm_campaign=busca-vca"
FORMULA = "Dra. Lays Reis, médica, CRM-BA 36245. Atendimento ao idoso em Vitória da Conquista."

GRUPOS = {
    "Marca – nome da médica": {
        "status": "Enabled",
        "kw": [("dra lays reis", "Phrase"), ("lays reis medica", "Phrase"), ("lays reis", "Exact"),
               ("dra lays", "Phrase"), ("lays santana reis", "Phrase"), ("medica lays reis vitoria da conquista", "Phrase")],
    },
    "Médico para idoso": {
        "status": "Enabled",
        "kw": [("medico para idoso vitoria da conquista", "Phrase"), ("medico de idoso", "Phrase"),
               ("consulta para idoso", "Phrase"), ("saude do idoso vitoria da conquista", "Phrase"),
               ("medico para idosos", "Phrase"), ("clinico para idoso", "Phrase"),
               ("medico para meu pai", "Phrase"), ("medico para minha mae", "Phrase")],
    },
    "Temas – memória, quedas e remédios": {
        "status": "Enabled",
        "kw": [("idoso esquecendo muito", "Phrase"), ("avaliacao de memoria idoso", "Phrase"),
               ("idoso caindo muito", "Phrase"), ("idoso com muitos remedios", "Phrase"),
               ("revisao de medicamentos idoso", "Phrase"), ("medico para avaliar idoso", "Phrase")],
    },
    "Geriatria – PAUSADO (decisão ética)": {
        "status": "Paused",
        "kw": [("geriatria vitoria da conquista", "Phrase"), ("geriatra vitoria da conquista", "Phrase"),
               ("consulta geriatrica", "Phrase")],
    },
}

NEGATIVAS = ["vaga", "vagas", "emprego", "salario", "concurso", "curso", "cursos", "residencia", "residência",
             "pos graduacao", "faculdade", "pdf", "o que é", "o que e", "significado", "gratis", "gratuito",
             "sus", "asilo", "casa de repouso", "lar de idosos", "cuidador vaga", "veterinario", "dentista",
             "convenio", "plano de saude", "unimed", "hapvida", "planserv"]

TITULOS = [
    "Dra. Lays Reis – Médica", "Atendimento ao Idoso", "Vitória da Conquista – BA", "Agende pelo WhatsApp",
    "Consulta para Idosos", "Atendimento Humanizado", "Revisão de Medicamentos", "Avaliação Global do Idoso",
    "Atendimento Particular", "Família Junto na Consulta", "Tempo para Ouvir o Paciente",
    "Fale Direto com a Médica", "Cuidado Integral ao Idoso", "Quedas, Memória e Remédios", "Bairro Candeias",
]
DESCRICOES = [
    FORMULA,  # fixada na posição 1: nome e CRM sempre visíveis em todo anúncio
    "Consulta com tempo para ouvir o paciente e a família. Agende pelo WhatsApp.",
    "Avaliação global, revisão de medicamentos e plano de cuidado. Av. Jorge Teixeira, 29.",
    "Atendimento particular. Converse com a assistente e fale direto com a médica.",
]
SITELINKS = [("Fale pelo WhatsApp", "Converse com a assistente", "Agende sua consulta", "#atendimento"),
             ("Como é o atendimento", "Avaliação global do idoso", "Família junto na consulta", "#atendimento"),
             ("Conteúdos de saúde", "Dúvidas e pesquisas", "Novos textos toda semana", "conteudos/"),
             ("Onde fica", "Av. Jorge Teixeira, 29", "Candeias, sala 607", "#onde")]
FRASES = ["Atendimento Particular", "Família Bem-vinda", "Agendamento pelo WhatsApp", "Bairro Candeias",
          "Revisão de Medicamentos", "Avaliação Global"]


def checa(txt, lim, rot):
    if len(txt) > lim:
        sys.exit(f"ERRO: {rot} com {len(txt)} caracteres (limite {lim}): {txt}")


for t in TITULOS: checa(t, 30, "Título")
for d in DESCRICOES: checa(d, 90, "Descrição")
for s in SITELINKS: checa(s[0], 25, "Sitelink"); checa(s[1], 35, "Sitelink linha 1"); checa(s[2], 35, "Sitelink linha 2")
for f in FRASES: checa(f, 25, "Frase de destaque")

with open("palavras-chave.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Campaign", "Ad group", "Ad group status", "Keyword", "Criterion Type", "Final URL"])
    for g, d in GRUPOS.items():
        for kw, tipo in d["kw"]:
            w.writerow([CAMP, g, d["status"], kw, tipo, URL])
    for n in NEGATIVAS:
        w.writerow([CAMP, "", "", n, "Campaign Negative Phrase", ""])

with open("anuncios.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    cab = ["Campaign", "Ad group", "Ad type"]
    cab += [f"Headline {i}" for i in range(1, 16)] + [f"Description {i}" for i in range(1, 5)]
    cab += ["Description 1 position", "Path 1", "Path 2", "Final URL"]
    w.writerow(cab)
    for g in GRUPOS:
        w.writerow([CAMP, g, "Responsive search ad"] + TITULOS + DESCRICOES + ["1", "saude-do-idoso", "whatsapp", URL])

print("OK:", len(TITULOS), "títulos,", len(DESCRICOES), "descrições, todos dentro dos limites.")
print("Palavras-chave:", sum(len(d['kw']) for d in GRUPOS.values()), "| negativas:", len(NEGATIVAS))
