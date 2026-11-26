# Imagens do e-mail Natal & Réveillon 2026/2027 (HTML -> PNG via Chrome headless -> JPG)
# KV Réveillon: cursiva Palisade Regular + números Cinzel Bold dourado. Fotos: 01_IMAGENS/Aprovadas.
import subprocess, pathlib
from PIL import Image
J = pathlib.Path(__file__).resolve().parents[2]
SRC = J/'00_RESOURCES'/'src'; OUT = J/'assets'; TMP = J/'00_RESOURCES'/'compose'
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
u = lambda p: (SRC/p).as_uri()
BASE = f"""<style>@font-face{{font-family:Palisade;src:url('{u('Palisade.otf')}')}}
@font-face{{font-family:CinzelB;src:url('{u('Cinzel-Bold.ttf')}');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:#0b1530;overflow:hidden}}
body{{position:relative;color:#fcf8f0}}
.script{{font-family:Palisade,cursive;font-weight:400;line-height:1}}
.cz{{font-family:CinzelB,serif;font-weight:700;line-height:1}}
.gold{{background:linear-gradient(180deg,#fff3cf 0%,#e9c77a 38%,#c99a45 62%,#f3dc9c 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}</style>"""

def render(name, w, h, body, q=82):
    html = TMP/f'{name}.html'
    html.write_text(f'<!doctype html><meta charset="utf-8">{BASE}<body style="width:{w}px;height:{h}px">{body}</body>', encoding='utf-8')
    png = TMP/f'{name}.png'
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',
        '--allow-file-access-from-files',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={png}',html.as_uri()],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(OUT/f'{name}.jpg', quality=q, optimize=True, progressive=True)
    print(name, (OUT/f'{name}.jpg').stat().st_size//1024, 'KB')

# Lettering "Réveillon 2026/7": Palisade + arte oficial 2026/7 (src/kv-2026-7.png, 466x280 transparente)
def kv_reveillon(top, script=190, art=480):
    return f"""<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center">
  <div class="script" style="font-size:{script}px;text-shadow:0 4px 22px rgba(0,0,0,.6)">Réveillon</div>
  <img src="{u('kv-2026-7.png')}" style="display:block;width:{art}px;margin:-{int(script*0.36)}px auto 0;filter:drop-shadow(0 6px 18px rgba(0,0,0,.7))">
</div>"""

# 1) HERO 1200x1000 — família na piscina à noite + KV "Réveillon 2026/7" no topo, acima das pessoas
render('01-hero-familia-fim-de-ano', 1200, 860, f"""
<div style="position:absolute;inset:0;background:url('{u('hero-familia-piscina-noite.png')}') 0 -215px/1200px auto no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,8,22,.82) 0%,rgba(5,8,22,.55) 34%,rgba(5,8,22,0) 56%)"></div>
{kv_reveillon(44, 150, 460)}""")

# 2) NATAL 1200x760 — ceia + lettering "Natal 2026"
render('02-natal-2026', 1200, 760, f"""
<div style="position:absolute;inset:0;background:url('{u('natal-ceia-gastronomia.jpg')}') center 92%/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,21,48,.78) 0%,rgba(11,21,48,.35) 42%,rgba(11,21,48,0) 62%)"></div>
<div style="position:absolute;left:0;right:0;top:34px;text-align:center;text-shadow:0 4px 22px rgba(0,0,0,.55)">
  <div class="script" style="font-size:210px">Natal</div>
  <div class="cz" style="font-size:64px;letter-spacing:18px;margin-top:-6px;color:#fcf8f0">2026</div>
</div>""")

# 3) RÉVEILLON 1200x760 — aérea noturna + KV "Réveillon 2026/7"
render('03-reveillon-2027', 1200, 760, f"""
<div style="position:absolute;inset:0;background:url('{u('reveillon-aerea-noite.png')}') center 58%/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,8,22,.85) 0%,rgba(5,8,22,.45) 45%,rgba(5,8,22,0) 70%)"></div>
{kv_reveillon(40, 160, 470)}""")
