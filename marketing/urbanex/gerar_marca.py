"""Identidade visual Urbanex: logo, marca d'água, cartão e apresentação (PDF + PPTX)."""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = os.path.dirname(os.path.abspath(__file__))
NAVY, DEEP, CYAN, LIME, WHITE, GREY = (7, 16, 34), (12, 28, 56), (0, 212, 255), (61, 255, 176), (255, 255, 255), (150, 168, 196)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
NOME, SUB = "URBANEX", "ENGENHARIA E SOLUÇÕES URBANAS"
SLOGAN = "Engenharia que move o futuro das cidades."

def simbolo(s, cor1=CYAN, cor2=LIME):
    """Hexágono com malha urbana e um 'X' de vias se cruzando."""
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c, r = s / 2, s * 0.46
    pts = [(c + r * math.cos(math.radians(60 * k - 90)), c + r * math.sin(math.radians(60 * k - 90))) for k in range(6)]
    d.polygon(pts, outline=cor1, width=max(2, s // 22))
    w = max(2, s // 16)
    d.line([pts[5], pts[2]], fill=cor1, width=w)      # via diagonal 1
    d.line([pts[1], pts[4]], fill=cor2, width=w)      # via diagonal 2
    for k in (0, 3):                                  # nós (cidade conectada)
        x, y = pts[k]; rr = s * 0.05; d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=cor2)
    rr = s * 0.07; d.ellipse([c - rr, c - rr, c + rr, c + rr], fill=WHITE)
    return im

def logo(w, fundo=None, texto=WHITE):
    h = 560; s0 = int(h * 0.9); x0 = s0 + int(h * 0.22)
    tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    tw = max(tmp.textlength(NOME, font=font("Inter-Bold.otf", int(h * 0.52))), tmp.textlength(SUB, font=font("Inter-SemiBold.otf", int(h * 0.13))))
    W0 = int(x0 + tw + h * 0.15)
    im = Image.new("RGBA", (W0, h), fundo or (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = int(h * 0.9); im.alpha_composite(simbolo(s), (int(h * 0.05), int(h * 0.05)))
    x = s + int(h * 0.22)
    d.text((x, int(h * 0.08)), NOME, font=font("Inter-Bold.otf", int(h * 0.52)), fill=texto)
    d.text((x + 4, int(h * 0.70)), SUB, font=font("Inter-SemiBold.otf", int(h * 0.13)), fill=CYAN)
    return im.resize((w, int(h * w / W0)), Image.LANCZOS)

def grade(im, passo, cor=(0, 212, 255, 18)):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(0, im.width, passo): d.line([(x, 0), (x, im.height)], fill=cor, width=1)
    for y in range(0, im.height, passo): d.line([(0, y), (im.width, y)], fill=cor, width=1)
    return Image.alpha_composite(im, ov)

def brilho(im, xy, r, cor):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse([xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r], fill=cor + (70,))
    return Image.alpha_composite(im, g.filter(ImageFilter.GaussianBlur(r // 2)))

M = os.path.join(B, "marca")
logo(2000).save(f"{M}/urbanex-logo-fundo-transparente.png")
logo(2000, NAVY + (255,)).save(f"{M}/urbanex-logo-fundo-escuro.png")
logo(2000, (255, 255, 255, 255), NAVY).save(f"{M}/urbanex-logo-fundo-claro.png")
simbolo(1024).save(f"{M}/urbanex-simbolo.png")
# marca d'água: símbolo + nome a 12% de opacidade, repetível em fotos e documentos
wm = Image.new("RGBA", (1600, 1600), (0, 0, 0, 0))
wm.alpha_composite(simbolo(900, (255, 255, 255), (255, 255, 255)), (350, 200))
ImageDraw.Draw(wm).text((800, 1230), NOME, font=font("Inter-Bold.otf", 190), fill=WHITE, anchor="mm")
a = wm.split()[3].point(lambda v: int(v * 0.14)); wm.putalpha(a)
wm.save(f"{M}/urbanex-marca-dagua-clara.png")
wm2 = wm.copy(); px = Image.new("RGBA", wm.size, NAVY + (255,)); px.putalpha(a); px.save(f"{M}/urbanex-marca-dagua-escura.png")

# cartão 90x50 mm, 300 dpi, com sangria de 2 mm
CW, CH = 1110, 638
def cartao_frente():
    im = grade(Image.new("RGBA", (CW, CH), NAVY + (255,)), 37)
    im = brilho(im, (CW, 0), 380, CYAN)
    lg = logo(820); im.alpha_composite(lg, ((CW - lg.width) // 2, 200))
    ImageDraw.Draw(im).text((CW // 2, 470), SLOGAN, font=font("Inter-Medium.otf", 30), fill=GREY, anchor="mm")
    return im
def cartao_verso():
    im = grade(Image.new("RGBA", (CW, CH), DEEP + (255,)), 37); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 14, CH], fill=CYAN)
    im.alpha_composite(simbolo(150), (CW - 210, 60))
    d.text((90, 110), "Thiago Nunes Pereira", font=font("Inter-Bold.otf", 58), fill=WHITE)
    d.text((90, 185), "Diretor Comercial", font=font("Inter-SemiBold.otf", 34), fill=CYAN)
    y = 290
    for ic, t in [("T", "+55 (77) [PREENCHER]"), ("@", "[PREENCHER]@urbanex.com.br"), ("W", "www.urbanex.com.br"), ("L", "Vitória da Conquista – BA  |  Brasil")]:
        d.rounded_rectangle([90, y, 134, y + 44], 10, outline=LIME, width=3)
        d.text((112, y + 22), ic, font=font("Inter-Bold.otf", 24), fill=LIME, anchor="mm")
        d.text((160, y + 4), t, font=font("Inter-Medium.otf", 32), fill=WHITE); y += 66
    return im
C = os.path.join(B, "cartao"); f, v = cartao_frente(), cartao_verso()
f.save(f"{C}/cartao-frente.png", dpi=(300, 300)); v.save(f"{C}/cartao-verso.png", dpi=(300, 300))
f.convert("RGB").save(f"{C}/cartao-urbanex-grafica.pdf", save_all=True, append_images=[v.convert("RGB")], resolution=300)

# apresentação 16:9
SW, SH = 1920, 1080
def fundo(k):
    im = grade(Image.new("RGBA", (SW, SH), NAVY + (255,)), 60)
    im = brilho(im, (SW - 200, 150) if k % 2 else (150, SH - 150), 520, CYAN if k % 3 else LIME)
    return im
def rodape(im, n):
    d = ImageDraw.Draw(im); im.alpha_composite(logo(300), (100, SH - 120))
    d.text((SW - 100, SH - 80), f"{n:02d}", font=font("Inter-SemiBold.otf", 28), fill=GREY, anchor="ra")
def titulo(d, sup, txt, y=140):
    d.text((100, y), sup.upper(), font=font("Inter-SemiBold.otf", 30), fill=CYAN)
    d.rectangle([100, y + 50, 200, y + 56], fill=LIME)
    d.text((100, y + 85), txt, font=font("Inter-Bold.otf", 72), fill=WHITE)
def cards(d, itens, y0=420, cols=4, h=420):
    w = (SW - 200 - (cols - 1) * 30) // cols
    for i, (t, s) in enumerate(itens):
        x = 100 + (i % cols) * (w + 30); y = y0 + (i // cols) * (h + 30)
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=DEEP + (235,), outline=(0, 212, 255, 120), width=2)
        d.text((x + 35, y + 35), f"{i + 1:02d}", font=font("Inter-Bold.otf", 40), fill=LIME)
        yy = y + 110
        for ln in quebra(d, t, font("Inter-Bold.otf", 36), w - 70): d.text((x + 35, yy), ln, font=font("Inter-Bold.otf", 36), fill=WHITE); yy += 46
        yy += 14
        for ln in quebra(d, s, font("Inter-Regular.otf", 27), w - 70): d.text((x + 35, yy), ln, font=font("Inter-Regular.otf", 27), fill=GREY); yy += 38
def quebra(d, t, f, mw):
    out, ln = [], ""
    for w in t.split():
        x = (ln + " " + w).strip()
        if d.textlength(x, font=f) <= mw: ln = x
        else: out.append(ln); ln = w
    return out + [ln]

slides = []
# 1 capa
im = fundo(1); d = ImageDraw.Draw(im)
im.alpha_composite(simbolo(560), (1220, 230))
lg = logo(1000); im.alpha_composite(lg, (100, 300))
d.text((100, 640), SLOGAN, font=font("Inter-SemiBold.otf", 52), fill=WHITE)
d.text((100, 720), "Apresentação institucional  |  Setor público e iniciativa privada", font=font("Inter-Regular.otf", 34), fill=GREY)
slides.append(im)
# 2 quem somos
im = fundo(2); d = ImageDraw.Draw(im); titulo(d, "Quem somos", "Engenharia para cidades que funcionam.")
txt = ("A Urbanex une engenharia, operação de campo e tecnologia de gestão para entregar cidades mais limpas, "
       "mais seguras e mais eficientes. Atendemos prefeituras, governos estaduais, órgãos federais, consórcios "
       "públicos e empresas privadas, com equipe experiente em contratos de grande porte, rigor técnico e transparência.")
y = 420
for ln in quebra(d, txt, font("Inter-Regular.otf", 40), 1100): d.text((100, y), ln, font=font("Inter-Regular.otf", 40), fill=WHITE); y += 58
for i, (k, v) in enumerate([("Missão", "Transformar serviços urbanos em resultados mensuráveis para quem vive a cidade."),
                             ("Visão", "Ser referência nacional e internacional em soluções urbanas inteligentes."),
                             ("Valores", "Ética, segurança, sustentabilidade, inovação e palavra cumprida.")]):
    yy = 380 + i * 195
    d.rounded_rectangle([1320, yy, 1820, yy + 175], 18, fill=DEEP + (235,), outline=(61, 255, 176, 140), width=2)
    d.text((1350, yy + 22), k.upper(), font=font("Inter-Bold.otf", 28), fill=LIME)
    for j, ln in enumerate(quebra(d, v, font("Inter-Regular.otf", 24), 440)): d.text((1350, yy + 64 + j * 32), ln, font=font("Inter-Regular.otf", 24), fill=WHITE)
slides.append(im)
SERV1 = [("Limpeza urbana", "Varrição, capina, roçagem, lavagem de vias, pintura de meio-fio e mutirões."),
         ("Coleta de resíduos", "Coleta domiciliar, seletiva, de volumosos e de entulho, com rotas otimizadas."),
         ("Gestão de resíduos sólidos", "Transbordo, triagem, compostagem, destinação final e apoio a planos de gestão."),
         ("Áreas verdes e manutenção", "Praças, parques, canteiros, podas e conservação de espaços públicos.")]
SERV2 = [("Pavimentação e vias", "Pavimentação, recapeamento, manutenção viária e sinalização."),
         ("Terraplenagem e drenagem", "Movimentação de terra, drenagem urbana, galerias e obras de saneamento."),
         ("Consultoria e planejamento", "Estudos técnicos, diagnósticos, modelagem de serviços e gestão de contratos."),
         ("Cidade inteligente", "Monitoramento de frota por GPS, painéis de indicadores e fiscalização digital.")]
for k, (sup, tt, it) in enumerate([("Serviços", "Operação urbana de ponta a ponta.", SERV1), ("Serviços", "Infraestrutura e inteligência.", SERV2)]):
    im = fundo(3 + k); d = ImageDraw.Draw(im); titulo(d, sup, tt); cards(d, it); slides.append(im)
# diferenciais
im = fundo(5); d = ImageDraw.Draw(im); titulo(d, "Diferenciais", "Por que a Urbanex.")
cards(d, [("Gestão por indicadores", "Metas, medição e relatórios periódicos ao contratante."),
          ("Tecnologia embarcada", "Rastreamento de frota, registro fotográfico georreferenciado e painéis."),
          ("Conformidade total", "Operação alinhada à Lei 14.133/2021, à PNRS e às normas ambientais e de segurança."),
          ("Mobilização rápida", "Equipes, frota e equipamentos dimensionados para contratos de grande porte.")])
slides.append(im)
# para quem
im = fundo(6); d = ImageDraw.Draw(im); titulo(d, "Para quem", "Do município ao mercado global.")
cards(d, [("Prefeituras", "Contratos de limpeza, coleta, manutenção e obras urbanas."),
          ("Estados e União", "Infraestrutura, saneamento e apoio técnico a programas públicos."),
          ("Consórcios públicos", "Soluções regionais de resíduos e serviços compartilhados."),
          ("Empresas privadas", "Loteamentos, indústrias, condomínios e grandes empreendimentos.")])
slides.append(im)
# como trabalhamos
im = fundo(7); d = ImageDraw.Draw(im); titulo(d, "Método", "Como trabalhamos.")
etapas = [("Diagnóstico", "Levantamento em campo e dados"), ("Planejamento", "Dimensionamento e cronograma"),
          ("Mobilização", "Equipe, frota e segurança"), ("Execução", "Operação com metas diárias"), ("Medição", "Indicadores e relatórios")]
for i, (t, s) in enumerate(etapas):
    x = 100 + i * 352; d.ellipse([x, 470, x + 90, 560], outline=CYAN, width=4)
    d.text((x + 45, 515), str(i + 1), font=font("Inter-Bold.otf", 40), fill=LIME, anchor="mm")
    if i < 4: d.line([(x + 100, 515), (x + 342, 515)], fill=(0, 212, 255, 120), width=3)
    d.text((x, 600), t, font=font("Inter-Bold.otf", 38), fill=WHITE)
    for j, ln in enumerate(quebra(d, s, font("Inter-Regular.otf", 28), 300)): d.text((x, 655 + j * 38), ln, font=font("Inter-Regular.otf", 28), fill=GREY)
slides.append(im)
# portfólio
im = fundo(8); d = ImageDraw.Draw(im); titulo(d, "Portfólio", "Experiência que se comprova.")
cards(d, [("[Obra/serviço 1]", "Contratante, município, período e volume. Inserir com atestado."),
          ("[Obra/serviço 2]", "Contratante, município, período e volume. Inserir com atestado."),
          ("[Obra/serviço 3]", "Contratante, município, período e volume. Inserir com atestado."),
          ("[Obra/serviço 4]", "Contratante, município, período e volume. Inserir com atestado.")])
slides.append(im)
# contato
im = fundo(9); d = ImageDraw.Draw(im)
im.alpha_composite(logo(1100), (100, 220))
d.text((100, 560), "Vamos construir a cidade do futuro juntos.", font=font("Inter-Bold.otf", 64), fill=WHITE)
for i, t in enumerate(["Thiago Nunes Pereira  |  Diretor Comercial", "+55 (77) [PREENCHER]", "[PREENCHER]@urbanex.com.br  |  www.urbanex.com.br", "Vitória da Conquista – BA  |  Brasil"]):
    d.text((100, 680 + i * 58), t, font=font("Inter-Medium.otf", 38), fill=CYAN if i == 0 else GREY)
slides.append(im)
for n, s in enumerate(slides, 1):
    if n > 1: rodape(s, n)
A = os.path.join(B, "apresentacao")
rgb = [s.convert("RGB") for s in slides]
rgb[0].save(f"{A}/urbanex-apresentacao.pdf", save_all=True, append_images=rgb[1:], resolution=150)
from pptx import Presentation
from pptx.util import Emu
p = Presentation(); p.slide_width, p.slide_height = Emu(12192000), Emu(6858000)
for i, s in enumerate(rgb, 1):
    fn = f"{A}/_s{i}.png"; s.save(fn)
    sl = p.slides.add_slide(p.slide_layouts[6]); sl.shapes.add_picture(fn, 0, 0, p.slide_width, p.slide_height); os.remove(fn)
p.save(f"{A}/urbanex-apresentacao.pptx")
t = Image.new("RGB", (480 * 3, 270 * 3))
for i, s in enumerate(rgb): t.paste(s.resize((480, 270)), ((i % 3) * 480, (i // 3) * 270))
t.save(f"{A}/previa.png")
print("ok", len(slides))
