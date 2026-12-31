// Rolka "Postanowienia, które smakują" – St Klemens, promocja 04.01–17.01.2027
//   Tortilla z mozzarellą 13,00 zł (16,90 zł*) · Matcha Mango 18,00 zł (24,00 zł*) · Croissant z mascarpone i owocami 14,00 zł (16,00 zł*)
// Zrobiona według Szkoły filmowej (01_Zasady_montazu.md + marki/st_klemens.md), plan zaakceptowany 31.12.2026:
//   - klatka zero = zbliżenie na przekrój tortilli z hookiem "Postanowienia NOWOROCZNE?", bez logo i czerni, sypie drobny śnieg,
//   - lista postanowień: 1. Jeść lżej (odhaczone -> tortilla), 2. Mniej kawy (odhaczone -> matcha mango),
//     3. Zero słodyczy – skreślone z odręcznym dopiskiem "no, prawie…" (moment główny, cisza) -> croissant jako nagroda,
//   - cena zawsze na miedzianym krążku z czapą śniegu, jak na zimowych plakatach,
//   - zwykłe cięcia, bez błysków; jedno przejście: zaspa śniegu podnosi się z dołu i odsłania planszę końcową (okładka).
// Kadry 9:16: python scripts/compose_rolka_04_17.py  →  06_ROLKA_INSTAGRAM/kadry/
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/promocja_04_17_stycznia_2027/06_ROLKA_INSTAGRAM/render_rolka_postanowienia.js" [frames_dir]
// ONLY_PREVIEW=1 → tylko klatki podglądu do frames_dir (PREVIEW_T=0,1.5,… własna lista sekund),
// FFMPEG=<ścieżka do ffmpeg> (np. z imageio_ffmpeg), PW_CHANNEL=chrome (domyślnie), CRF=20.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const OUT = __dirname;
const KADRY = path.join(OUT, 'kadry');
const PHOTOS = path.join(OUT, '..', '00_ZDJECIA_PRODUKTOW');
const FRAMES = process.argv[2] || path.join(OUT, '_frames');
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const FPS = 30;
const DURATION = 18.0;

// oś czasu (sekundy)
const T = { hook: 0, l1: 2.0, p1: 3.0, l2: 5.4, p2: 6.3, p2b: 7.2, l3: 8.8, strike: 9.6, hand: 9.9, p3: 10.6, p3b: 11.5,
  wipe: 12.95, board: 13.2, wipeEnd: 13.5, ask: 15.2 };

// ujęcia: a–b czas, z0→z1 skala (powolny ruch), ox/oy punkt, wokół którego skalujemy (% kadru)
const SHOTS = [
  { id: 's1_hook',    a: T.hook, b: T.l1,  z0: 1.12, z1: 1.00, ox: 36, oy: 56 },   // odjazd ze zbliżenia na przekrój
  { id: 's2_lista',   a: T.l1,   b: T.p1,  z0: 1.00, z1: 1.03, ox: 48, oy: 55 },   // całe tortille na desce
  { id: 's3_cena',    a: T.p1,   b: T.l2,  z0: 1.00, z1: 1.06, ox: 42, oy: 60 },   // bliżej – ptaszek i cena
  { id: 's4_lada',    a: T.l2,   b: T.p2,  z0: 1.00, z1: 1.03, ox: 50, oy: 56 },   // matcha szeroko przy ladzie
  { id: 's5_warstwy', a: T.p2,   b: T.p2b, z0: 1.03, z1: 1.06, ox: 54, oy: 56 },   // zbliżenie na warstwy
  { id: 's5_okno',    a: T.p2b,  b: T.l3,  z0: 1.00, z1: 1.05, ox: 50, oy: 58 },   // cała szklanka – cena
  { id: 's7_stol',    a: T.p3,   b: T.p3b, z0: 1.00, z1: 1.03, ox: 46, oy: 58 },   // croissanty na desce
  { id: 's7_blisko',  a: T.p3b,  b: T.wipeEnd, z0: 1.00, z1: 1.06, ox: 50, oy: 62 },   // blisko – cena (ruch staje na przejściu)
];

// postanowienia: a = wejście wiersza listy, tick = odhaczenie (albo crossed = już skreślone), nazwa i cenówka produktu
const ITEMS = [
  { n: 1, a: T.l1, tick: T.p1, end: T.l2, txt: 'Jeść <b>lżej</b>',   name: 'Tortilla z mozzarellą', nameT: T.p1 + 0.15, nameTop: 462,
    old: '16,90', now: '13,00', seal: T.p1 + 0.55, sealTop: 300 },
  { n: 2, a: T.l2, tick: T.p2, end: T.l3, txt: '<b>Mniej</b> kawy', name: 'Matcha Mango',          nameT: T.p2 + 0.15, nameTop: 462,
    old: '24,00', now: '18,00', seal: T.p2b + 0.1, sealTop: 445 },
  { n: 3, a: T.p3, crossed: true, end: T.wipeEnd, txt: '<b>Zero</b> słodyczy', hand: 'no, prawie…',
    name: 'Croissant z mascarpone<br>i owocami', nameT: T.p3 + 0.15, nameTop: 552,
    old: '16,00', now: '14,00', seal: T.p3b + 0.1, sealTop: 452 },
];

const jpg = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64');
const IMG = {};
for (const s of SHOTS) IMG[s.id] = jpg(path.join(KADRY, s.id + '.jpg'));
const CARD = { tortilla: jpg(path.join(PHOTOS, 'tortilla_pion.jpg')), matcha: jpg(path.join(PHOTOS, 'matcha_pion.jpg')), croissant: jpg(path.join(PHOTOS, 'croissant_pion.jpg')) };
const Z = JSON.parse(fs.readFileSync(path.join(KADRY, 'zima.json'), 'utf8'));   // ozdoby z winter_theme (jak na plakatach)

const C = { deep: '#07182A', ice: '#CFE3F3', ice2: '#F4FAFF', steel: '#A9C8E0', amber: '#FFB45E', navyText: '#0B2742' };
const FONTS = "@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700;1,800&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');";
const HI = 'radial-gradient(circle at 30% 26%, rgba(255,255,255,.34) 0%, rgba(255,255,255,0) 26%)';
const SEAL_BG = `${HI}, ${Z.RING}, ${Z.SEAL_GRAD}`;

function rnd(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

// sypiący śnieg (cały film): pozycja liczona z czasu, więc każda klatka jest powtarzalna
const FLAKES = (() => {
  const r = rnd(11), out = [];
  for (let i = 0; i < 56; i++) {
    const sz = [3, 4, 4, 5, 6, 7, 9, 11][Math.floor(r() * 8)];
    out.push({ x: +(r() * 1080).toFixed(0), y: +(r() * 2000).toFixed(0), sz, v: +(90 + sz * 14 + r() * 60).toFixed(0),
      amp: +(8 + r() * 26).toFixed(0), ph: +(r() * 6.28).toFixed(2), fr: +(0.5 + r() * 0.9).toFixed(2), op: +(sz > 6 ? 0.3 + r() * 0.3 : 0.5 + r() * 0.4).toFixed(2) });
  }
  return out;
})();

// nieruchome tło zimowe (scena z trzecim postanowieniem i plansza końcowa): drobny śnieg + zimne bokeh
const WINTER_DECOR = seed => {
  const r = rnd(seed); let h = '';
  for (let i = 0; i < 90; i++) { const s = [2, 3, 3, 4, 5][Math.floor(r() * 5)]; h += `<i class="dot" style="left:${(r() * 1080).toFixed(0)}px;top:${(r() * 1920).toFixed(0)}px;width:${s}px;height:${s}px;opacity:${(0.18 + r() * 0.4).toFixed(2)}"></i>`; }
  for (let i = 0; i < 6; i++) { const s = 70 + r() * 110; h += `<i class="bokeh" style="left:${(r() * (1080 - s)).toFixed(0)}px;top:${(r() * (1920 - s)).toFixed(0)}px;width:${s.toFixed(0)}px;height:${s.toFixed(0)}px;opacity:${(0.14 + r() * 0.2).toFixed(2)}"></i>`; }
  return h;
};

const TICK = `<svg class="tick" viewBox="0 0 100 100"><path d="M17,52 L40,76 L88,12" fill="none" stroke="${C.amber}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>`;

const card = (key, name, old, now) => `
  <div class="card">
    <div class="c-name">${name}</div>
    <div class="c-img"><img src="${CARD[key]}"></div>
    <div class="c-tag" data-tag><div class="c-old">${old} zł*</div><div class="c-now">${now}<span>zł</span></div></div>
  </div>`;

const REEL_HTML = `<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><style>
${FONTS}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:${C.deep}}
#stage{position:absolute;inset:0;overflow:hidden;font-family:'Plus Jakarta Sans',sans-serif;color:${C.ice2}}
.shot{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;display:none;will-change:transform}
.winter{position:absolute;inset:0;display:none;${Z.BG}}
.dot{position:absolute;border-radius:50%;background:#fff}
.bokeh{position:absolute;border-radius:50%;filter:blur(7px);
  background:radial-gradient(circle, rgba(215,235,255,.85) 0%, rgba(160,205,245,.3) 45%, rgba(160,205,245,0) 70%)}
#snow{position:absolute;inset:0}
#snow i{position:absolute;left:0;top:0;border-radius:50%;background:#fff}
#over{position:absolute;inset:0}
#scrim{position:absolute;left:0;top:0;width:1080px;height:1000px;
  background:linear-gradient(to bottom, rgba(5,18,33,.92) 0%, rgba(5,18,33,.78) 30%, rgba(5,18,33,.38) 62%, rgba(5,18,33,0) 100%)}

/* hook */
#h1{position:absolute;left:0;top:278px;width:1010px;text-align:center;display:none;transform-origin:50% 60%}
#h1 .s{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:84px;line-height:1.05;color:${C.ice2};text-shadow:0 4px 22px rgba(0,0,0,.6)}
#h1 .b{font-family:'Playfair Display',serif;font-weight:900;font-size:134px;line-height:1.1;letter-spacing:1px;color:${C.amber};text-shadow:0 6px 30px rgba(0,0,0,.6)}

/* wiersz listy postanowień */
.row{position:absolute;left:72px;top:282px;display:none}
.lab{font-size:27px;font-weight:800;letter-spacing:6px;text-transform:uppercase;color:${C.ice};text-shadow:0 2px 12px rgba(0,0,0,.6)}
.item{margin-top:14px;display:flex;align-items:center;gap:26px;white-space:nowrap}
.box{position:relative;flex:none;width:78px;height:78px;border:5px solid ${C.ice2};border-radius:15px;background:rgba(5,18,33,.35);box-shadow:0 4px 18px rgba(0,0,0,.4)}
.tick{position:absolute;left:-7px;top:-24px;width:104px;height:104px;overflow:visible;filter:drop-shadow(0 3px 6px rgba(0,0,0,.55))}
.txt{position:relative;font-family:'Playfair Display',serif;font-weight:900;font-size:92px;line-height:1.1;color:${C.ice2};text-shadow:0 4px 24px rgba(0,0,0,.55)}
.txt b{font-weight:900;color:${C.amber}}
.strike{position:absolute;left:-14px;right:-14px;top:56%;height:9px;border-radius:5px;background:${C.amber};transform-origin:0 50%;
  transform:rotate(-2.2deg) scaleX(0);box-shadow:0 2px 8px rgba(0,0,0,.5)}
.hand{position:absolute;font-family:'Great Vibes',cursive;line-height:1.15;color:#FFFFFF;white-space:nowrap;padding:0 24px 8px 6px;
  text-shadow:0 2px 5px rgba(0,0,0,.8), 0 4px 22px rgba(0,0,0,.7)}
.row .hand{left:112px;top:150px;font-size:86px;transform:rotate(-3deg);transform-origin:0 50%}
.name{position:absolute;left:72px;display:none;font-family:'Playfair Display',serif;font-weight:700;font-size:44px;line-height:1.16;color:${C.ice2};
  text-shadow:0 3px 16px rgba(0,0,0,.65);padding-left:22px;border-left:4px solid ${C.amber};white-space:nowrap}

/* cenówka: miedziany krążek z czapą śniegu (jak na plakatach) */
.seal{position:absolute;left:635px;width:300px;height:300px;border-radius:50%;border:4px solid #fff;background:${SEAL_BG};
  box-shadow:0 20px 44px rgba(2,10,20,.55), inset 0 -14px 30px rgba(90,30,0,.22);
  display:none;flex-direction:column;align-items:center;justify-content:center;padding-top:46px}
.seal::before,.c-tag::before{content:'';position:absolute;left:-7.3%;top:-10%;width:114.6%;height:114.6%;
  background:${Z.SNOWCAP} center / 100% 100% no-repeat;filter:drop-shadow(0 4px 5px rgba(60,20,0,.28))}
.seal .old{position:relative;font-size:37px;font-weight:700;color:rgba(255,248,240,.95)}
.seal .old i{position:absolute;left:-6px;right:-6px;top:52%;height:4px;border-radius:2px;background:#FFF8F0;transform-origin:0 50%}
.seal .now{font-family:'Playfair Display',serif;font-weight:900;font-size:80px;color:#fff;line-height:1.05;white-space:nowrap;text-shadow:0 3px 12px rgba(90,30,0,.4)}
.seal .now span{font-family:'Plus Jakarta Sans',sans-serif;font-size:34px;font-weight:800;margin-left:6px}

/* trzecie postanowienie na zimowym tle – moment główny */
#q3{position:absolute;left:0;top:724px;width:1030px;display:none;flex-direction:column;align-items:center}
#q3 .lab{font-size:30px}
#q3 .item{margin-top:22px;gap:30px}
#q3 .box{width:88px;height:88px}
#q3 .txt{font-size:104px}
#q3 .hand{position:relative;margin-top:26px;font-size:132px;transform:rotate(-4deg)}

/* plansza końcowa = okładka */
.winter .z-flake{position:absolute}
#drift{position:absolute;left:0;bottom:-2px;width:1080px;height:150px;background:${Z.SNOWDRIFT} center / 100% 100% no-repeat}
#bwrap{position:absolute;inset:0;display:none}
.b-logo{position:absolute;left:0;top:254px;width:1080px;text-align:center;font-family:'Playfair Display',serif;font-weight:700;font-size:80px;letter-spacing:4px;color:${C.ice2};line-height:1;text-shadow:0 2px 16px rgba(3,14,28,.45)}
.b-sub{position:absolute;left:0;top:343px;width:1080px;text-align:center;font-size:24px;font-weight:800;letter-spacing:7px;color:${C.steel};text-transform:uppercase}
.b-script{position:absolute;left:0;top:380px;width:1080px;text-align:center;font-family:'Great Vibes',cursive;font-size:72px;color:${C.ice2};line-height:1.2;text-shadow:0 2px 14px rgba(3,14,28,.5)}
.cards{position:absolute;left:96px;top:478px;width:888px;display:flex;gap:15px}
.card{position:relative;width:286px;height:680px}
.c-name{height:76px;font-family:'Playfair Display',serif;font-weight:700;font-size:29px;line-height:1.12;text-align:center;color:${C.ice2};white-space:nowrap;
  display:flex;align-items:center;justify-content:center}
.c-img{position:absolute;left:5px;top:86px;width:276px;height:520px;border-radius:138px 138px 18px 18px;overflow:hidden;
  box-shadow:0 14px 34px rgba(2,10,20,.45), 0 0 0 2.5px ${C.ice2}, 0 0 0 7px rgba(207,227,243,0), 0 0 0 8.2px rgba(207,227,243,.45)}
.c-img img{width:100%;height:100%;object-fit:cover;display:block}
.c-img::after{content:'';position:absolute;left:0;right:0;bottom:-1px;height:6.4%;background:${Z.SNOWDRIFT} center / 100% 100% no-repeat}
.c-tag{position:absolute;left:55px;top:500px;width:176px;height:176px;border-radius:50%;border:3px solid #fff;background:${SEAL_BG};
  box-shadow:0 14px 30px rgba(2,10,20,.55), inset 0 -10px 22px rgba(90,30,0,.22);
  display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:26px}
.c-old{font-size:22px;font-weight:700;color:rgba(255,248,240,.95);text-decoration:line-through;text-decoration-thickness:2.5px}
.c-now{font-family:'Playfair Display',serif;font-weight:900;font-size:45px;line-height:1.05;color:#fff;white-space:nowrap;text-shadow:0 2px 8px rgba(90,30,0,.4)}
.c-now span{font-family:'Plus Jakarta Sans',sans-serif;font-size:21px;font-weight:800;margin-left:3px}
.b-rib{position:absolute;left:150px;top:1174px;width:780px;height:66px;background:linear-gradient(180deg,#FFFFFF 0%,#E3EFF9 55%,#BDD5E9 100%);
  clip-path:polygon(0 0,100% 0,calc(100% - 22px) 50%,100% 100%,0 100%,22px 50%);
  display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;letter-spacing:3px;color:${C.navyText};white-space:nowrap}
.b-rib b{font-weight:800;font-size:32px;margin-left:14px;letter-spacing:2.5px}
.b-ask{position:absolute;left:0;top:1258px;width:1080px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:62px;color:${C.amber};text-shadow:0 3px 16px rgba(0,0,0,.4)}
.b-adr{position:absolute;left:0;top:1356px;width:1080px;text-align:center;font-size:27px;font-weight:800;letter-spacing:2.5px;color:${C.ice2}}
.b-leg{position:absolute;left:0;top:1402px;width:1080px;text-align:center;font-size:22px;font-weight:600;line-height:1.4;color:rgba(244,250,255,.84)}

/* przejście: grzbiet zaspy sunie w górę i odsłania planszę */
#crest{position:absolute;left:0;top:0;width:1080px;height:420px;display:none}
</style></head><body><div id="stage">
  ${SHOTS.map(s => `<img class="shot" id="${s.id}" src="${IMG[s.id]}">`).join('\n  ')}
  <div class="winter" id="dark">${WINTER_DECOR(3)}${Z.CORNER_L}${Z.CORNER_R}</div>
  <div class="winter" id="board">${WINTER_DECOR(5)}${Z.CORNER_L}${Z.CORNER_R}<div id="drift"></div></div>
  <div id="snow">${FLAKES.map(f => `<i style="width:${f.sz}px;height:${f.sz}px;opacity:${f.op};${f.sz > 6 ? `filter:blur(${f.sz > 9 ? 2.2 : 1.3}px)` : ''}"></i>`).join('')}</div>

  <div id="over">
    <div id="scrim"></div>
    <div id="h1"><div class="s">Postanowienia</div><div class="b">noworoczne?</div></div>

    ${ITEMS.map((p, i) => `<div class="row" id="r${i}"><div class="lab">Postanowienie nr ${p.n}</div>
      <div class="item"><div class="box">${p.crossed ? '' : TICK}</div><div class="txt">${p.txt}${p.crossed ? '<i class="strike" style="transform:rotate(-2.2deg) scaleX(1)"></i>' : ''}</div></div>
      ${p.hand ? `<div class="hand">${p.hand}</div>` : ''}</div>
    <div class="name" id="n${i}" style="top:${p.nameTop}px">${p.name}</div>
    <div class="seal" id="b${i}" style="top:${p.sealTop}px"><div class="old">${p.old} zł*<i></i></div><div class="now">${p.now}<span>zł</span></div></div>`).join('\n    ')}

    <div id="q3"><div class="lab">Postanowienie nr 3</div>
      <div class="item"><div class="box"></div><div class="txt"><b>Zero</b> słodyczy<i class="strike" id="q3s"></i></div></div>
      <div class="hand" id="q3h">no, prawie…</div></div>
  </div>

  <div id="bwrap">
    <div class="b-logo">St Klemens</div>
    <div class="b-sub">Cukiernia &amp; Kawiarnia</div>
    <div class="b-script">Zimowe smaki stycznia</div>
    <div class="cards">
      ${card('tortilla', 'Tortilla<br>z mozzarellą', '16,90', '13,00')}
      ${card('matcha', 'Matcha<br>Mango', '24,00', '18,00')}
      ${card('croissant', 'Croissant<br>z mascarpone', '16,00', '14,00')}
    </div>
    <div class="b-rib" id="rib">ZIMOWE PROMOCJE<b>4 – 17 STYCZNIA</b></div>
    <div class="b-ask" id="ask">A Twoje postanowienie?</div>
    <div class="b-adr" id="adr">PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="b-leg" id="leg">Promocja obowiązuje od 4 do 17 stycznia 2027 lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni przed obniżką</div>
  </div>

  <svg id="crest" viewBox="0 0 1080 420" preserveAspectRatio="none">
    <defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".34" stop-color="#F4FAFF"/>
      <stop offset=".6" stop-color="#CFE3F3" stop-opacity=".75"/><stop offset="1" stop-color="#9DC2E0" stop-opacity="0"/></linearGradient></defs>
    <path d="M0,420 V66 C60,40 130,24 205,40 C285,58 340,84 425,66 C505,48 580,12 680,30 C770,48 830,76 915,62 C985,50 1040,38 1080,52 V420 Z" fill="rgba(20,50,80,.25)" transform="translate(0 -12)"/>
    <path d="M0,420 V66 C60,40 130,24 205,40 C285,58 340,84 425,66 C505,48 580,12 680,30 C770,48 830,76 915,62 C985,50 1040,38 1080,52 V420 Z" fill="url(#cg)"/>
  </svg>
</div>
<script>
const T=${JSON.stringify(T)}, SHOTS=${JSON.stringify(SHOTS)}, ITEMS=${JSON.stringify(ITEMS)}, FL=${JSON.stringify(FLAKES)};
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a===undefined?0:a,Math.min(b===undefined?1:b,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const show=(el,on,d)=>{el.style.display=on?(d||'block'):'none'};
const flakes=[...$('snow').children];

window.renderAt=function(t){
  const onBoard=t>=T.wipeEnd, tt=Math.min(t,T.wipe);          // na przejściu scena z croissantem staje
  const inDark=tt>=T.l3&&tt<T.p3, product=tt>=T.l1&&!inDark&&!onBoard;

  // --- ujęcia: zwykłe cięcia, powolny ruch ---
  SHOTS.forEach(s=>{
    const el=$(s.id), on=!onBoard&&tt>=s.a&&tt<s.b;
    show(el,on); if(!on)return;
    const z=s.z0+(s.z1-s.z0)*clamp((tt-s.a)/(Math.min(s.b,T.wipe)-s.a));
    el.style.transformOrigin=s.ox+'% '+s.oy+'%';
    el.style.transform='scale('+z.toFixed(5)+')';
  });
  show($('dark'),inDark);
  show($('scrim'),!inDark&&!onBoard);

  // --- śnieg: sypie cały czas; na zdjęciach produktów co drugi płatek, żeby nie zasłaniał jedzenia ---
  flakes.forEach((el,i)=>{
    const f=FL[i];
    if(product&&i%2){el.style.display='none';return}
    el.style.display='block';
    const y=(f.y+f.v*t)%2000-40, x=f.x+f.amp*Math.sin(f.ph+f.fr*t);
    el.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px)';
  });

  // --- hook: gotowy w klatce zero ---
  const h1=$('h1'); show(h1,t<T.l1);
  if(t<T.l1) h1.style.transform='scale('+(1.03-0.03*t/T.l1).toFixed(4)+')';

  // --- lista postanowień + produkt ---
  ITEMS.forEach((p,i)=>{
    const on=!onBoard&&tt>=p.a&&tt<p.end, row=$('r'+i), nm=$('n'+i), b=$('b'+i);
    show(row,on); show(nm,on&&tt>=p.nameT); show(b,on&&tt>=p.seal,'flex'); if(!on)return;
    if(!p.crossed){
      const q=ease((tt-p.a)/0.24);
      row.style.opacity=q.toFixed(3); row.style.transform='translateX('+((1-q)*-28).toFixed(1)+'px)';
      const k=clamp((tt-p.tick)/0.24);
      row.querySelector('.tick path').setAttribute('stroke-dashoffset',(1-ease(k)).toFixed(4));
      row.querySelector('.box').style.transform='scale('+(1+0.14*Math.sin(Math.PI*clamp((tt-p.tick)/0.3))).toFixed(4)+')';
    }
    if(tt>=p.nameT){ const q=ease((tt-p.nameT)/0.3); nm.style.opacity=q.toFixed(3); nm.style.transform='translateX('+((1-q)*-20).toFixed(1)+'px)'; }
    if(tt>=p.seal){
      const D=tt-p.seal;
      b.style.transform='rotate('+(-9*(1-ease(D/0.45))).toFixed(3)+'deg) scale('+back(D/0.36).toFixed(4)+')';
      b.querySelector('.old i').style.transform='scaleX('+ease((D-0.34)/0.16).toFixed(3)+')';
      const q=clamp((D-0.44)/0.3), now=b.querySelector('.now');
      now.style.opacity=clamp(q*3).toFixed(3);
      now.style.transform='scale('+(0.5+0.5*back(q)).toFixed(4)+')';
    }
  });

  // --- trzecie postanowienie: wchodzi, chwila ciszy, kreska, odręczny dopisek ---
  const q3=$('q3'); show(q3,inDark,'flex');
  if(inDark){
    const q=ease((t-T.l3)/0.3);
    q3.style.opacity=q.toFixed(3); q3.style.transform='translateY('+((1-q)*26).toFixed(1)+'px)';
    $('q3s').style.transform='rotate(-2.2deg) scaleX('+ease((t-T.strike)/0.26).toFixed(4)+')';
    const hq=clamp((t-T.hand)/0.42);
    $('q3h').style.clipPath='inset(-20% '+((1-hq)*100).toFixed(2)+'% -20% 0)';
  }

  // --- przejście: zaspa śniegu podnosi się z dołu i odsłania planszę końcową ---
  const bd=$('board'), bw=$('bwrap'), cr=$('crest'), ov=$('over');
  if(t>=T.wipe){
    const cy=onBoard?-500:1920-(1920+420)*smooth((t-T.wipe)/(T.wipeEnd-T.wipe));   // góra grzbietu zaspy
    const edge=clamp(cy+100,0,1920);
    show(bd,true); show(bw,true); show(cr,!onBoard);
    cr.style.transform='translateY('+cy.toFixed(1)+'px)';
    bd.style.clipPath=bw.style.clipPath=onBoard?'none':'inset('+edge.toFixed(1)+'px 0 0 0)';
    show(ov,!onBoard); ov.style.clipPath='inset(0 0 '+(1920-edge).toFixed(1)+'px 0)';
    const L=t-T.board;
    bw.querySelectorAll('[data-tag]').forEach((n,i)=>{
      const q=clamp((L-0.32-i*0.12)/0.3);
      n.style.opacity=clamp(q*3).toFixed(3); n.style.transform='scale('+(0.4+0.6*back(q)).toFixed(4)+')';
    });
    $('rib').style.transform='scaleX('+ease((L-0.7)/0.28).toFixed(4)+')';
    const fa=ease((L-0.85)/0.35).toFixed(3); $('adr').style.opacity=fa; $('leg').style.opacity=fa;
    const a=ease((t-T.ask)/0.4), ask=$('ask');
    ask.style.opacity=a.toFixed(3); ask.style.transform='translateY('+((1-a)*24).toFixed(1)+'px)';
  } else { show(bd,false); show(bw,false); show(cr,false); show(ov,true); ov.style.clipPath='none'; }
};
renderAt(0);
</script></body></html>`;

(async () => {
  const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || 'chrome' });
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  page.on('pageerror', e => { console.error('BŁĄD STRONY:', e.message); process.exitCode = 1; });
  await page.setContent(REEL_HTML, { waitUntil: 'networkidle' });
  await page.evaluate(async () => {
    const specs = ['900 100px "Playfair Display"', '800 100px "Playfair Display"', '700 60px "Playfair Display"',
      'italic 700 60px "Playfair Display"', '60px "Great Vibes"', '600 20px "Plus Jakarta Sans"', '700 30px "Plus Jakarta Sans"', '800 30px "Plus Jakarta Sans"'];
    await Promise.all(specs.map(f => document.fonts.load(f, 'Postanowienia Jeść lżej słodyczy mozzarellą Twoje żźćńąę 13,00 …')));
    await document.fonts.ready;
    const missing = specs.filter(f => !document.fonts.check(f));
    if (missing.length) throw new Error('Brak fontów: ' + missing.join(', '));
    await Promise.all([...document.images].map(i => i.decode()));
  });

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    const times = process.env.PREVIEW_T ? process.env.PREVIEW_T.split(',').map(Number)
      : Array.from({ length: Math.round(DURATION / 0.5) }, (_, i) => i * 0.5);
    for (const t of times) {
      await page.evaluate(t => renderAt(t), t);
      await page.screenshot({ path: path.join(FRAMES, `preview_${t.toFixed(2).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }

  await page.evaluate(t => renderAt(t), DURATION - 0.5);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_POSTANOWIENIA_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
  console.log('okładka OK');

  const N = Math.round(DURATION * FPS);
  for (let i = 0; i < N; i++) {
    await page.evaluate(t => renderAt(t), i / FPS);
    await page.screenshot({ path: path.join(FRAMES, `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 95 });
    if (i % 60 === 0) console.log(`klatka ${i}/${N}`);
  }
  await browser.close();

  execFileSync(FFMPEG, ['-y', '-framerate', String(FPS), '-i', path.join(FRAMES, 'f%04d.jpg'),
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100', '-shortest',
    // klatki JPEG mają pełny zakres jasności – zamiana na standardowy zakres wideo (bt709), żeby aplikacje nie zmieniały kontrastu
    '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
    '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', process.env.CRF || '20', '-profile:v', 'high',
    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart',
    path.join(OUT, 'ROLKA_POSTANOWIENIA_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
