"""Três opções de identidade clara para a Urbanex (pranchas de comparação)."""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
NOME, SUB, SLOGAN = "URBANEX", "ENGENHARIA E SOLUÇÕES URBANAS", "Engenharia que move o futuro das cidades."
OP = {
 "A-areia-petroleo": dict(nome="A  |  Areia e Petróleo", bg=(247, 244, 238), card=(255, 255, 255), pri=(15, 76, 92), sec=(42, 157, 143), ac=(233, 196, 106), txt=(31, 41, 51), sub=(98, 110, 122)),
 "B-ceu-claro":      dict(nome="B  |  Céu Claro",       bg=(240, 246, 252), card=(255, 255, 255), pri=(29, 53, 87),  sec=(58, 134, 255), ac=(46, 196, 182), txt=(29, 41, 61),  sub=(96, 112, 135)),
 "C-verde-urbano":   dict(nome="C  |  Verde Urbano",    bg=(243, 248, 245), card=(255, 255, 255), pri=(27, 67, 50),  sec=(82, 183, 136), ac=(244, 162, 97), txt=(33, 37, 41),  sub=(100, 112, 106)),
}
def simbolo(s, c1, c2, c3):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c, r = s / 2, s * 0.44
    pts = [(c + r * math.cos(math.radians(60 * k - 90)), c + r * math.sin(math.radians(60 * k - 90))) for k in range(6)]
    d.polygon(pts, fill=c1)
    w = max(2, s // 14)
    d.line([pts[5], pts[2]], fill=(255, 255, 255), width=w); d.line([pts[1], pts[4]], fill=c2, width=w)
    rr = s * 0.075; d.ellipse([c - rr, c - rr, c + rr, c + rr], fill=c3)
    return im
def logo(o, w, branco=False):
    h = 400; s = int(h * 0.92); x = s + 70
    t = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    tw = max(t.textlength(NOME, font=font("Inter-Bold.otf", 205)), t.textlength(SUB, font=font("Inter-SemiBold.otf", 50)))
    W = int(x + tw + 20); im = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    im.alpha_composite(simbolo(s, (255, 255, 255) if branco else o["pri"], o["sec"], o["ac"]), (0, (h - s) // 2))
    d.text((x, 20), NOME, font=font("Inter-Bold.otf", 205), fill=(255, 255, 255) if branco else o["pri"])
    d.text((x + 6, 285), SUB, font=font("Inter-SemiBold.otf", 50), fill=(255, 255, 255) if branco else o["sec"])
    return im.resize((w, int(h * w / W)), Image.LANCZOS)
def suave(im, xy, r, cor, a=40):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([xy[0]-r, xy[1]-r, xy[0]+r, xy[1]+r], fill=cor + (a,))
    return Image.alpha_composite(im, g.filter(ImageFilter.GaussianBlur(r // 3)))
def capa(o):
    im = Image.new("RGBA", (1920, 1080), o["bg"] + (255,))
    im = suave(im, (1650, 250), 520, o["sec"], 55); im = suave(im, (1450, 950), 380, o["ac"], 60)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 26, 1080], fill=o["pri"])
    im.alpha_composite(logo(o, 900), (130, 300))
    d.text((130, 620), SLOGAN, font=font("Inter-SemiBold.otf", 56), fill=o["txt"])
    d.text((130, 705), "Apresentação institucional  |  Setor público e iniciativa privada", font=font("Inter-Regular.otf", 34), fill=o["sub"])
    im.alpha_composite(simbolo(520, o["pri"], o["sec"], o["ac"]), (1260, 280))
    return im
def servicos(o):
    im = Image.new("RGBA", (1920, 1080), o["bg"] + (255,)); d = ImageDraw.Draw(im)
    d.text((120, 120), "SERVIÇOS", font=font("Inter-SemiBold.otf", 30), fill=o["sec"])
    d.text((120, 170), "Operação urbana de ponta a ponta.", font=font("Inter-Bold.otf", 72), fill=o["pri"])
    it = [("Limpeza urbana", "Varrição, capina, roçagem e lavagem de vias."), ("Coleta de resíduos", "Domiciliar, seletiva, volumosos e entulho."),
          ("Gestão de resíduos", "Transbordo, triagem, compostagem e destinação."), ("Áreas verdes", "Praças, parques, canteiros e podas.")]
    for i, (t, s) in enumerate(it):
        x = 120 + i * 430; y = 400
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x+6, y+12, x+400, y+452], 28, fill=(0, 0, 0, 28))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
        d.rounded_rectangle([x, y, x + 394, y + 440], 28, fill=o["card"])
        d.rounded_rectangle([x + 40, y + 45, x + 120, y + 125], 20, fill=o["sec"] + (40,) if False else tuple(int(c * .18 + 255 * .82) for c in o["sec"]))
        d.text((x + 80, y + 85), f"{i+1:02d}", font=font("Inter-Bold.otf", 34), fill=o["pri"], anchor="mm")
        d.text((x + 40, y + 170), t, font=font("Inter-Bold.otf", 38), fill=o["txt"])
        yy = y + 235
        for ln in quebra(d, s, font("Inter-Regular.otf", 28), 320): d.text((x + 40, yy), ln, font=font("Inter-Regular.otf", 28), fill=o["sub"]); yy += 40
        d.rectangle([x + 40, y + 395, x + 110, y + 401], fill=o["ac"])
    im.alpha_composite(logo(o, 320), (120, 960))
    return im
def quebra(d, t, f, mw):
    out, ln = [], ""
    for w in t.split():
        x = (ln + " " + w).strip()
        if d.textlength(x, font=f) <= mw: ln = x
        else: out.append(ln); ln = w
    return out + [ln]
def cartao(o):
    fr = Image.new("RGBA", (1110, 638), o["pri"] + (255,)); fr = suave(fr, (1000, 80), 300, o["sec"], 90)
    lg = logo(o, 760, branco=True); fr.alpha_composite(lg, ((1110 - lg.width) // 2, 220))
    ImageDraw.Draw(fr).text((555, 470), SLOGAN, font=font("Inter-Medium.otf", 30), fill=(230, 238, 240), anchor="mm")
    vs = Image.new("RGBA", (1110, 638), (255, 255, 255, 255)); d = ImageDraw.Draw(vs)
    d.rectangle([0, 600, 1110, 638], fill=o["sec"]); d.rectangle([0, 600, 300, 638], fill=o["ac"])
    vs.alpha_composite(simbolo(150, o["pri"], o["sec"], o["ac"]), (900, 60))
    d.text((90, 110), "Thiago Nunes Pereira", font=font("Inter-Bold.otf", 58), fill=o["pri"])
    d.text((90, 185), "Diretor Comercial", font=font("Inter-SemiBold.otf", 34), fill=o["sec"])
    for i, t in enumerate(["+55 (77) [PREENCHER]", "[PREENCHER]@urbanex.com.br", "www.urbanex.com.br", "Vitória da Conquista – BA  |  Brasil"]):
        d.text((90, 290 + i * 66), t, font=font("Inter-Medium.otf", 32), fill=o["txt"])
    return fr, vs
def site(o):
    im = Image.new("RGBA", (1920, 1080), o["bg"] + (255,)); im = suave(im, (1600, 300), 500, o["sec"], 50)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 1920, 100], fill=(255, 255, 255))
    im.alpha_composite(logo(o, 300), (120, 22))
    for i, t in enumerate(["Serviços", "Diferenciais", "Para quem", "Contato"]): d.text((1150 + i * 175, 38), t, font=font("Inter-Medium.otf", 26), fill=o["sub"])
    d.text((120, 260), "ENGENHARIA E SOLUÇÕES URBANAS", font=font("Inter-SemiBold.otf", 26), fill=o["sec"])
    d.text((120, 310), "Engenharia que move", font=font("Inter-Bold.otf", 92), fill=o["pri"])
    d.text((120, 420), "o futuro das cidades.", font=font("Inter-Bold.otf", 92), fill=o["sec"])
    d.text((120, 570), "Limpeza urbana, gestão de resíduos, infraestrutura e tecnologia", font=font("Inter-Regular.otf", 34), fill=o["sub"])
    d.text((120, 615), "de gestão para prefeituras, estados, União e empresas.", font=font("Inter-Regular.otf", 34), fill=o["sub"])
    d.rounded_rectangle([120, 720, 480, 800], 40, fill=o["pri"]); d.text((300, 760), "Solicitar proposta", font=font("Inter-Bold.otf", 30), fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle([510, 720, 870, 800], 40, outline=o["pri"], width=3); d.text((690, 760), "Conhecer serviços", font=font("Inter-Bold.otf", 30), fill=o["pri"], anchor="mm")
    im.alpha_composite(simbolo(560, o["pri"], o["sec"], o["ac"]), (1220, 250))
    return im
def pranchas():
  for k, o in OP.items():
      W, H = 2000, 1500; pr = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(pr)
      d.text((60, 40), "Opção " + o["nome"], font=font("Inter-Bold.otf", 56), fill=o["pri"])
      for i, c in enumerate([o["pri"], o["sec"], o["ac"], o["bg"], o["txt"]]):
          d.rounded_rectangle([1300 + i * 130, 40, 1410 + i * 130, 110], 14, fill=c, outline=(210, 210, 210))
      pr.alpha_composite(capa(o).resize((940, 529)), (60, 150)); pr.alpha_composite(site(o).resize((940, 529)), (1000, 150))
      pr.alpha_composite(servicos(o).resize((940, 529)), (60, 710))
      fr, vs = cartao(o); pr.alpha_composite(fr.resize((444, 255)), (1020, 730)); pr.alpha_composite(vs.resize((444, 255)), (1500, 730))
      d.rectangle([1500, 730, 1944, 985], outline=(220, 220, 220))
      lg = logo(o, 900); pr.alpha_composite(lg, (1020, 1060))
      d.text((60, 1290), "Capa da apresentação  |  Topo do site  |  Lâmina de serviços  |  Cartão (frente e verso)  |  Logotipo", font=font("Inter-Regular.otf", 30), fill=(120, 120, 120))
      pr.convert("RGB").save(f"{D}/opcao-{k}.jpg", quality=90)
      print(k)

if __name__ == '__main__':
    pranchas()
