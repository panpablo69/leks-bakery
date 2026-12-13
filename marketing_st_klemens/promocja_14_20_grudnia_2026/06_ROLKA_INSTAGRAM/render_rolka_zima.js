// Rolka "Za oknem zima" – St Klemens, promocja 14.12–20.12.2026
//   Trójkąt z wiśnią 4,20 zł (5,50 zł*) · Bułka z guacamole 10,90 zł (13,90 zł*) · Ciasto tiramisu 45,00 zł (58,00 zł*)
// Zrobiona według Szkoły filmowej (01_Zasady_montazu.md + marki/st_klemens.md):
//   - klatka zero = gotowa kompozycja (produkt przy oknie, za szybą śnieg, hook "Za oknem ZIMA"), bez logo i czerni,
//   - produkty na pełnym ekranie na prawdziwych zdjęciach, ruch z kilku ujęć pod różnymi kątami i z powolnych najazdów,
//   - zwykłe cięcia, bez błysków; jedno przejście z kadru (szron z okna zabiela ekran) przed momentem głównym,
//   - jeden moment główny: plansza z trzema cenami (okładka), po wejściu nic się na niej nie rusza poza pytaniem.
// Kadry 9:16: python scripts/compose_rolka_14_20.py  →  06_ROLKA_INSTAGRAM/kadry/
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/promocja_14_20_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_zima.js" [frames_dir]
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
const T = { hook: 0, warm: 1.5, p1: 3.1, p2: 6.3, p3: 9.3, frost: 12.9, board: 13.5, ask: 15.4 };

// ujęcia: a–b czas, z0→z1 skala (najazd), ox/oy punkt, do którego najeżdżamy (% kadru), stop = sekunda zatrzymania ruchu
const SHOTS = [
  { id: 's1_okno',   a: T.hook, b: T.warm, z0: 1.00, z1: 1.13, ox: 40, oy: 64 },   // z okna na deskę
  { id: 's2_cieplo', a: T.warm, b: T.p1,   z0: 1.00, z1: 1.06, ox: 56, oy: 33 },   // czubek ciastka stoi w miejscu pod napisem
  { id: 's3_a', a: T.p1,        b: T.p1 + 0.35, z0: 1.03, z1: 1.03, ox: 50, oy: 58 },  // trzy kąty po 0,35 s = "obrót" deski
  { id: 's3_c', a: T.p1 + 0.35, b: T.p1 + 0.70, z0: 1.03, z1: 1.03, ox: 50, oy: 58 },
  { id: 's3_b', a: T.p1 + 0.70, b: T.p1 + 1.05, z0: 1.03, z1: 1.03, ox: 50, oy: 58 },
  { id: 's3_d', a: T.p1 + 1.05, b: T.p2,   z0: 1.00, z1: 1.07, ox: 46, oy: 60 },
  { id: 's4_a', a: T.p2,        b: T.p2 + 1.6, z0: 1.00, z1: 1.05, ox: 50, oy: 58 },
  { id: 's4_b', a: T.p2 + 1.6,  b: T.p3,   z0: 1.00, z1: 1.06, ox: 50, oy: 56 },       // zbliżenie przekroju
  { id: 's5_a', a: T.p3,        b: T.p3 + 1.7, z0: 1.00, z1: 1.04, ox: 50, oy: 56 },
  { id: 's5_b', a: T.p3 + 1.7,  b: T.board, z0: 1.00, z1: 1.10, ox: 46, oy: 60, stop: T.frost },  // najazd na warstwy, potem stop
];

// produkty: nazwa w dwóch wierszach (rzeczownik duży, dopowiedzenie kursywą), dopisek, ceny, kiedy spada bombka z ceną
const PRODUCTS = [
  { t: T.p1, end: T.p2,    big: 'Trójkąt', it: 'z wiśnią',    sub: 'do kawy',                       old: '5,50',  now: '4,20',  size: 104, drop: T.p1 + 1.2 },
  { t: T.p2, end: T.p3,    big: 'Bułka',   it: 'z guacamole', sub: 'śniadanie albo lunch',          old: '13,90', now: '10,90', size: 84,  drop: T.p2 + 0.55 },
  { t: T.p3, end: T.board, big: 'Ciasto',  it: 'tiramisu',    sub: 'na słodkie spotkanie',          old: '58,00', now: '45,00', size: 84,  drop: T.p3 + 0.55 },
];

const jpg = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64');
const IMG = {};
for (const s of SHOTS) IMG[s.id] = jpg(path.join(KADRY, s.id + '.jpg'));
const CARD = { trojkat: jpg(path.join(PHOTOS, 'trojkat_pion.jpg')), bulka: jpg(path.join(PHOTOS, 'bulka_pion.jpg')), tiramisu: jpg(path.join(PHOTOS, 'tiramisu_pion.jpg')) };
const FIR_L = fs.readFileSync(path.join(KADRY, 'fir_L.svg'), 'utf8');
const FIR_R = fs.readFileSync(path.join(KADRY, 'fir_R.svg'), 'utf8');

const C = { pine: '#0F3326', deep: '#08201A', gold: '#D9B25F', gold2: '#F1D99A', berry: '#8E1F33', cream: '#FBF3E4' };
const FONTS = "@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700;1,800&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');";

function rnd(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

// śnieg za szybą (tylko hook) – parametry płatków, ruch liczony w renderAt
const FLAKES = (() => { const r = rnd(11); const a = []; for (let i = 0; i < 90; i++) a.push({ x: r() * 1080, y: r() * 900, v: 90 + r() * 150, s: 5 + r() * 10, f: 0.8 + r() * 1.6, p: r() * 6.28, o: 0.65 + r() * 0.35 }); return a; })();

// plansza końcowa: drobny śnieg i złote iskierki w tle (nieruchome)
const BOARD_DECOR = (() => {
  const r = rnd(5); let h = '';
  for (let i = 0; i < 120; i++) { const s = [2, 3, 3, 4, 5, 6][Math.floor(r() * 6)]; h += `<i class="dot" style="left:${(r() * 1080).toFixed(0)}px;top:${(r() * 1920).toFixed(0)}px;width:${s}px;height:${s}px;opacity:${(0.2 + r() * 0.5).toFixed(2)}"></i>`; }
  const SP = 'M0,-10 Q1.4,-1.4 10,0 Q1.4,1.4 0,10 Q-1.4,1.4 -10,0 Q-1.4,-1.4 0,-10Z';
  for (let i = 0; i < 16; i++) {
    const x = r() * 1040, y = 1600 + r() * 290, s = 16 + r() * 26;   // tylko pod treścią – nic nie wchodzi pod napisy
    h += `<svg class="spark" viewBox="-10 -10 20 20" style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px;width:${s.toFixed(0)}px;height:${s.toFixed(0)}px;opacity:${(0.25 + r() * 0.4).toFixed(2)}"><path d="${SP}" fill="${C.gold2}"/></svg>`;
  }
  return h;
})();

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
#stage{position:absolute;inset:0;overflow:hidden;font-family:'Plus Jakarta Sans',sans-serif;color:${C.cream}}
.shot{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;display:none;will-change:transform}
#snow i{position:absolute;border-radius:50%;background:#fff;display:block}
#scrim{position:absolute;left:0;top:0;width:1080px;height:980px;
  background:linear-gradient(to bottom, rgba(6,26,20,.90) 0%, rgba(6,26,20,.74) 30%, rgba(6,26,20,.34) 62%, rgba(6,26,20,0) 100%)}

/* hook */
.hook{position:absolute;left:0;width:1080px;text-align:center;display:none}
#h1{top:292px}
#h1 .s{font-size:60px;font-weight:700;letter-spacing:5px;text-transform:uppercase;color:${C.cream};text-shadow:0 3px 18px rgba(0,0,0,.55)}
#h1 .b{font-family:'Playfair Display',serif;font-weight:900;font-size:262px;line-height:.98;letter-spacing:10px;color:#fff;
  text-shadow:0 6px 34px rgba(0,0,0,.5)}
#h2{top:286px}
#h2 .s{font-size:60px;font-weight:700;letter-spacing:5px;text-transform:uppercase;color:${C.cream};text-shadow:0 3px 18px rgba(0,0,0,.55)}
#h2 .b{font-family:'Playfair Display',serif;font-weight:900;font-size:156px;line-height:1.08;color:${C.gold2};text-shadow:0 6px 30px rgba(0,0,0,.5)}
#h2 .e{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:72px;color:${C.cream};text-shadow:0 3px 18px rgba(0,0,0,.55)}

/* produkt: nazwa po lewej, bombka z ceną po prawej */
.prod{position:absolute;left:72px;top:296px;width:600px;display:none}
.prod .big{font-family:'Playfair Display',serif;font-weight:800;font-size:124px;line-height:1.0;color:${C.cream};text-shadow:0 4px 24px rgba(0,0,0,.5)}
.prod .it{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:80px;line-height:1.12;color:${C.gold2};text-shadow:0 4px 22px rgba(0,0,0,.5)}
.prod .sub{margin-top:22px;font-size:29px;white-space:nowrap;font-weight:800;letter-spacing:3.5px;text-transform:uppercase;color:${C.cream};
  display:flex;align-items:center;gap:16px;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.prod .sub::before{content:'';width:46px;height:3px;border-radius:2px;background:${C.gold}}
.bauble{position:absolute;left:800px;top:0;width:0;height:0;display:none;transform-origin:0 -260px}
.bauble .str{position:absolute;left:-2px;top:-300px;width:4px;height:712px;background:linear-gradient(90deg,#B98F3C,#F1D99A,#B98F3C)}
.bauble .cap{position:absolute;left:-29px;top:408px;width:58px;height:36px;border-radius:9px 9px 4px 4px;
  background:linear-gradient(90deg,#8A6420 0%,#FFF0BF 32%,#E9C46F 58%,#8A6420 100%);box-shadow:0 3px 8px rgba(0,0,0,.35)}
.bauble .ball{position:absolute;left:-168px;top:436px;width:336px;height:336px;border-radius:50%;border:5px solid ${C.gold2};
  background:radial-gradient(circle at 29% 23%, rgba(255,255,255,.42) 0%, rgba(255,255,255,0) 24%), radial-gradient(circle at 35% 30%, #C23A52 0%, #8E1F33 45%, #5E1020 100%);
  box-shadow:0 22px 48px rgba(0,0,0,.5), inset 0 -16px 32px rgba(0,0,0,.22);
  display:flex;flex-direction:column;align-items:center;justify-content:center}
.bauble .old{position:relative;font-size:40px;font-weight:700;color:rgba(251,243,228,.92);margin-top:6px}
.bauble .old i{position:absolute;left:-6px;right:-6px;top:52%;height:4px;border-radius:2px;background:${C.cream};transform-origin:0 50%}
.bauble .now{font-family:'Playfair Display',serif;font-weight:900;color:#fff;line-height:1.05;white-space:nowrap;text-shadow:0 3px 12px rgba(0,0,0,.35)}
.bauble .now span{font-family:'Plus Jakarta Sans',sans-serif;font-size:36px;font-weight:800;margin-left:6px}

/* szron */
#frost{position:absolute;inset:0;display:none}

/* plansza końcowa = moment główny i okładka */
#board{position:absolute;inset:0;display:none;background:radial-gradient(ellipse 85% 60% at 50% 44%, #22604A 0%, #0F3326 52%, #071B15 100%)}
#board .dot{position:absolute;border-radius:50%;background:#fff}
#board .spark{position:absolute}
#board .fir{position:absolute;left:0;top:0;width:1080px;height:330px}
#board .fir svg{position:absolute;left:0;top:0}
#bwrap{position:absolute;inset:0}
.b-logo{position:absolute;left:0;top:262px;width:1080px;text-align:center;font-family:'Playfair Display',serif;font-weight:700;font-size:80px;letter-spacing:4px;color:${C.cream};line-height:1}
.b-sub{position:absolute;left:0;top:352px;width:1080px;text-align:center;font-size:24px;font-weight:800;letter-spacing:7px;color:${C.gold};text-transform:uppercase}
.b-script{position:absolute;left:0;top:392px;width:1080px;text-align:center;font-family:'Great Vibes',cursive;font-size:74px;color:${C.gold2};line-height:1.2;text-shadow:0 2px 12px rgba(0,0,0,.35)}
.cards{position:absolute;left:96px;top:508px;width:888px;display:flex;gap:15px}
.card{position:relative;width:286px;height:660px}
.c-name{height:50px;font-family:'Playfair Display',serif;font-weight:700;font-size:33px;text-align:center;color:${C.cream};white-space:nowrap}
.c-img{position:absolute;left:5px;top:58px;width:276px;height:546px;border-radius:138px 138px 18px 18px;overflow:hidden;
  box-shadow:0 14px 34px rgba(0,0,0,.4), 0 0 0 2.5px ${C.gold}, 0 0 0 7px rgba(217,178,95,0), 0 0 0 8.2px rgba(217,178,95,.5)}
.c-img img{width:100%;height:100%;object-fit:cover;display:block}
.c-tag{position:absolute;left:33px;top:522px;width:220px;height:126px;border-radius:18px;border:3px solid ${C.gold2};
  background:radial-gradient(circle at 30% 20%, #C23A52 0%, #8E1F33 55%, #5E1020 100%);box-shadow:0 12px 26px rgba(0,0,0,.45);
  display:flex;flex-direction:column;align-items:center;justify-content:center}
.c-old{font-size:25px;font-weight:700;color:rgba(251,243,228,.9);text-decoration:line-through;text-decoration-thickness:2.5px}
.c-now{font-family:'Playfair Display',serif;font-weight:900;font-size:58px;line-height:1.05;color:#fff;white-space:nowrap}
.c-now span{font-family:'Plus Jakarta Sans',sans-serif;font-size:25px;font-weight:800;margin-left:4px}
.b-rib{position:absolute;left:190px;top:1204px;width:700px;height:66px;background:${C.berry};border-top:2px solid ${C.gold};border-bottom:2px solid ${C.gold};
  clip-path:polygon(0 0,100% 0,calc(100% - 22px) 50%,100% 100%,0 100%,22px 50%);
  display:flex;align-items:center;justify-content:center;font-size:27px;font-weight:800;letter-spacing:3px;color:${C.cream};white-space:nowrap}
.b-rib b{color:${C.gold2};font-weight:800;font-size:33px;margin-left:14px;letter-spacing:2.5px}
.b-ask{position:absolute;left:0;top:1298px;width:1080px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:62px;color:${C.gold2};text-shadow:0 3px 16px rgba(0,0,0,.4)}
.b-adr{position:absolute;left:0;top:1404px;width:1080px;text-align:center;font-size:27px;font-weight:800;letter-spacing:2.5px;color:${C.cream}}
.b-leg{position:absolute;left:0;top:1500px;width:1080px;text-align:center;font-size:22px;font-weight:600;line-height:1.4;color:rgba(251,243,228,.82)}
</style></head><body><div id="stage">
  ${SHOTS.map(s => `<img class="shot" id="${s.id}" src="${IMG[s.id]}">`).join('\n  ')}
  <div id="snow"></div>
  <div id="scrim"></div>

  <div class="hook" id="h1"><div class="s">Za oknem</div><div class="b">ZIMA</div></div>
  <div class="hook" id="h2"><div class="s" data-l="0">W środku</div><div class="b" data-l="1">3 powody,</div><div class="e" data-l="2">żeby wejść</div></div>

  ${PRODUCTS.map((p, i) => `<div class="prod" id="p${i}"><div class="big">${p.big}</div><div class="it">${p.it}</div><div class="sub">${p.sub}</div></div>
  <div class="bauble" id="b${i}"><div class="str"></div><div class="cap"></div><div class="ball">
    <div class="old">${p.old} zł*<i></i></div><div class="now" style="font-size:${p.size}px">${p.now}<span>zł</span></div></div></div>`).join('\n  ')}

  <div id="board">
    ${BOARD_DECOR}
    <div class="fir">${FIR_L}${FIR_R}</div>
    <div id="bwrap">
      <div class="b-logo">St Klemens</div>
      <div class="b-sub">Cukiernia &amp; Kawiarnia</div>
      <div class="b-script">Świąteczne smaki tygodnia</div>
      <div class="cards">
        ${card('trojkat', 'Trójkąt z wiśnią', '5,50', '4,20')}
        ${card('bulka', 'Bułka z guacamole', '13,90', '10,90')}
        ${card('tiramisu', 'Ciasto tiramisu', '58,00', '45,00')}
      </div>
      <div class="b-rib" id="rib">TYLKO<b>14 – 20 GRUDNIA</b></div>
      <div class="b-ask" id="ask">Na słodko czy na wytrawnie?</div>
      <div class="b-adr" id="adr">PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
      <div class="b-leg" id="leg">Promocja obowiązuje od 14 do 20 grudnia 2026 lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni przed obniżką</div>
    </div>
  </div>
  <div id="frost"></div>
</div>
<script>
const T=${JSON.stringify(T)}, SHOTS=${JSON.stringify(SHOTS)}, PRODUCTS=${JSON.stringify(PRODUCTS)}, FLAKES=${JSON.stringify(FLAKES)};
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a===undefined?0:a,Math.min(b===undefined?1:b,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
const back=x=>{x=clamp(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const snow=$('snow');
FLAKES.forEach(()=>snow.appendChild(document.createElement('i')));
const show=(el,on)=>{el.style.display=on?'block':'none'};

window.renderAt=function(t){
  const onBoard=t>=T.board;
  // --- ujęcia: zwykłe cięcia, powolny najazd tam, gdzie ma powód ---
  SHOTS.forEach(s=>{
    const el=$(s.id), on=!onBoard&&t>=s.a&&t<s.b;
    show(el,on); if(!on)return;
    const tt=s.stop?Math.min(t,s.stop):t;
    const z=s.z0+(s.z1-s.z0)*clamp((tt-s.a)/(s.b-s.a));
    el.style.transformOrigin=s.ox+'% '+s.oy+'%';
    el.style.transform='scale('+z.toFixed(5)+')';
  });
  // --- śnieg za szybą: tylko w hooku, tylko w części okna ---
  const snowOn=t<T.warm; show(snow,snowOn);
  if(snowOn) FLAKES.forEach((f,i)=>{
    const el=snow.children[i], y=(f.y+f.v*t)%900, x=f.x+Math.sin(t*f.f+f.p)*14;
    el.style.left=x.toFixed(1)+'px'; el.style.top=y.toFixed(1)+'px'; el.style.width=el.style.height=f.s.toFixed(1)+'px';
    el.style.opacity=(f.o*clamp((860-y)/200)).toFixed(3);
    el.style.filter=f.s>9?'blur(1.6px)':'none';
  });
  show($('scrim'),!onBoard);
  $('scrim').style.opacity=t<T.warm?0.62:1;

  // --- hook 1: gotowy w klatce zero, potem tylko lekko "oddycha" razem z najazdem ---
  const h1=$('h1'); show(h1,t<T.warm);
  if(t<T.warm) h1.style.transform='scale('+(1+0.035*t/T.warm).toFixed(4)+')';
  // --- hook 2: trzy uderzenia ---
  const h2=$('h2'), h2on=t>=T.warm&&t<T.p1; show(h2,h2on);
  if(h2on){
    const L=t-T.warm, at=[0,0.24,0.62];
    h2.querySelectorAll('[data-l]').forEach((n,i)=>{
      const p=clamp((L-at[i])/0.24);
      n.style.opacity=i===0?1:ease(p).toFixed(3);
      n.style.transform=i===1?'scale('+(0.86+0.14*back(p)).toFixed(4)+')':'translateY('+((1-ease(p))*(i===0?0:26)).toFixed(1)+'px)';
    });
  }
  // --- produkty ---
  PRODUCTS.forEach((p,i)=>{
    const on=!onBoard&&t>=p.t&&t<p.end, el=$('p'+i), b=$('b'+i);
    show(el,on); show(b,on&&t>=p.drop); if(!on)return;
    const L=t-p.t;
    el.querySelector('.sub').style.opacity=ease((L-0.3)/0.3).toFixed(3);
    if(t<p.drop)return;
    const D=Math.min(t,T.frost)-p.drop;                    // przy szronie wszystko staje
    const dropY=-760*(1-back(D/0.5));
    const ang=3.4*Math.exp(-D*2.4)*Math.sin(D*7.5);
    b.style.transform='rotate('+ang.toFixed(3)+'deg) translateY('+dropY.toFixed(1)+'px)';
    b.querySelector('.old i').style.transform='scaleX('+ease((D-0.5)/0.16).toFixed(3)+')';
    const q=clamp((D-0.62)/0.3), now=b.querySelector('.now');
    now.style.opacity=clamp(q*3).toFixed(3);
    now.style.transform='scale('+(0.5+0.5*back(q)).toFixed(4)+')';
  });
  // --- szron z okna zabiela ekran (zatrzymanie przed momentem głównym), potem odsłania planszę ---
  const fr=$('frost');
  if(t>=T.frost&&t<T.board){
    const p=clamp((t-T.frost)/(T.board-T.frost-0.08));
    const inner=(118*(1-ease(p))-18).toFixed(1), outer=(118*(1-ease(p))+34).toFixed(1);
    fr.style.display='block'; fr.style.opacity=1;
    fr.style.background='radial-gradient(ellipse 72% 62% at 50% 52%, rgba(244,249,251,0) '+inner+'%, rgba(244,249,251,1) '+outer+'%)';
  } else if(onBoard&&t<T.board+0.4){
    fr.style.display='block'; fr.style.background='rgb(244,249,251)'; fr.style.opacity=(1-ease((t-T.board)/0.4)).toFixed(3);
  } else fr.style.display='none';
  // --- plansza końcowa ---
  const bd=$('board'); show(bd,onBoard);
  if(onBoard){
    const L=t-T.board;
    $('bwrap').style.transform='translateY('+((1-ease(L/0.5))*30).toFixed(1)+'px)';
    bd.querySelectorAll('[data-tag]').forEach((n,i)=>{
      const q=clamp((L-0.42-i*0.12)/0.3);
      n.style.opacity=clamp(q*3).toFixed(3); n.style.transform='scale('+(0.4+0.6*back(q)).toFixed(4)+')';
    });
    $('rib').style.transform='scaleX('+ease((L-0.8)/0.28).toFixed(4)+')';
    const fa=ease((L-0.95)/0.35).toFixed(3); $('adr').style.opacity=fa; $('leg').style.opacity=fa;
    const a=ease((t-T.ask)/0.4), ask=$('ask');
    ask.style.opacity=a.toFixed(3); ask.style.transform='translateY('+((1-a)*24).toFixed(1)+'px)';
  }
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
    await Promise.all(specs.map(f => document.fonts.load(f, 'Świąteczne żź 4,20')));
    await document.fonts.ready;
    const missing = specs.filter(f => !document.fonts.check(f));
    if (missing.length) throw new Error('Brak fontów: ' + missing.join(', '));
    await Promise.all([...document.images].map(i => i.decode()));
  });

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    const times = process.env.PREVIEW_T ? process.env.PREVIEW_T.split(',').map(Number)
      : [0.0, 0.8, 1.6, 2.4, 3.2, 3.6, 4.0, 4.4, 5.0, 6.0, 6.5, 7.2, 8.4, 9.5, 10.4, 11.5, 12.8, 13.1, 13.3, 13.6, 14.2, 15.0, 16.5];
    for (const t of times) {
      await page.evaluate(t => renderAt(t), t);
      await page.screenshot({ path: path.join(FRAMES, `preview_${t.toFixed(2).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }

  await page.evaluate(t => renderAt(t), DURATION - 0.5);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_ZIMA_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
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
    path.join(OUT, 'ROLKA_ZIMA_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
