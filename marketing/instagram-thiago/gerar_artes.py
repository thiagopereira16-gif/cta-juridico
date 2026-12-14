"""Gera as artes (carrosseis 1080x1350) do Instagram pessoal-profissional."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artes")
os.makedirs(D, exist_ok=True)
W, H = 1080, 1350
NAVY, GOLD, WHITE, SOFT = (11, 31, 58), (201, 162, 74), (255, 255, 255), (190, 200, 215)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
ASS = "Thiago Nunes Pereira  |  Estratégia Comercial"

def wrap(d, txt, fnt, maxw):
    out = []
    for par in txt.split("\n"):
        line = ""
        for w in par.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=fnt) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def bloco(d, txt, y, nome, tam, cor, maxw=880, esp=1.25):
    while True:
        f = font(nome, tam); ls = wrap(d, txt, f, maxw)
        if len(ls) * tam * esp < H - y - 220 or tam < 30: break
        tam -= 4
    for l in ls:
        d.text((100, y), l, font=f, fill=cor); y += int(tam * esp)
    return y

def base(i, n):
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    d.rectangle([100, 110, 220, 118], fill=GOLD)
    d.text((100, H - 130), ASS, font=font("Inter-Medium.otf", 28), fill=SOFT)
    d.text((W - 100, H - 130), f"{i}/{n}", font=font("Inter-Medium.otf", 28), fill=GOLD, anchor="ra")
    return im, d

def carrossel(cod, capa_sup, capa, slides, fecho):
    n = len(slides) + 2
    im, d = base(1, n)
    d.text((100, 170), capa_sup.upper(), font=font("Inter-SemiBold.otf", 34), fill=GOLD)
    bloco(d, capa, 260, "Inter-Bold.otf", 92, WHITE, esp=1.12)
    d.text((100, H - 220), "Arraste para o lado  →", font=font("Inter-Medium.otf", 32), fill=GOLD)
    im.save(f"{D}/{cod}-01.png")
    for k, (tit, txt) in enumerate(slides, 2):
        im, d = base(k, n)
        d.text((100, 170), f"{k-1:02d}", font=font("Inter-Bold.otf", 120), fill=GOLD)
        y = bloco(d, tit, 340, "Inter-Bold.otf", 64, WHITE, esp=1.15)
        bloco(d, txt, y + 40, "Inter-Regular.otf", 44, SOFT, esp=1.4)
        im.save(f"{D}/{cod}-{k:02d}.png")
    im, d = base(n, n)
    y = bloco(d, fecho, 300, "Inter-Bold.otf", 72, WHITE, esp=1.18)
    d.text((100, y + 60), "Salve este post e compartilhe com quem lidera.", font=font("Inter-Medium.otf", 36), fill=GOLD)
    im.save(f"{D}/{cod}-{n:02d}.png")

def unica(cod, sup, txt, ref):
    im, d = base(1, 1)
    d.text((100, 170), sup.upper(), font=font("Inter-SemiBold.otf", 34), fill=GOLD)
    y = bloco(d, txt, 330, "Inter-Bold.otf", 80, WHITE, esp=1.2)
    d.text((100, y + 50), ref, font=font("Inter-Medium.otf", 40), fill=GOLD)
    im.save(f"{D}/{cod}.png")

carrossel("post02-escolher-melhor", "Estratégia comercial",
  "Estratégia comercial não é vender mais. É escolher melhor.",
  [("Tenho capacidade real de entregar?", "Equipe, equipamentos, caixa e prazo. Contrato que não se executa bem vira prejuízo e desgaste de reputação."),
   ("A margem suporta o risco?", "Preço agressivo sem colchão para imprevistos não é estratégia: é aposta."),
   ("Esse contrato me aproxima de onde quero estar?", "Cada oportunidade deve servir ao plano da empresa, não apenas ao faturamento do mês.")],
  "Crescer é consequência de boas escolhas, não de muitas escolhas.")

carrossel("post04-planejamento", "Contratações públicas",
  "Contratações públicas: o jogo se ganha no planejamento.",
  [("Leia o edital antes da pressa", "Quem lê na véspera disputa preço. Quem estuda com antecedência disputa estratégia."),
   ("Monte a planilha de custos com método", "Cada insumo, encargo e risco precisa estar demonstrado. Planilha frágil não se sustenta na diligência."),
   ("Organize a documentação de forma permanente", "Habilitação em dia não se faz na semana da sessão. É rotina de gestão."),
   ("Pense na execução desde o início", "Ganhar é a metade do caminho. A outra metade é entregar com qualidade e margem.")],
  "Preparação é a vantagem competitiva mais subestimada.")

carrossel("post05-licoes-2026", "Balanço do ano",
  "5 lições de gestão que 2026 confirmou.",
  [("Caixa é rei", "Lucro no papel não paga a folha. Fluxo de caixa é indicador diário."),
   ("Processo vence improviso", "O que é repetido precisa estar escrito, medido e melhorado."),
   ("Equipe certa vale mais que contrato grande", "Pessoas boas multiplicam resultado; pessoas erradas multiplicam problemas."),
   ("Relacionamento se constrói antes da necessidade", "Confiança não se improvisa na hora da negociação."),
   ("Disciplina supera motivação", "Motivação oscila. Rotina bem desenhada entrega todos os dias.")],
  "Que 2027 seja o ano de colocar essas lições em prática.")

carrossel("post10-business-plan", "Gestão de negócios",
  "Business plan em uma página.",
  [("Problema", "Qual dor real o seu negócio resolve, e para quem?"),
   ("Solução e diferencial", "O que você entrega de forma melhor, mais rápida ou mais segura que os outros?"),
   ("Mercado", "Quem compra, quanto compra e como decide a compra."),
   ("Números", "Investimento, receita esperada, margem e ponto de equilíbrio."),
   ("Próximos passos", "Três ações concretas, com responsável e prazo.")],
  "Se não cabe em uma página, ainda não está claro.")

carrossel("post13-diretor-comercial", "Liderança comercial",
  "Diretor comercial ou vendedor sênior?",
  [("O vendedor fecha negócios", "O diretor constrói o sistema que fecha negócios de forma recorrente."),
   ("Prospecção com método", "Mapa de oportunidades, critérios de escolha e calendário de ações."),
   ("Indicadores à vista", "Taxa de conversão, margem por contrato e previsibilidade de receita."),
   ("Pessoas e processos", "Treinar a equipe e documentar o caminho é o que permite escalar.")],
  "O papel do diretor é construir o sistema que vende.")

unica("post01-fe-semana", "Segunda-feira", "“Tudo posso naquele que me fortalece.”", "Filipenses 4:13")
unica("post09-ano-novo", "Feliz 2027", "“Consagre ao Senhor tudo o que você faz, e os seus planos serão bem-sucedidos.”", "Provérbios 16:3")
print(len(os.listdir(D)))
