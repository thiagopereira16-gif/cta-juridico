"""Gera Reels 1080x1920 só com foto + legendas animadas (sem gravação).
Uso: python3 gerar_reels.py FOTO.jpg PASTA_SAIDA
A foto não é versionada (privada)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FOTO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
GOLD, WHITE = (201, 162, 74), (255, 255, 255)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
HANDLE = "@thiago_nunes_pereira"

REELS = {
 "reel1-reuniao": ("GESTÃO", [
  "Reunião longa não é gestão.", "É custo disfarçado de *alinhamento*.",
  "Faça a conta:", "10 pessoas × 2 horas = *20 horas paradas*.",
  "Reunião boa tem 3 coisas:", "1. *Pauta* antes.", "2. Um *dono* da decisão.", "3. *Prazo* no final.",
  "Sem isso, cancele e resolva em 5 minutos.", "Quem decide rápido, *entrega primeiro*.",
  "Na sua empresa, reunião decide ou só conversa?"]),
 "reel2-pipeline": ("GESTÃO COMERCIAL", [
  "Pipeline cheio não é resultado.", "É previsão. E previsão *não paga folha*.",
  "Três números que eu olho toda semana:", "1. Quantas *propostas* saíram.",
  "2. Quantas viraram *contrato*.", "3. Em quantos *dias*.",
  "Olhar só o tamanho da lista é gerir esperança.",
  "Margem se constrói *no início*: cliente certo, preço certo.",
  "Qual número você olha toda segunda-feira?"]),
 "reel3-trajetoria": ("TRAJETÓRIA", [
  "Anos de operação me ensinaram o que *nenhum curso* ensina.",
  "Comecei no chão da operação.", "Obra grande. Equipe grande. *Prazo apertado.*",
  "Empresa não quebra por falta de venda.", "Quebra por falta de *controle*.",
  "Hoje dirijo a área comercial com uma regra:",
  "Promessa só entra se a operação *consegue entregar*.",
  "É isso que vou mostrar aqui, toda semana.",
  "Siga para ver gestão de verdade, *sem teoria de palco*."]),
 "reel4-margem": ("EFICIÊNCIA OPERACIONAL", [
  "Sua margem não some no fim do mês.", "Ela some *no primeiro dia*, no preço errado.",
  "Três vazamentos que vejo em toda operação:", "1. Preço fechado *sem custo real*.",
  "2. *Retrabalho* por falta de padrão.", "3. Equipe parada *esperando decisão*.",
  "Corrija um por semana.", "Em 90 dias, o resultado *muda*.",
  "Qual vaza mais na sua empresa: preço, retrabalho ou espera?"]),
 "reel5-fe-gestao": ("FÉ E GESTÃO", [
  "Eu não separo fé de gestão.", "Uma me dá *direção*. A outra me dá *método*.",
  "Antes de decidir número grande, eu paro e oro.",
  "E confiro o básico: *caixa, equipe e palavra dada*.",
  "Fé sem método vira desculpa.", "Método sem fé vira ansiedade.",
  "“Confirma sobre nós a obra das nossas mãos.”\nSalmo 90:17",
  "Você começa a semana como?"]),
}

def fundo(path):
    im = Image.open(path).convert("RGB")
    # recorte 9:16 centrado no assunto (lado direito da foto), com folga de 15% para o zoom
    tw, th = int(W * 1.15), int(H * 1.15)
    s = th / im.height
    im = im.resize((int(im.width * s), th), Image.LANCZOS)
    cx = int(im.width * 0.72)
    x0 = max(0, min(im.width - tw, cx - tw // 2))
    if im.width < tw:
        bg = im.resize((tw, th)).filter(ImageFilter.GaussianBlur(40)); bg.paste(im, ((tw - im.width) // 2, 0)); im = bg; x0 = 0
    im = im.crop((x0, 0, x0 + tw, th))
    # escurecimento com gradiente para leitura
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(th):
        a = int(70 + 150 * max(0, (y / th - 0.35)) / 0.65)
        d.line([(0, y), (tw, y)], fill=(8, 20, 40, min(a, 215)))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    p = os.path.join(OUT, "_fundo.jpg"); im.save(p, quality=93); return p

def cartao(txt, tag, idx, n, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((80, 230), tag, font=font("Inter-SemiBold.otf", 38), fill=GOLD)
    d.rectangle([80, 290, 190, 297], fill=GOLD)
    corpo, ref = (txt.split("\n") + [""])[:2]
    tam = 82 if len(corpo) < 40 else 70 if len(corpo) < 70 else 60
    f = font("Inter-Bold.otf", tam)
    # quebra de linhas preservando marcação *destaque*
    pal = []; dest = False
    for w in corpo.split():
        a = w.startswith("*"); b = w.endswith("*") or w.endswith("*.") or w.endswith("*,")
        if a: dest = True
        pal.append((w.replace("*", ""), dest))
        if b: dest = False
    linhas, cur = [], []
    for w, g in pal:
        t = " ".join(x for x, _ in cur + [(w, g)])
        if d.textlength(t, font=f) > W - 160 and cur: linhas.append(cur); cur = [(w, g)]
        else: cur.append((w, g))
    linhas.append(cur)
    lh = int(tam * 1.22); bh = len(linhas) * lh + (70 if ref else 0); y = 1250 - bh // 2
    d.rounded_rectangle([50, y - 45, W - 50, y + bh + 35], radius=28, fill=(11, 31, 58, 225), outline=GOLD + (255,), width=3)
    for ln in linhas:
        x = 80
        for w, g in ln:
            d.text((x, y), w, font=f, fill=GOLD if g else WHITE)
            x += d.textlength(w + " ", font=f)
        y += lh
    if ref: d.text((80, y + 5), ref, font=font("Inter-SemiBold.otf", 48), fill=GOLD)
    d.text((80, 1560), HANDLE, font=font("Inter-Medium.otf", 34), fill=(220, 225, 235, 230))
    d.rectangle([80, 1620, 80 + int((W - 160) * idx / n), 1626], fill=GOLD)
    im.save(path)

fp = fundo(FOTO)
for nome, (tag, frases) in REELS.items():
    durs = [max(2.2, len(t.split()) * 0.36 + 1.0) for t in frases]; durs[-1] += 1.5
    T = sum(durs)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-t", f"{T:.2f}", "-i", fp]
    for i, t in enumerate(frases):
        p = os.path.join(OUT, f"_{nome}_{i}.png"); cartao(t, tag, i + 1, len(frases), p)
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{durs[i]:.2f}", "-i", p]
    cmd += ["-f", "lavfi", "-t", f"{T:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
    zw = int(W * 1.15)
    fl = [f"[0:v]scale=w='{zw}-{zw-W}*t/{T:.2f}':h=-2:eval=frame,crop={W}:{H},setsar=1,format=yuva420p[b0]"]
    t0 = 0.0; prev = "b0"
    for i, dd in enumerate(durs):
        fl.append(f"[{i+1}:v]format=rgba,fade=in:st=0:d=0.35:alpha=1,fade=out:st={dd-0.3:.2f}:d=0.3:alpha=1,setpts=PTS+{t0:.2f}/TB[t{i}]")
        fl.append(f"[{prev}][t{i}]overlay=0:0:eof_action=pass[b{i+1}]"); prev = f"b{i+1}"; t0 += dd
    fl.append(f"[{prev}]format=yuv420p[v]")
    cmd += ["-filter_complex", ";".join(fl), "-map", "[v]", "-map", f"{len(frases)+1}:a",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS), "-c:a", "aac", "-shortest",
            "-movflags", "+faststart", os.path.join(OUT, nome + ".mp4")]
    subprocess.run(cmd, check=True)
    print(nome, f"{T:.1f}s")
for f in os.listdir(OUT):
    if f.startswith("_"): os.remove(os.path.join(OUT, f))
