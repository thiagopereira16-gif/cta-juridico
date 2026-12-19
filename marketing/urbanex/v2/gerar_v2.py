"""Urbanex v2: identidade clara (Areia e Petróleo), padrão corporativo das grandes do setor."""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "opcoes"))
from gerar_opcoes import OP, simbolo, logo, suave, quebra, font
from PIL import Image, ImageDraw, ImageFilter
B = os.path.dirname(os.path.abspath(__file__))
o = OP["A-areia-petroleo"]; PRI, SEC, AC, BG, TXT, SUB = o["pri"], o["sec"], o["ac"], o["bg"], o["txt"], o["sub"]
S1, S2, S3 = "Cidades inteligentes. Soluções reais.", "Do Brasil para o mundo: engenharia que transforma cidades.", "Urbanex. O futuro urbano, hoje."
W, H = 1920, 1080

def cidade(w, h, seed=3):
    """Ilustração vetorial de cidade (sem fotos de terceiros)."""
    random.seed(seed)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def mix(c, k): return tuple(int(c[i] * k + 255 * (1 - k)) for i in range(3))
    for camada, (k, base, alt) in enumerate([(0.25, 0.62, 0.35), (0.45, 0.70, 0.30), (0.85, 0.78, 0.22)]):
        x = -20
        while x < w:
            bw = random.randint(int(w * .035), int(w * .08)); bh = int(h * random.uniform(alt * .5, alt * 1.6))
            top = int(h * base) - bh; cor = mix(PRI, k)
            d.rectangle([x, top, x + bw, int(h * .80)], fill=cor)
            if camada == 2:
                for yy in range(top + 14, int(h * .78), 22):
                    for xx in range(x + 8, x + bw - 8, 16):
                        if random.random() < .5: d.rectangle([xx, yy, xx + 6, yy + 9], fill=mix(AC, .55) if random.random() < .3 else mix(PRI, .55))
            x += bw + random.randint(2, 10)
    d.rectangle([0, int(h * .80), w, h], fill=mix(PRI, .9))
    for i in range(0, w, 90): d.rectangle([i, int(h * .89), i + 50, int(h * .895)], fill=AC)
    d.line([(0, int(h * .80)), (w, int(h * .80))], fill=SEC, width=4)
    return im

def fundo():
    return Image.new("RGBA", (W, H), BG + (255,))
def topo(d, sup, tit):
    d.text((120, 110), sup.upper(), font=font("Inter-SemiBold.otf", 28), fill=SEC)
    d.rectangle([120, 155, 200, 161], fill=AC)
    tam = 66
    while d.textlength(tit, font=font("Inter-Bold.otf", tam)) > W - 240: tam -= 2
    d.text((120, 185), tit, font=font("Inter-Bold.otf", tam), fill=PRI)
def rodape(im, n):
    d = ImageDraw.Draw(im); d.line([(120, 990), (W - 120, 990)], fill=(220, 214, 204), width=2)
    im.alpha_composite(logo(o, 250), (120, 1010)); d.text((W - 120, 1022), f"{n:02d}", font=font("Inter-SemiBold.otf", 26), fill=SUB, anchor="ra")
def cartoes(im, itens, y0=360, cols=4, h=480):
    w = (W - 240 - (cols - 1) * 30) // cols
    for i, (t, s) in enumerate(itens):
        x = 120 + (i % cols) * (w + 30); y = y0 + (i // cols) * (h + 30)
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x + 4, y + 10, x + w + 4, y + h + 10], 24, fill=(0, 0, 0, 30))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 255, 255))
        d.rectangle([x, y + 24, x + 6, y + 110], fill=SEC)
        d.text((x + 40, y + 40), f"{i + 1:02d}", font=font("Inter-Bold.otf", 40), fill=AC)
        yy = y + 120
        for ln in quebra(d, t, font("Inter-Bold.otf", 36), w - 80): d.text((x + 40, yy), ln, font=font("Inter-Bold.otf", 36), fill=PRI); yy += 46
        yy += 16
        for ln in quebra(d, s, font("Inter-Regular.otf", 27), w - 80): d.text((x + 40, yy), ln, font=font("Inter-Regular.otf", 27), fill=SUB); yy += 39

sl = []
# 1 capa: metade ilustração com recorte diagonal (padrão corporativo)
im = fundo(); cid = cidade(1100, 1080); im.alpha_composite(cid, (820, 0))
m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(0, 0), (1120, 0), (880, H), (0, H)], fill=255)
base = fundo(); base = suave(base, (300, 900), 400, AC, 45); im.paste(base, (0, 0), m)
d = ImageDraw.Draw(im); d.polygon([(1120, 0), (1135, 0), (895, H), (880, H)], fill=SEC)
im.alpha_composite(logo(o, 680), (120, 210))
d.text((120, 470), "Cidades inteligentes.", font=font("Inter-Bold.otf", 76), fill=PRI)
d.text((120, 560), "Soluções reais.", font=font("Inter-Bold.otf", 76), fill=SEC)
d.text((120, 690), "Apresentação institucional", font=font("Inter-SemiBold.otf", 36), fill=TXT)
d.text((120, 740), "Setor público  |  Iniciativa privada", font=font("Inter-Regular.otf", 32), fill=SUB)
sl.append(im)
# 2 quem somos
im = fundo(); im = suave(im, (1700, 200), 420, SEC, 35); d = ImageDraw.Draw(im); topo(d, "A Urbanex", S2)
txt = ("A Urbanex une engenharia, operação de campo e tecnologia de gestão para entregar cidades mais limpas, seguras e eficientes. "
       "Atendemos prefeituras, governos estaduais, órgãos federais, consórcios públicos e empresas privadas, com rigor técnico, "
       "integridade e transparência em cada contrato.")
y = 330
for ln in quebra(d, txt, font("Inter-Regular.otf", 36), 980): d.text((120, y), ln, font=font("Inter-Regular.otf", 36), fill=TXT); y += 54
for i, (k, v) in enumerate([("Missão", "Transformar serviços urbanos em resultados mensuráveis para quem vive a cidade."),
                             ("Visão", "Ser referência nacional e internacional em soluções urbanas inteligentes."),
                             ("Valores", "Ética, segurança, sustentabilidade, inovação e palavra cumprida.")]):
    yy = 320 + i * 205
    d.rounded_rectangle([1200, yy, 1800, yy + 180], 22, fill=(255, 255, 255)); d.rectangle([1200, yy + 20, 1206, yy + 160], fill=AC)
    d.text((1240, yy + 28), k.upper(), font=font("Inter-Bold.otf", 28), fill=SEC)
    for j, ln in enumerate(quebra(d, v, font("Inter-Regular.otf", 27), 520)): d.text((1240, yy + 75 + j * 36), ln, font=font("Inter-Regular.otf", 27), fill=TXT)
sl.append(im)
S_A = [("Limpeza urbana", "Varrição, capina, roçagem, lavagem de vias, pintura de meio-fio e mutirões."),
       ("Coleta de resíduos", "Coleta domiciliar, seletiva, de volumosos e de entulho, com rotas otimizadas."),
       ("Gestão de resíduos sólidos", "Transbordo, triagem, compostagem, destinação final e apoio a planos de gestão."),
       ("Áreas verdes e manutenção", "Praças, parques, canteiros, podas e conservação de espaços públicos.")]
S_B = [("Pavimentação e vias", "Pavimentação, recapeamento, manutenção viária e sinalização."),
       ("Terraplenagem e drenagem", "Movimentação de terra, drenagem urbana, galerias e obras de saneamento."),
       ("Consultoria e planejamento", "Estudos técnicos, diagnósticos, modelagem de serviços e gestão de contratos."),
       ("Cidade inteligente", "Monitoramento de frota por GPS, painéis de indicadores e fiscalização digital.")]
for tt, it in [("Operação urbana de ponta a ponta.", S_A), ("Infraestrutura e inteligência.", S_B)]:
    im = fundo(); d = ImageDraw.Draw(im); topo(d, "Serviços", tt); cartoes(im, it); sl.append(im)
im = fundo(); d = ImageDraw.Draw(im); topo(d, "Setor público", "Preparada para o contrato público.")
cartoes(im, [("Prefeituras", "Limpeza, coleta, manutenção e obras urbanas."), ("Estados e União", "Infraestrutura, saneamento e apoio técnico a programas públicos."),
             ("Consórcios públicos", "Soluções regionais de resíduos e serviços compartilhados."), ("Empresas privadas", "Loteamentos, indústrias, condomínios e grandes empreendimentos.")])
sl.append(im)
im = fundo(); d = ImageDraw.Draw(im); topo(d, "Diferenciais", "Por que a Urbanex.")
cartoes(im, [("Gestão por indicadores", "Metas, medição e relatórios periódicos ao contratante."), ("Tecnologia embarcada", "Rastreamento de frota, registro fotográfico georreferenciado e painéis."),
             ("Integridade", "Programa de integridade, canal de denúncias e conformidade com a Lei 14.133/2021 e a PNRS."), ("Mobilização rápida", "Equipes, frota e equipamentos dimensionados para grandes contratos.")])
sl.append(im)
im = fundo(); im = suave(im, (200, 950), 380, SEC, 35); d = ImageDraw.Draw(im); topo(d, "Método", "Como trabalhamos.")
et = [("Diagnóstico", "Levantamento em campo e dados"), ("Planejamento", "Dimensionamento e cronograma"), ("Mobilização", "Equipe, frota e segurança"),
      ("Execução", "Operação com metas diárias"), ("Medição", "Indicadores e relatórios")]
for i, (t, s) in enumerate(et):
    x = 120 + i * 345; d.ellipse([x, 420, x + 100, 520], fill=PRI); d.text((x + 50, 470), str(i + 1), font=font("Inter-Bold.otf", 42), fill=(255, 255, 255), anchor="mm")
    if i < 4: d.line([(x + 110, 470), (x + 335, 470)], fill=AC, width=4)
    d.text((x, 560), t, font=font("Inter-Bold.otf", 38), fill=PRI)
    for j, ln in enumerate(quebra(d, s, font("Inter-Regular.otf", 28), 290)): d.text((x, 615 + j * 38), ln, font=font("Inter-Regular.otf", 28), fill=SUB)
sl.append(im)
im = fundo(); d = ImageDraw.Draw(im); topo(d, "Portfólio", "Experiência que se comprova.")
cartoes(im, [(f"[Obra ou serviço {i}]", "Contratante, município, período e volume. Inserir somente com atestado.") for i in range(1, 5)])
sl.append(im)
im = fundo(); im.alpha_composite(cidade(1920, 520, 7), (0, 560)); d = ImageDraw.Draw(im)
im.alpha_composite(logo(o, 760), (120, 110))
d.text((120, 340), S3, font=font("Inter-Bold.otf", 60), fill=PRI)
for i, t in enumerate(["Thiago Nunes Pereira  |  Diretor Comercial", "+55 (77) [PREENCHER]  |  [PREENCHER]@urbanex.com.br  |  www.urbanex.com.br"]):
    d.text((120, 440 + i * 52), t, font=font("Inter-Medium.otf", 34), fill=SEC if i == 0 else TXT)
sl.append(im)
for n, s in enumerate(sl, 1):
    if 1 < n < len(sl): rodape(s, n)
A = os.path.join(B, "apresentacao"); rgb = [s.convert("RGB") for s in sl]
rgb[0].save(f"{A}/urbanex-apresentacao.pdf", save_all=True, append_images=rgb[1:], resolution=150)
from pptx import Presentation
from pptx.util import Emu
p = Presentation(); p.slide_width, p.slide_height = Emu(12192000), Emu(6858000)
for i, s in enumerate(rgb, 1):
    fn = f"{A}/_s{i}.png"; s.save(fn); sl_ = p.slides.add_slide(p.slide_layouts[6]); sl_.shapes.add_picture(fn, 0, 0, p.slide_width, p.slide_height); os.remove(fn)
p.save(f"{A}/urbanex-apresentacao.pptx")
t = Image.new("RGB", (480 * 3, 270 * 3), "white")
for i, s in enumerate(rgb): t.paste(s.resize((480, 270)), ((i % 3) * 480, (i // 3) * 270))
t.save(f"{A}/previa.png")
# marca, marca d'água e cartão
M = os.path.join(B, "marca")
logo(o, 2000).save(f"{M}/urbanex-logo.png"); logo(o, 2000, branco=True).save(f"{M}/urbanex-logo-branco.png")
simbolo(1024, PRI, SEC, AC).save(f"{M}/urbanex-simbolo.png")
cidade(1920, 700, 11).save(f"{M}/ilustracao-cidade.png")
wm = Image.new("RGBA", (1600, 1600), (0, 0, 0, 0)); wm.alpha_composite(simbolo(900, PRI, SEC, AC), (350, 200))
ImageDraw.Draw(wm).text((800, 1230), "URBANEX", font=font("Inter-Bold.otf", 190), fill=PRI, anchor="mm")
wm.putalpha(wm.split()[3].point(lambda v: int(v * .12))); wm.save(f"{M}/urbanex-marca-dagua.png")
C = os.path.join(B, "cartao")
fr = Image.new("RGBA", (1110, 638), PRI + (255,)); fr = suave(fr, (1000, 80), 300, SEC, 90)
lg = logo(o, 760, branco=True); fr.alpha_composite(lg, ((1110 - lg.width) // 2, 210))
ImageDraw.Draw(fr).text((555, 470), S1, font=font("Inter-Medium.otf", 32), fill=(230, 238, 240), anchor="mm")
vs = Image.new("RGBA", (1110, 638), (255, 255, 255, 255)); d = ImageDraw.Draw(vs)
d.rectangle([0, 600, 1110, 638], fill=SEC); d.rectangle([0, 600, 300, 638], fill=AC)
vs.alpha_composite(simbolo(150, PRI, SEC, AC), (900, 60))
d.text((90, 110), "Thiago Nunes Pereira", font=font("Inter-Bold.otf", 58), fill=PRI)
d.text((90, 185), "Diretor Comercial", font=font("Inter-SemiBold.otf", 34), fill=SEC)
for i, tx in enumerate(["+55 (77) [PREENCHER]", "[PREENCHER]@urbanex.com.br", "www.urbanex.com.br", "Vitória da Conquista – BA  |  Brasil"]):
    d.text((90, 290 + i * 66), tx, font=font("Inter-Medium.otf", 32), fill=TXT)
fr.save(f"{C}/cartao-frente.png", dpi=(300, 300)); vs.save(f"{C}/cartao-verso.png", dpi=(300, 300))
fr.convert("RGB").save(f"{C}/cartao-urbanex-grafica.pdf", save_all=True, append_images=[vs.convert("RGB")], resolution=300)
print("ok", len(sl))
