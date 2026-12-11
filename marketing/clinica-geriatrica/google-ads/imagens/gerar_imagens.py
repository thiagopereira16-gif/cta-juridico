from PIL import Image, ImageDraw, ImageFont
S='/tmp/claude-0/s/073799360000/scratchpad/'; O='/home/user/cta-juridico/marketing/clinica-geriatrica/google-ads/imagens/'
GV=lambda s: ImageFont.truetype(S+'great-vibes.ttf',s)
JK=lambda s,w=700: (lambda f:(f.set_variation_by_axes([w]) if hasattr(f,'get_variation_axes') and _var(f) else None) or f)(ImageFont.truetype(S+'jakarta.ttf',s))
def _var(f):
    try: return bool(f.get_variation_axes())
    except Exception: return False
ROXO=(75,47,134); ESC=(34,18,74); LAV=(239,232,251); OURO=(184,137,59); BR=(255,255,255); ZAP=(18,140,74)
def c(d,y,t,f,fill,W):
    while d.textlength(t,font=f)>W*0.88: f=f.font_variant(size=int(f.size*0.94))
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
def logo_q():
    W=1200; im=Image.new('RGB',(W,W),LAV); d=ImageDraw.Draw(im)
    d.ellipse((100,100,1100,1100),fill=BR,outline=OURO,width=10)
    c(d,380,'Dra. Lays Reis',GV(190),ROXO,W)
    c(d,640,'ATENDIMENTO AO IDOSO',JK(56),ESC,W)
    c(d,730,'Vitória da Conquista – BA',JK(44,500),(91,84,112),W)
    im.save(O+'logo-quadrado-1200x1200.png')
def logo_h():
    W,H=1200,300; im=Image.new('RGB',(W,H),BR); d=ImageDraw.Draw(im)
    f=GV(130); w=d.textlength('Dra. Lays Reis',font=f)
    d.text((40,40),'Dra. Lays Reis',font=f,fill=ROXO); x=int(40+w+40)
    d.line((x,70,x,230),fill=OURO,width=4)
    d.text((x+30,95),'ATENDIMENTO',font=JK(48),fill=ESC); d.text((x+30,155),'AO IDOSO',font=JK(48),fill=ESC)
    im.save(O+'logo-horizontal-1200x300.png')
def peca(W,H,nome,titulo,linhas):
    im=Image.new('RGB',(W,H),ESC); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,H),fill=ROXO); d.rectangle((0,int(H*0.78),W,H),fill=ESC)
    esc=W/1200*1.25
    y=int(H*0.10)
    c(d,y,'Dra. Lays Reis',GV(int(110*esc)),BR,W); y+=int(150*esc)
    for t in titulo: c(d,y,t,JK(int(52*esc)),(233,207,152),W); y+=int(68*esc)
    y+=int(14*esc)
    for t in linhas: c(d,y,t,JK(int(32*esc),500),BR,W); y+=int(46*esc)
    f=JK(int(34*esc)); t='Agende pelo WhatsApp  ·  Atendimento particular'
    c(d,int(H*0.78)+int((H*0.22-40*esc)/2),t,f,BR,W)
    im.save(O+nome)
logo_q(); logo_h()
peca(1200,628,'anuncio-paisagem-1200x628.png',['Atendimento ao Idoso'],['Consulta com tempo para ouvir o paciente e a família','Médica · CRM-BA 36245 · Vitória da Conquista'])
peca(1200,1200,'anuncio-quadrado-1200x1200.png',['Atendimento','ao Idoso'],['Avaliação global e revisão','de medicamentos','Médica · CRM-BA 36245','Av. Jorge Teixeira, 29 – Candeias'])
peca(960,1200,'anuncio-retrato-960x1200.png',['Atendimento','ao Idoso'],['Família junto','na consulta','Médica · CRM-BA 36245','Vitória da Conquista – BA'])
print('ok')
