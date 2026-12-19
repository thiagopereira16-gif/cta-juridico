"""Urbanex v3: apresentação com fotos de fundo (padrão Novonor/Solví/SUMA), consultoria empresarial e painel de indicadores.
Fotos: Pexels e Unsplash (licenças Pexels e Unsplash, uso comercial gratuito), em site/img/."""
import os, sys, math
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(B, "..", "opcoes"))
from gerar_opcoes import OP, logo, suave, quebra, font
from PIL import Image, ImageDraw, ImageFilter
o = OP["A-areia-petroleo"]; PRI, SEC, AC, BG, TXT, SUB = o["pri"], o["sec"], o["ac"], o["bg"], o["txt"], o["sub"]
PRI2 = (11, 58, 70); BR = (255, 255, 255)
S1, S2, S3 = "Cidades inteligentes. Soluções reais.", "Do Brasil para o mundo: engenharia que transforma cidades.", "Urbanex. O futuro urbano, hoje."
W, H = 1920, 1080
IMG = os.path.join(B, "site", "img")

def foto(n, w, h, fx=.5, fy=.5):
    im = Image.open(os.path.join(IMG, n + ".jpg")).convert("RGBA")
    k = max(w / im.width, h / im.height); im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))
def grad(w, h, c, a0, a1, vertical=False):
    g = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(g); n = h if vertical else w
    for i in range(n):
        a = int(a0 + (a1 - a0) * i / max(1, n - 1))
        if vertical: d.line([(0, i), (w, i)], fill=c + (a,))
        else: d.line([(i, 0), (i, h)], fill=c + (a,))
    return g
def fundo(): return Image.new("RGBA", (W, H), BG + (255,))
def kick(d, x, y, t, cor=SEC):
    d.rectangle([x, y + 14, x + 44, y + 19], fill=AC); d.text((x + 60, y), t.upper(), font=font("Inter-SemiBold.otf", 26), fill=cor)
def titulo(d, x, y, t, mw, cor=PRI, tam=62):
    f = font("Inter-Bold.otf", tam); yy = y
    for ln in quebra(d, t, f, mw): d.text((x, yy), ln, font=f, fill=cor); yy += int(tam * 1.18)
    return yy
def texto(d, x, y, t, mw, cor=SUB, tam=29, fn="Inter-Regular.otf", esp=1.45):
    f = font(fn, tam); yy = y
    for ln in quebra(d, t, f, mw): d.text((x, yy), ln, font=f, fill=cor); yy += int(tam * esp)
    return yy
def rodape(im, n, escuro=False, x0=120, x1=W - 120):
    d = ImageDraw.Draw(im); c = (255, 255, 255, 60) if escuro else (220, 214, 204)
    d.line([(x0, 1000), (x1, 1000)], fill=c, width=2)
    im.alpha_composite(logo(o, 230, branco=escuro), (x0, 1018))
    d.text((x1, 1028), f"{n:02d}", font=font("Inter-SemiBold.otf", 24), fill=(220, 230, 232) if escuro else SUB, anchor="ra")
def sombra(im, box, r=10, a=34):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 4, y0 + 12, x1 + 4, y1 + 12], r, fill=(0, 0, 0, a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))

sl = []
# 1 capa: foto de cidade em tela cheia, degradê petróleo e recorte diagonal
im = foto("cidade-por-do-sol", W, H, .5, .55)
im.alpha_composite(grad(W, H, PRI2, 245, 40))
dg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(dg).polygon([(1500, 0), (W, 0), (W, H), (1240, H)], fill=SEC + (110,)); im.alpha_composite(dg)
d = ImageDraw.Draw(im); d.polygon([(1395, 640), (1410, 640), (1300, H), (1285, H)], fill=AC)
im.alpha_composite(logo(o, 520, branco=True), (120, 110))
kick(d, 120, 400, "Apresentação institucional", AC)
d.text((120, 450), "Cidades inteligentes.", font=font("Inter-Light.otf", 104), fill=BR)
d.text((120, 575), "Soluções reais.", font=font("Inter-Bold.otf", 104), fill=BR)
texto(d, 124, 730, "Limpeza urbana, resíduos, infraestrutura, engenharia e consultoria empresarial para o setor público e a iniciativa privada.", 900, (215, 230, 233), 32)
sl.append(im)

# 2 quem somos: foto à esquerda
im = fundo(); im.alpha_composite(foto("engenheiros", 820, H, .45), (0, 0))
d = ImageDraw.Draw(im); d.rectangle([820, 0, 832, H], fill=AC)
kick(d, 940, 120, "A Urbanex"); y = titulo(d, 940, 175, S2, 860, tam=58)
y = texto(d, 940, y + 20, "Engenharia, operação de campo, consultoria e tecnologia de gestão para entregar cidades mais limpas, seguras e eficientes, com integridade e transparência em cada contrato.", 860)
for i, (t, s) in enumerate([("Missão", "Transformar serviços urbanos em resultados mensuráveis."), ("Visão", "Referência nacional e internacional em soluções urbanas inteligentes."), ("Valores", "Ética, segurança, sustentabilidade, inovação e palavra cumprida.")]):
    yy = y + 36 + i * 132; d.rectangle([940, yy, 946, yy + 92], fill=SEC)
    d.text((970, yy), t, font=font("Inter-Bold.otf", 30), fill=PRI); texto(d, 970, yy + 42, s, 820, SUB, 26)
sl.append(im)

# 3 áreas de atuação: quatro cartões com foto
im = fundo(); d = ImageDraw.Draw(im); kick(d, 120, 100, "Áreas de atuação"); titulo(d, 120, 150, "Quatro frentes, uma só entrega: a cidade funcionando.", 1680, tam=56)
areas = [("caminhao-coleta", "01", "Limpeza urbana e resíduos", "Coleta, usinas de triagem, transbordo e destinação."),
         ("obra-rodovia", "02", "Infraestrutura e pavimentação", "Pavimentação, recapeamento, terraplenagem e drenagem."),
         ("obra-ponte-aerea", "03", "Engenharia e obras", "Gestão, execução e fiscalização técnica de obras."),
         ("consultoria", "04", "Consultoria empresarial", "Operações, custos, contratos, licitações e indicadores.")]
cw = (W - 240 - 3 * 30) // 4
for i, (n, num, t, s) in enumerate(areas):
    x = 120 + i * (cw + 30); y0, y1 = 300, 950; sombra(im, (x, y0, x + cw, y1))
    ph = foto(n, cw, y1 - y0, .5, .4); ph.alpha_composite(grad(cw, y1 - y0, PRI2, 0, 240, True))
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, y1 - y0 - 1], 14, fill=255)
    im.paste(ph, (x, y0), m); d = ImageDraw.Draw(im)
    d.text((x + 34, y1 - 300), num, font=font("Inter-Bold.otf", 30), fill=AC)
    yy = y1 - 255
    for ln in quebra(d, t, font("Inter-Bold.otf", 36), cw - 68): d.text((x + 34, yy), ln, font=font("Inter-Bold.otf", 36), fill=BR); yy += 44
    texto(d, x + 34, yy + 10, s, cw - 68, (210, 226, 229), 24, esp=1.35); d.rectangle([x + 34, y1 - 30, x + 110, y1 - 25], fill=AC)
sl.append(im)

# 3a usinas de triagem: esteira em tela cheia e a linha etapa por etapa
AVT = "Imagens ilustrativas (Pexels) de usinas de terceiros. Não retratam instalações, equipes ou obras da Urbanex."
def cartao_t(im, n, x, y, w, h, tag, cap, fx=.5, fy=.5):
    sombra(im, (x, y, x + w, y + h), 12, 26)
    ph = foto(n, w, h, fx, fy); ph.alpha_composite(grad(w, h, PRI2, 0, 235, True))
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 12, fill=255); im.paste(ph, (x, y), m)
    d = ImageDraw.Draw(im); d.text((x + 22, y + h - 80), tag.upper(), font=font("Inter-Bold.otf", 18), fill=AC)
    d.text((x + 22, y + h - 52), cap, font=font("Inter-SemiBold.otf", 25), fill=BR)
im = foto("triagem-esteira-elevatoria", W, H, .5, .5); im.alpha_composite(grad(W, H, PRI2, 250, 70)); im.alpha_composite(grad(W, H, PRI2, 0, 190, True)); d = ImageDraw.Draw(im)
kick(d, 120, 100, "Usinas de triagem", AC); y = titulo(d, 120, 155, "Esteiras, cabines e prensas: a usina de triagem no centro da gestão de resíduos.", 1180, BR, 58)
texto(d, 120, y + 12, "Projeto, implantação, operação e modernização de centrais de triagem, com linhas mecanizadas, produtividade por turno e rastreabilidade até a venda.", 1100, (214, 230, 233), 28)
ew = (W - 240 - 5 * 24) // 6
for i, (n, cp) in enumerate([("triagem-alemanha", "Recepção"), ("triagem-esteira-elevatoria", "Alimentação"), ("triagem-linha-galpao", "Triagem"),
                             ("triagem-cabine", "Cabines"), ("triagem-prensa", "Prensagem"), ("triagem-expedicao", "Expedição")]):
    x = 120 + i * (ew + 24); cartao_t(im, n, x, 600, ew, 310, f"Etapa {i + 1:02d}", cp)
    if i < 5: ImageDraw.Draw(im).rectangle([x + ew + 2, 752, x + ew + 22, 757], fill=AC)
d = ImageDraw.Draw(im); d.text((120, 944), AVT, font=font("Inter-Regular.otf", 19), fill=(200, 218, 222))
sl.append(im)

# 3b linhas de triagem em operação: mosaico
im = fundo(); d = ImageDraw.Draw(im); kick(d, 120, 100, "Usinas em operação"); titulo(d, 120, 150, "Linhas de triagem em movimento.", 1680, tam=56)
cartao_t(im, "triagem-cabine", 120, 290, 840, 650, "Cabine de triagem", "Triagem fina com equipe protegida", .5, .5)
bw = (W - 240 - 840 - 30 - 30) // 2; bh = (650 - 30) // 2
for i, (n, tg, cp) in enumerate([("triagem-esteira-verde", "Esteira de catação", "Separação por material"), ("triagem-pet", "Plásticos", "Separação de PET por cor"),
                                 ("triagem-esteira-aerea", "Transporte", "Esteira transportadora"), ("triagem-galpao", "Enfardamento", "Galpão de fardos")]):
    cartao_t(im, n, 990 + (i % 2) * (bw + 30), 290 + (i // 2) * (bh + 30), bw, bh, tg, cp)
d = ImageDraw.Draw(im); d.text((W - 120, 958), AVT, font=font("Inter-Regular.otf", 19), fill=SUB, anchor="ra")
sl.append(im)

# 4 serviços: grade compacta
im = fundo(); im = suave(im, (1750, 160), 420, SEC, 30); d = ImageDraw.Draw(im); kick(d, 120, 100, "Serviços"); titulo(d, 120, 150, "Da operação de campo à cidade inteligente.", 1680, tam=56)
sv = [("Limpeza urbana", "Varrição, capina, roçagem, lavagem e mutirões."), ("Coleta de resíduos", "Domiciliar, seletiva, volumosos e entulho."),
      ("Gestão de resíduos sólidos", "Transbordo, triagem, compostagem e destinação."), ("Áreas verdes e manutenção", "Praças, parques, canteiros e podas."),
      ("Pavimentação e vias", "Pavimentação, recapeamento e sinalização."), ("Terraplenagem e drenagem", "Movimentação de terra, galerias e saneamento."),
      ("Engenharia e obras", "Gestão, execução e fiscalização técnica."), ("Cidade inteligente", "GPS na frota, painéis e fiscalização digital.")]
for i, (t, s) in enumerate(sv):
    x = 120 + (i % 4) * (cw + 30); y = 300 + (i // 4) * 330; sombra(im, (x, y, x + cw, y + 300), 14, 22); d = ImageDraw.Draw(im)
    d.rounded_rectangle([x, y, x + cw, y + 300], 14, fill=BR); d.rectangle([x, y + 296, x + cw, y + 300], fill=SEC)
    d.ellipse([x + 32, y + 32, x + 96, y + 96], fill=PRI); d.text((x + 64, y + 64), f"{i + 1}", font=font("Inter-Bold.otf", 30), fill=AC, anchor="mm")
    yy = y + 120
    for ln in quebra(d, t, font("Inter-Bold.otf", 31), cw - 64): d.text((x + 32, yy), ln, font=font("Inter-Bold.otf", 31), fill=PRI); yy += 39
    texto(d, x + 32, yy + 8, s, cw - 64, SUB, 24, esp=1.35)
sl.append(im)

# 5 frota e equipamentos: mosaico de fotos
AVISO = "Imagens ilustrativas (Pexels). Não retratam frota própria nem obras executadas pela Urbanex."
def cartao(im, n, x, y, w, h, tag, cap, fx=.5, fy=.5):
    sombra(im, (x, y, x + w, y + h), 12, 26)
    ph = foto(n, w, h, fx, fy); ph.alpha_composite(grad(w, h, PRI2, 0, 235, True).crop((0, 0, w, h)))
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 12, fill=255); im.paste(ph, (x, y), m)
    d = ImageDraw.Draw(im); d.text((x + 26, y + h - 84), tag.upper(), font=font("Inter-Bold.otf", 19), fill=AC)
    d.text((x + 26, y + h - 54), cap, font=font("Inter-SemiBold.otf", 27), fill=BR)
im = fundo(); d = ImageDraw.Draw(im); kick(d, 120, 100, "Frota e equipamentos"); titulo(d, 120, 150, "Equipamento pesado, operação em escala.", 1680, tam=56)
cartao(im, "caminhao-coleta", 120, 290, 840, 650, "Coleta", "Caminhão compactador", .5, .5)
bw = (W - 240 - 840 - 30 - 30) // 2; bh = (650 - 30) // 2
for i, (n, tg, cp) in enumerate([("caminhao-cacamba", "Terraplenagem", "Caminhão basculante"), ("maquina-carregadeira", "Equipamentos", "Pá carregadeira"),
                                 ("caminhao-fora-de-estrada", "Agregados", "Caminhão fora de estrada"), ("terraplenagem", "Drenagem", "Escavação e carga")]):
    cartao(im, n, 990 + (i % 2) * (bw + 30), 290 + (i // 2) * (bh + 30), bw, bh, tg, cp)
d = ImageDraw.Draw(im); d.text((W - 120, 958), AVISO, font=font("Inter-Regular.otf", 19), fill=SUB, anchor="ra")
sl.append(im)

# 6 grandes obras: foto em tela cheia
im = foto("obra-ponte-aerea", W, H, .5, .5); im.alpha_composite(grad(W, H, PRI2, 250, 30)); d = ImageDraw.Draw(im)
d.polygon([(1180, 640), (1195, 640), (1136, 985), (1121, 985)], fill=AC)
kick(d, 120, 110, "Grandes obras", AC); y = titulo(d, 120, 165, "Infraestrutura que conecta cidades.", 820, BR, 64)
texto(d, 120, y + 14, "Pontes, viadutos, rodovias, drenagem e saneamento: engenharia para obras de grande porte, do planejamento à medição.", 800, (214, 230, 233), 29)
for i, (n, tg, cp) in enumerate([("obra-rodovia", "Rodovias", "Viadutos e acessos"), ("obra-ponte", "Obras de arte", "Pontes estaiadas")]):
    cartao(im, n, 120 + i * 420, 620, 390, 300, tg, cp)
d = ImageDraw.Draw(im); d.text((120, 944), AVISO, font=font("Inter-Regular.otf", 19), fill=(200, 218, 222))
sl.append(im)

# 7 inovação e economia circular: usina de recuperação energética ao fundo
AVISO2 = "Imagens ilustrativas (Pexels e Unsplash) de instalações de terceiros na Europa. Não retratam instalações, frota ou obras da Urbanex."
im = foto("usina-energia-porto", W, H, .5, .45); im.alpha_composite(grad(W, H, PRI2, 252, 60)); im.alpha_composite(grad(W, H, PRI2, 0, 200, True)); d = ImageDraw.Draw(im)
kick(d, 120, 100, "Inovação e economia circular", AC); y = titulo(d, 120, 155, "Do resíduo ao recurso: triagem, reciclagem e energia.", 1050, BR, 60)
texto(d, 120, y + 12, "O padrão das cidades de referência na Europa, levado ao planejamento, à estruturação de projetos e à operação no Brasil.", 980, (214, 230, 233), 28)
cw = (W - 240 - 3 * 28) // 4
for i, (n, tg, cp, fx) in enumerate([("triagem-alemanha", "Triagem mecanizada", "Centrais de triagem", .5), ("fardos-reciclaveis", "Reciclagem", "Enfardamento", .5),
                                     ("usina-energia-fosso", "Recuperação energética", "Resíduo em energia", .5), ("varredeira-noturna", "Limpeza urbana", "Varrição mecanizada", .6)]):
    cartao(im, n, 120 + i * (cw + 28), 560, cw, 350, tg, cp, fx, .5)
d = ImageDraw.Draw(im); d.text((120, 944), AVISO2, font=font("Inter-Regular.otf", 19), fill=(200, 218, 222))
sl.append(im)

# 8 consultoria empresarial: foto ao fundo
im = foto("consultoria", W, H, .5, .5); im.alpha_composite(grad(W, H, PRI2, 250, 175)); d = ImageDraw.Draw(im)
kick(d, 120, 100, "Consultoria empresarial", AC); titulo(d, 120, 150, "Inteligência de gestão para quem opera e para quem contrata.", 1680, BR, 54)
cs = [("Estruturação de operações", "Equipes, frota, rotas e turnos dimensionados."), ("Custos e formação de preços", "Planilhas, BDI e viabilidade econômico-financeira."),
      ("Inteligência em licitações", "Prospecção, análise técnica de editais e propostas."), ("Gestão de contratos", "Medição, indicadores e memórias de cálculo."),
      ("Resíduos e sustentabilidade", "Diagnóstico, planos de gerenciamento e economia circular."), ("Diagnóstico e eficiência", "Auditoria operacional e redução de custos.")]
c3 = (W - 240 - 2 * 30) // 3
for i, (t, s) in enumerate(cs):
    x = 120 + (i % 3) * (c3 + 30); y = 330 + (i // 3) * 280
    pn = Image.new("RGBA", (c3, 250), (255, 255, 255, 22)); m = Image.new("L", pn.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c3 - 1, 249], 14, fill=255)
    im.paste(Image.alpha_composite(im.crop((x, y, x + c3, y + 250)), pn), (x, y), m); d = ImageDraw.Draw(im)
    d.rounded_rectangle([x, y, x + c3, y + 250], 14, outline=(255, 255, 255, 70), width=2)
    d.ellipse([x + 30, y + 30, x + 86, y + 86], fill=AC); d.text((x + 58, y + 58), f"{i + 1:02d}", font=font("Inter-Bold.otf", 22), fill=PRI2, anchor="mm")
    d.text((x + 30, y + 110), t, font=font("Inter-Bold.otf", 31), fill=BR); texto(d, x + 30, y + 160, s, c3 - 60, (205, 222, 226), 24, esp=1.35)
d.text((120, 930), "Empresas de limpeza urbana  ·  Construtoras  ·  Grandes geradores  ·  Consórcios públicos  ·  Prefeituras", font=font("Inter-Medium.otf", 26), fill=AC)
sl.append(im)

# 6 painel de indicadores (ilustrativo)
im = fundo(); d = ImageDraw.Draw(im); kick(d, 120, 100, "Gestão orientada por dados"); titulo(d, 120, 150, "Cada contrato com o seu painel de indicadores.", 1680, tam=56)
pw = [720, 470, 470]; xs = [120, 870, 1370]
for k in range(3): sombra(im, (xs[k], 290, xs[k] + pw[k], 900), 16, 22); ImageDraw.Draw(im).rounded_rectangle([xs[k], 290, xs[k] + pw[k], 900], 16, fill=BR)
d = ImageDraw.Draw(im)
d.text((160, 325), "Toneladas coletadas por mês", font=font("Inter-SemiBold.otf", 24), fill=SUB); d.text((160, 362), "Produtividade", font=font("Inter-Bold.otf", 40), fill=PRI)
vals = [52, 61, 58, 70, 66, 78, 74, 83]; lb = ["Jan", "Fev", "Mar", "Abr", "Mai", "Meta", "Jun", "Jul"]; bw = 62
for i, v in enumerate(vals):
    x = 165 + i * 80; top = 830 - int(v * 3.9); cor = AC if lb[i] == "Meta" else (SEC if i % 2 else PRI)
    d.rounded_rectangle([x, top, x + bw, 830], 6, fill=cor); d.text((x + bw / 2, 845), lb[i], font=font("Inter-Medium.otf", 20), fill=SUB, anchor="ma")
d.line([(160, 830), (800, 830)], fill=(220, 214, 204), width=2)
d.text((910, 325), "Rotas cumpridas no prazo", font=font("Inter-SemiBold.otf", 24), fill=SUB)
cx, cy, r = 1105, 600, 150; d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(236, 240, 240), width=34)
d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + int(360 * .96), fill=SEC, width=34)
d.text((cx, cy), "96%", font=font("Inter-Bold.otf", 64), fill=PRI, anchor="mm"); d.text((cx, cy + 60), "no prazo", font=font("Inter-Medium.otf", 24), fill=SUB, anchor="mm")
d.text((1410, 325), "Chamados resolvidos em até 48 h", font=font("Inter-SemiBold.otf", 24), fill=SUB); d.text((1410, 362), "Atendimento", font=font("Inter-Bold.otf", 40), fill=PRI)
pts = [(1410, 800), (1470, 780), (1530, 784), (1590, 720), (1650, 704), (1710, 650), (1770, 630), (1800, 560)]
ar = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ar).polygon(pts + [(1800, 860), (1410, 860)], fill=SEC + (60,)); im.alpha_composite(ar)
d = ImageDraw.Draw(im); d.line(pts, fill=PRI, width=6, joint="curve")
for p in pts: d.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=AC)
d.text((120, 925), "Painel ilustrativo, com dados fictícios, para demonstrar o formato de acompanhamento oferecido ao contratante.", font=font("Inter-Regular.otf", 22), fill=SUB)
sl.append(im)

# 7 setor público: foto à direita
im = fundo(); im.alpha_composite(foto("varricao", 820, H, .35), (1100, 0))
im.alpha_composite(grad(820, H, PRI2, 120, 0), (1100, 0)); d = ImageDraw.Draw(im); d.rectangle([1088, 0, 1100, H], fill=AC)
kick(d, 120, 120, "Setor público"); y = titulo(d, 120, 175, "Preparada para o contrato público.", 900, tam=60)
y = texto(d, 120, y + 20, "Licitações e contratos administrativos de municípios, estados, União e consórcios públicos, com planejamento, execução e prestação de contas conforme a Lei 14.133/2021 e a Política Nacional de Resíduos Sólidos.", 900)
for i, t in enumerate(["Prefeituras", "Governos estaduais", "Órgãos federais", "Consórcios públicos", "Autarquias e empresas públicas", "Iniciativa privada"]):
    x = 120 + (i % 2) * 460; yy = y + 40 + (i // 2) * 96; d.rectangle([x, yy, x + 430, yy + 76], fill=BR); d.rectangle([x, yy, x + 6, yy + 76], fill=SEC)
    d.text((x + 28, yy + 38), t, font=font("Inter-SemiBold.otf", 27), fill=PRI, anchor="lm")
sl.append(im)

# 8 método
im = fundo(); im = suave(im, (200, 950), 380, SEC, 35); d = ImageDraw.Draw(im); kick(d, 120, 100, "Método"); titulo(d, 120, 150, "Como trabalhamos.", 1680, tam=56)
et = [("Diagnóstico", "Levantamento em campo e dados"), ("Planejamento", "Dimensionamento e cronograma"), ("Mobilização", "Equipe, frota e segurança"), ("Execução", "Operação com metas diárias"), ("Medição", "Indicadores e relatórios")]
for i, (t, s) in enumerate(et):
    x = 120 + i * 345
    if i < 4: d.line([(x + 110, 470), (x + 335, 470)], fill=AC, width=4)
    d.ellipse([x, 420, x + 100, 520], fill=PRI); d.text((x + 50, 470), f"{i + 1:02d}", font=font("Inter-Bold.otf", 36), fill=BR, anchor="mm")
    d.text((x, 560), t, font=font("Inter-Bold.otf", 36), fill=PRI); texto(d, x, 615, s, 290, SUB, 27)
sl.append(im)

# 9 portfólio (somente com atestado)
im = fundo(); d = ImageDraw.Draw(im); kick(d, 120, 100, "Portfólio"); titulo(d, 120, 150, "Experiência que se comprova.", 1680, tam=56)
for i in range(4):
    x = 120 + i * (cw + 30); y = 300; sombra(im, (x, y, x + cw, y + 620), 14, 22); d = ImageDraw.Draw(im)
    d.rounded_rectangle([x, y, x + cw, y + 620], 14, fill=BR); d.rounded_rectangle([x, y, x + cw, y + 300], 14, fill=(232, 236, 236)); d.rectangle([x, y + 280, x + cw, y + 300], fill=(232, 236, 236))
    d.text((x + cw / 2, y + 150), "[Foto da obra]", font=font("Inter-Medium.otf", 26), fill=SUB, anchor="mm")
    d.text((x + 30, y + 330), f"[Obra ou serviço {i + 1}]", font=font("Inter-Bold.otf", 30), fill=PRI)
    texto(d, x + 30, y + 385, "Contratante, município, período e volume. Inserir somente com atestado em nome da Urbanex.", cw - 60, SUB, 24)
sl.append(im)

# 10 contato: foto ao fundo
im = foto("pavimentacao-londrina", W, H, .5, .6); im.alpha_composite(grad(W, H, PRI2, 245, 150)); d = ImageDraw.Draw(im)
im.alpha_composite(logo(o, 640, branco=True), (120, 150))
d.text((120, 420), "Urbanex.", font=font("Inter-Light.otf", 84), fill=BR); d.text((120 + d.textlength("Urbanex. ", font=font("Inter-Light.otf", 84)), 420), "O futuro urbano, hoje.", font=font("Inter-Bold.otf", 84), fill=BR)
for i, t in enumerate(["Thiago Nunes Pereira  |  Diretor Comercial", "+55 (77) [PREENCHER]", "[PREENCHER]@urbanex.com.br  |  www.urbanex.com.br", "Vitória da Conquista – BA  |  Brasil"]):
    d.text((120, 590 + i * 62), t, font=font("Inter-SemiBold.otf" if i == 0 else "Inter-Medium.otf", 34), fill=AC if i == 0 else (225, 236, 238))
d.text((W - 120, 1030), "Imagens: Pexels e Unsplash", font=font("Inter-Regular.otf", 18), fill=(190, 210, 214), anchor="ra")
sl.append(im)

for n, s in enumerate(sl, 1):
    if 1 < n < len(sl): rodape(s, n, escuro=(n in (4, 8, 9, 10)), x0=940 if n == 2 else 120, x1=1000 if n == 12 else W - 120)
A = os.path.join(B, "apresentacao"); os.makedirs(A, exist_ok=True); rgb = [s.convert("RGB") for s in sl]
rgb[0].save(f"{A}/urbanex-apresentacao-v3.pdf", save_all=True, append_images=rgb[1:], resolution=150)
from pptx import Presentation
from pptx.util import Emu
p = Presentation(); p.slide_width, p.slide_height = Emu(12192000), Emu(6858000)
for i, s in enumerate(rgb, 1):
    fn = f"{A}/_s{i}.jpg"; s.save(fn, quality=90); x = p.slides.add_slide(p.slide_layouts[6]); x.shapes.add_picture(fn, 0, 0, p.slide_width, p.slide_height); os.remove(fn)
p.save(f"{A}/urbanex-apresentacao-v3.pptx")
t = Image.new("RGB", (480 * 2, 270 * ((len(rgb) + 1) // 2)), "white")
for i, s in enumerate(rgb): t.paste(s.resize((480, 270)), ((i % 2) * 480, (i // 2) * 270))
t.save(f"{A}/previa.png")
print("ok", len(sl))
