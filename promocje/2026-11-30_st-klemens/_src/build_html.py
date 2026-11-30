# Generuje szablony HTML materiałów promocyjnych St Klemens (30.11–06.12.2026)
P = [
  dict(name="Mini pączek bite", sub="z nadzieniem owocowym", label="DO KAWY", img="paczki_bite.png", kind="photo",
       old="2,15", new="1,70", unit="zł/szt.", pct="−21%"),
  dict(name="Deser śniadaniowy", sub="z granolą", label="NA ŚNIADANIE", img="deser_granola.svg", kind="ill",
       old="15,00", new="12,00", unit="zł", pct="−20%"),
  dict(name="Czekoladowa chmurka", sub="", label="DLA ŁASUCHÓW", img="chmurka_czekoladowa.svg", kind="ill",
       old="16,00", new="13,00", unit="zł", pct="−19%"),
]
HEAD = "Słodki tydzień aż do Mikołajek!"
DATES = "30 LISTOPADA – 6 GRUDNIA 2026 • CAŁY TYDZIEŃ"
PLACE = "ST KLEMENS • PARK HANDLOWY BIG • GORZÓW WIELKOPOLSKI"
LEGAL1 = "Promocja obowiązuje od 30 listopada do 6 grudnia 2026 r. lub do wyczerpania zapasów."
LEGAL2 = "*najniższa cena z ostatnich 30 dni przed obniżką"

def price(p):
    return f'''<div class="price"><div class="old">{p["old"]} zł*</div>
      <div class="new">{p["new"]}<span class="unit">{p["unit"]}</span></div></div>'''

def img(p):
    return f'<div class="pic {p["kind"]}"><img src="{p["img"]}" alt=""></div>'

def header():
    return f'''<header><div class="brand">St Klemens</div><div class="tag">CUKIERNIA &amp; KAWIARNIA</div>
      <h1><span class="star">✦</span> {HEAD} <span class="star">✦</span></h1></header>'''

def footer():
    return f'''<footer><div class="pill">{DATES}</div><div class="place">{PLACE}</div>
      <div class="legal">{LEGAL1}<br>{LEGAL2}</div></footer>'''

def row_cards():  # układ pionowy (ulotka, plakat)
    out = []
    for p in P:
        out.append(f'''<section class="card"><h2>{p["name"]} <em>{p["sub"]}</em></h2>
          <div class="body">{img(p)}<div class="mid"><div class="label">{p["label"]}</div><div class="pct">{p["pct"]}</div></div>{price(p)}</div></section>''')
    return "\n".join(out)

def col_cards():  # układ poziomy (TV, FB)
    out = []
    for p in P:
        out.append(f'''<section class="card">{img(p)}{price(p)}<div class="pct">{p["pct"]}</div>
          <div class="txt"><div class="label">{p["label"]}</div><h2>{p["name"]}</h2><em>{p["sub"]}</em></div></section>''')
    return "\n".join(out)

def page(cls, body, extra_css=""):
    return f'''<!doctype html><html lang="pl"><head><meta charset="utf-8">
<link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="style.css">
<style>{extra_css}</style></head><body class="{cls}"><div class="canvas">
<div class="deco d1">✦</div><div class="deco d2">✦</div><div class="deco d3">✦</div><div class="deco d4">✦</div>
{header()}<main>{body}</main>{footer()}</div></body></html>'''

# Formaty druku: (nazwa, szer. mm netto, wys. mm netto, spad mm)
PRINT = {"ulotka_a6": (105, 148, 3), "plakat_a3": (297, 420, 3)}
for name, (w, h, b) in PRINT.items():
    W, H = w + 2*b, h + 2*b
    ch = round(1000 * H / W, 1)
    css = f'''@page{{size:{W}mm {H}mm;margin:0}}
      html,body{{width:{W}mm;height:{H}mm}}
      .canvas{{width:1000px;height:{ch}px;zoom:calc({W}mm / 1000px);--bleed:{1000*b/W:.1f}px}}'''
    # zoom nie przyjmuje jednostek – liczymy ręcznie (1mm = 96/25.4 px)
    z = W * 96 / 25.4 / 1000
    css = css.replace(f"zoom:calc({W}mm / 1000px)", f"zoom:{z:.5f}")
    open(f"{name}.html", "w").write(page(f"portrait {name}", row_cards(), css))

open("ekran_tv.html", "w").write(page("tv", col_cards(), ".canvas{width:1920px;height:1080px}"))
open("facebook.html", "w").write(page("fb", col_cards(), ".canvas{width:1080px;height:1080px}"))
print("ok")
