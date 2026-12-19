// Rolka "Jak kończysz ten rok?" – St Klemens, promocja 21.12–31.12.2026
//   Croissant z mascarpone i owocami 14,00 zł (16,00 zł*) · Latte Pumpkin Spice 16,00 zł (19,50 zł*) · Sałatka grecka 12,00 zł (15,00 zł*)
// Zrobiona według Szkoły filmowej (01_Zasady_montazu.md + marki/st_klemens.md), plan zaakceptowany 19.12.2026:
//   - klatka zero = gotowa kompozycja (croissanty na desce, w tle choinka, hook "Jak kończysz ten ROK?"), bez logo i czerni,
//   - trzy odpowiedzi = trzy produkty na pełnym ekranie: na SŁODKO (szybkie cięcia coraz bliżej), na CIEPŁO (spokojnie),
//     na LEKKO (pokrywki -> otwarte miseczki -> zbliżenie); cena zawsze na bombce jak na plakatach,
//   - zwykłe cięcia, bez błysków; jedno przejście z kadru (bombka z ceną rośnie i wypełnia ekran) przed momentem głównym,
//   - jeden moment główny: plansza z trzema bombkami-cenami (okładka).
// Kadry 9:16: python scripts/compose_rolka_21_31.py  →  06_ROLKA_INSTAGRAM/kadry/
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/promocja_21_31_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_koniec_roku.js" [frames_dir]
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
const DURATION = 18.5;

// oś czasu (sekundy)
const T = { hook: 0, p1: 1.7, p2: 5.3, p3: 8.5, grow: 12.3, board: 12.9, ask: 15.0 };

// ujęcia: a–b czas, z0→z1 skala (najazd), ox/oy punkt, do którego najeżdżamy (% kadru), stop = sekunda zatrzymania ruchu
const SHOTS = [
  { id: 's1_hook', a: T.hook, b: T.p1, z0: 1.00, z1: 1.13, ox: 44, oy: 60 },            // od choinki w tle na deskę
  { id: 's2_a', a: T.p1,        b: T.p1 + 0.35, z0: 1.04, z1: 1.04, ox: 48, oy: 58 },   // trzy ujęcia coraz bliżej po 0,35 s
  { id: 's2_b', a: T.p1 + 0.35, b: T.p1 + 0.70, z0: 1.04, z1: 1.04, ox: 48, oy: 58 },
  { id: 's2_c', a: T.p1 + 0.70, b: T.p1 + 1.05, z0: 1.04, z1: 1.04, ox: 48, oy: 58 },
  { id: 's2_d', a: T.p1 + 1.05, b: T.p2,   z0: 1.00, z1: 1.07, ox: 46, oy: 62 },        // zbliżenie na krem i owoce
  { id: 's3_a', a: T.p2,        b: T.p2 + 1.8, z0: 1.00, z1: 1.04, ox: 40, oy: 42 },    // bita śmietana z kruszonką
  { id: 's3_b', a: T.p2 + 1.8,  b: T.p3,   z0: 1.00, z1: 1.05, ox: 34, oy: 56 },        // cała szklanka przy oknie
  { id: 's4_a', a: T.p3,        b: T.p3 + 0.5, z0: 1.03, z1: 1.03, ox: 50, oy: 55 },    // pod pokrywkami
  { id: 's4_b', a: T.p3 + 0.5,  b: T.p3 + 1.0, z0: 1.03, z1: 1.03, ox: 50, oy: 55 },    // otwarte
  { id: 's4_c', a: T.p3 + 1.0,  b: T.board, z0: 1.00, z1: 1.08, ox: 46, oy: 62, stop: T.grow },  // zbliżenie, potem stop
];

// produkty: odpowiedź (wyróżnione słowo), nazwa, ceny, kiedy spada bombka z ceną
const PRODUCTS = [
  { t: T.p1, end: T.p2,    big: 'słodko', name: 'Croissant z mascarpone<br>i owocami', hand: '',                         old: '16,00', now: '14,00', size: 84, drop: T.p1 + 1.3 },
  { t: T.p2, end: T.p3,    big: 'ciepło', name: 'Latte Pumpkin Spice',                hand: '',                         old: '19,50', now: '16,00', size: 84, drop: T.p2 + 0.5 },
  { t: T.p3, end: T.board, big: 'lekko',  name: 'Sałatka grecka',                     hand: 'po świętach jak znalazł',  old: '15,00', now: '12,00', size: 84, drop: T.p3 + 1.3 },
];

const jpg = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64');
const IMG = {};
for (const s of SHOTS) IMG[s.id] = jpg(path.join(KADRY, s.id + '.jpg'));
const CARD = { croissant: jpg(path.join(PHOTOS, 'croissant_pion.jpg')), latte: jpg(path.join(PHOTOS, 'latte_pion.jpg')), salatka: jpg(path.join(PHOTOS, 'salatka_pion.jpg')) };
const FIR_L = fs.readFileSync(path.join(KADRY, 'orn_L.svg'), 'utf8');
const FIR_R = fs.readFileSync(path.join(KADRY, 'orn_R.svg'), 'utf8');

const C = { pine: '#0F3326', deep: '#08201A', gold: '#D9B25F', gold2: '#F1D99A', berry: '#8E1F33', cream: '#FBF3E4' };
const FONTS = "@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700;1,800&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');";

function rnd(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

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
#scrim{position:absolute;left:0;top:0;width:1080px;height:980px;
  background:linear-gradient(to bottom, rgba(6,26,20,.90) 0%, rgba(6,26,20,.74) 30%, rgba(6,26,20,.34) 62%, rgba(6,26,20,0) 100%)}

/* hook */
.hook{position:absolute;left:0;width:1080px;text-align:center;display:none}
#h1{top:292px}
#h1 .s{font-size:58px;font-weight:700;letter-spacing:5px;text-transform:uppercase;color:${C.cream};text-shadow:0 3px 18px rgba(0,0,0,.55)}
#h1 .b{font-family:'Playfair Display',serif;font-weight:900;font-size:262px;line-height:.98;letter-spacing:10px;color:${C.gold2};
  text-shadow:0 6px 34px rgba(0,0,0,.5)}

/* produkt: odpowiedź + nazwa po lewej, bombka z ceną po prawej */
.prod{position:absolute;left:72px;top:290px;width:560px;display:none}
.prod .na{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:66px;line-height:1.0;color:${C.cream};text-shadow:0 4px 22px rgba(0,0,0,.5)}
.prod .big{font-family:'Playfair Display',serif;font-weight:900;font-size:118px;line-height:1.04;text-transform:uppercase;letter-spacing:2px;color:${C.gold2};text-shadow:0 4px 24px rgba(0,0,0,.5)}
.prod .name{margin-top:16px;font-family:'Playfair Display',serif;font-weight:700;font-size:45px;line-height:1.16;color:${C.cream};text-shadow:0 3px 16px rgba(0,0,0,.6);
  padding-left:22px;border-left:4px solid ${C.gold}}
.prod .hand{margin-top:16px;font-family:'Great Vibes',cursive;font-size:76px;line-height:1.1;color:#FFF6DC;white-space:nowrap;
  text-shadow:0 2px 5px rgba(0,0,0,.8), 0 4px 22px rgba(0,0,0,.75), 0 0 46px rgba(0,0,0,.55)}
.bauble{position:absolute;left:800px;top:0;width:0;height:0;display:none;transform-origin:0 -260px}
.bauble .str{position:absolute;left:-2px;top:-300px;width:4px;height:712px;background:linear-gradient(90deg,#B98F3C,#F1D99A,#B98F3C)}
.bauble .cap{position:absolute;left:-29px;top:408px;width:58px;height:36px;border-radius:9px 9px 4px 4px;
  background:linear-gradient(90deg,#8A6420 0%,#FFF0BF 32%,#E9C46F 58%,#8A6420 100%);box-shadow:0 3px 8px rgba(0,0,0,.35)}
.bauble .ball{position:absolute;left:-168px;top:436px;width:336px;height:336px;border-radius:50%;border:5px solid ${C.gold2};
  background:radial-gradient(circle at 29% 23%, rgba(255,255,255,.42) 0%, rgba(255,255,255,0) 24%), radial-gradient(circle closest-side, rgba(241,217,154,0) 93.4%, rgba(241,217,154,.62) 94.4%, rgba(241,217,154,.62) 95.8%, rgba(241,217,154,0) 96.8%), radial-gradient(circle at 35% 30%, #C23A52 0%, #8E1F33 45%, #5E1020 100%);
  box-shadow:0 22px 48px rgba(0,0,0,.5), inset 0 -16px 32px rgba(0,0,0,.22);
  display:flex;flex-direction:column;align-items:center;justify-content:center}
.bauble .old{position:relative;font-size:40px;font-weight:700;color:rgba(251,243,228,.92);margin-top:6px}
.bauble .old i{position:absolute;left:-6px;right:-6px;top:52%;height:4px;border-radius:2px;background:${C.cream};transform-origin:0 50%}
.bauble .now{font-family:'Playfair Display',serif;font-weight:900;color:#fff;line-height:1.05;white-space:nowrap;text-shadow:0 3px 12px rgba(0,0,0,.35)}
.bauble .now span{font-family:'Plus Jakarta Sans',sans-serif;font-size:36px;font-weight:800;margin-left:6px}

/* przejście: bombka z ceną rośnie i wypełnia ekran */
#fill{position:absolute;left:632px;top:436px;width:336px;height:336px;border-radius:50%;display:none;
  background:radial-gradient(circle at 35% 30%, #C23A52 0%, #8E1F33 45%, #5E1020 100%)}

/* plansza końcowa = moment główny i okładka */
#board{position:absolute;inset:0;display:none;background:radial-gradient(ellipse 85% 60% at 50% 44%, #22604A 0%, #0F3326 52%, #071B15 100%)}
#board .dot{position:absolute;border-radius:50%;background:#fff}
#board .spark{position:absolute}
#board .fir{position:absolute;left:0;top:0;width:1080px;height:330px}
#board .fir svg{overflow:visible}
#board .fir svg{position:absolute;left:0;top:0}
#bwrap{position:absolute;inset:0}
.b-logo{position:absolute;left:0;top:262px;width:1080px;text-align:center;font-family:'Playfair Display',serif;font-weight:700;font-size:80px;letter-spacing:4px;color:${C.cream};line-height:1}
.b-sub{position:absolute;left:0;top:352px;width:1080px;text-align:center;font-size:24px;font-weight:800;letter-spacing:7px;color:${C.gold};text-transform:uppercase}
.b-script{position:absolute;left:0;top:392px;width:1080px;text-align:center;font-family:'Great Vibes',cursive;font-size:74px;color:${C.gold2};line-height:1.2;text-shadow:0 2px 12px rgba(0,0,0,.35)}
.cards{position:absolute;left:96px;top:494px;width:888px;display:flex;gap:15px}
.card{position:relative;width:286px;height:700px}
.c-name{height:76px;font-family:'Playfair Display',serif;font-weight:700;font-size:29px;line-height:1.12;text-align:center;color:${C.cream};white-space:nowrap;
  display:flex;align-items:center;justify-content:center}
.c-img{position:absolute;left:5px;top:86px;width:276px;height:540px;border-radius:138px 138px 18px 18px;overflow:hidden;
  box-shadow:0 14px 34px rgba(0,0,0,.4), 0 0 0 2.5px ${C.gold}, 0 0 0 7px rgba(217,178,95,0), 0 0 0 8.2px rgba(217,178,95,.5)}
.c-img img{width:100%;height:100%;object-fit:cover;display:block}
.c-tag{position:absolute;left:55px;top:520px;width:176px;height:176px;border-radius:50%;border:3.5px solid ${C.gold2};
  background:radial-gradient(circle at 29% 23%, rgba(255,255,255,.42) 0%, rgba(255,255,255,0) 24%), radial-gradient(circle closest-side, rgba(241,217,154,0) 93.4%, rgba(241,217,154,.62) 94.4%, rgba(241,217,154,.62) 95.8%, rgba(241,217,154,0) 96.8%), radial-gradient(circle at 35% 30%, #C23A52 0%, #8E1F33 45%, #5E1020 100%);box-shadow:0 14px 30px rgba(0,0,0,.5), inset 0 -10px 22px rgba(0,0,0,.22);
  display:flex;flex-direction:column;align-items:center;justify-content:center}
.c-tag::before{content:'';position:absolute;left:50%;top:-19px;width:32px;height:18px;transform:translateX(-50%);border-radius:5px 5px 2px 2px;
  background:linear-gradient(90deg,#8A6420 0%,#FFF0BF 32%,#E9C46F 58%,#8A6420 100%);box-shadow:0 2px 5px rgba(0,0,0,.35)}
.c-old{font-size:23px;font-weight:700;color:rgba(251,243,228,.92);text-decoration:line-through;text-decoration-thickness:2.5px}
.c-now{font-family:'Playfair Display',serif;font-weight:900;font-size:50px;line-height:1.05;color:#fff;white-space:nowrap}
.c-now span{font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;font-weight:800;margin-left:3px}
.b-rib{position:absolute;left:150px;top:1214px;width:780px;height:66px;background:linear-gradient(180deg,#F8E7B0 0%,#DDB862 52%,#B98F3C 100%);
  clip-path:polygon(0 0,100% 0,calc(100% - 22px) 50%,100% 100%,0 100%,22px 50%);
  display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;letter-spacing:3px;color:#0B2A20;white-space:nowrap}
.b-rib b{font-weight:800;font-size:32px;margin-left:14px;letter-spacing:2.5px}
.b-ask{position:absolute;left:0;top:1306px;width:1080px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:62px;color:${C.gold2};text-shadow:0 3px 16px rgba(0,0,0,.4)}
.b-adr{position:absolute;left:0;top:1410px;width:1080px;text-align:center;font-size:27px;font-weight:800;letter-spacing:2.5px;color:${C.cream}}
.b-leg{position:absolute;left:0;top:1500px;width:1080px;text-align:center;font-size:22px;font-weight:600;line-height:1.4;color:rgba(251,243,228,.82)}
</style></head><body><div id="stage">
  ${SHOTS.map(s => `<img class="shot" id="${s.id}" src="${IMG[s.id]}">`).join('\n  ')}
  <div id="scrim"></div>

  <div class="hook" id="h1"><div class="s">Jak kończysz ten</div><div class="b">ROK?</div></div>

  ${PRODUCTS.map((p, i) => `<div class="prod" id="p${i}"><div class="na">Na</div><div class="big">${p.big}</div><div class="name">${p.name}</div>${p.hand ? `<div class="hand">${p.hand}</div>` : ''}</div>
  <div class="bauble" id="b${i}"><div class="str"></div><div class="cap"></div><div class="ball">
    <div class="old">${p.old} zł*<i></i></div><div class="now" style="font-size:${p.size}px">${p.now}<span>zł</span></div></div></div>`).join('\n  ')}

  <div id="board">
    ${BOARD_DECOR}
    <div class="fir">${FIR_L}${FIR_R}</div>
    <div id="bwrap">
      <div class="b-logo">St Klemens</div>
      <div class="b-sub">Cukiernia &amp; Kawiarnia</div>
      <div class="b-script">Świąteczne smaki do końca roku</div>
      <div class="cards">
        ${card('croissant', 'Croissant<br>z mascarpone', '16,00', '14,00')}
        ${card('latte', 'Latte<br>Pumpkin Spice', '19,50', '16,00')}
        ${card('salatka', 'Sałatka<br>grecka', '15,00', '12,00')}
      </div>
      <div class="b-rib" id="rib">DO KOŃCA ROKU<b>21 – 31 GRUDNIA</b></div>
      <div class="b-ask" id="ask">Słodko, ciepło czy lekko?</div>
      <div class="b-adr" id="adr">PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
      <div class="b-leg" id="leg">Promocja obowiązuje od 21 do 31 grudnia 2026 lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni przed obniżką</div>
    </div>
  </div>
  <div id="fill"></div>
</div>
<script>
const T=${JSON.stringify(T)}, SHOTS=${JSON.stringify(SHOTS)}, PRODUCTS=${JSON.stringify(PRODUCTS)};
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a===undefined?0:a,Math.min(b===undefined?1:b,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
const back=x=>{x=clamp(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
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
  show($('scrim'),!onBoard);
  $('scrim').style.opacity=t<T.p1?0.72:1;

  // --- hook: gotowy w klatce zero, potem tylko lekko "oddycha" razem z najazdem ---
  const h1=$('h1'); show(h1,t<T.p1);
  if(t<T.p1) h1.style.transform='scale('+(1+0.04*t/T.p1).toFixed(4)+')';
  // --- produkty ---
  PRODUCTS.forEach((p,i)=>{
    const on=!onBoard&&t>=p.t&&t<p.end, el=$('p'+i), b=$('b'+i);
    show(el,on); show(b,on&&t>=p.drop); if(!on)return;
    const L=t-p.t, hand=el.querySelector('.hand');
    if(hand){ const q=ease((L-2.5)/0.45); hand.style.opacity=q.toFixed(3); hand.style.transform='translateX('+((1-q)*-18).toFixed(1)+'px)'; }
    if(t<p.drop)return;
    const D=Math.min(t,T.grow)-p.drop;                     // przed przejściem wszystko staje
    const dropY=-760*(1-back(D/0.5));
    const ang=3.4*Math.exp(-D*2.4)*Math.sin(D*7.5);
    b.style.transform='rotate('+ang.toFixed(3)+'deg) translateY('+dropY.toFixed(1)+'px)';
    b.querySelector('.old i').style.transform='scaleX('+ease((D-0.5)/0.16).toFixed(3)+')';
    const q=clamp((D-0.62)/0.3), now=b.querySelector('.now');
    now.style.opacity=clamp(q*3).toFixed(3);
    now.style.transform='scale('+(0.5+0.5*back(q)).toFixed(4)+')';
  });
  // --- przejście z kadru: bombka z ceną rośnie i wypełnia ekran (zatrzymanie przed momentem głównym), potem odsłania planszę ---
  const fl=$('fill');
  if(t>=T.grow&&t<T.board){
    const p=clamp((t-T.grow)/(T.board-T.grow-0.06));
    fl.style.display='block'; fl.style.opacity=clamp(p/0.16).toFixed(3);
    fl.style.transform='scale('+(1+11*Math.pow(clamp((p-0.12)/0.88),2.4)).toFixed(4)+')';
  } else if(onBoard&&t<T.board+0.4){
    fl.style.display='block'; fl.style.transform='scale(12)'; fl.style.opacity=(1-ease((t-T.board)/0.4)).toFixed(3);
  } else fl.style.display='none';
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
    await Promise.all(specs.map(f => document.fonts.load(f, 'Świąteczne końca słodko ciepło żź 14,00')));
    await document.fonts.ready;
    const missing = specs.filter(f => !document.fonts.check(f));
    if (missing.length) throw new Error('Brak fontów: ' + missing.join(', '));
    await Promise.all([...document.images].map(i => i.decode()));
  });

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    const times = process.env.PREVIEW_T ? process.env.PREVIEW_T.split(',').map(Number)
      : [0.0, 0.8, 1.6, 1.8, 2.2, 2.5, 2.9, 3.4, 4.2, 5.2, 5.4, 6.2, 7.0, 7.3, 8.4, 8.6, 9.1, 9.6, 10.4, 11.2, 12.2, 12.5, 12.7, 12.85, 13.0, 13.4, 14.2, 15.4, 18.0];
    for (const t of times) {
      await page.evaluate(t => renderAt(t), t);
      await page.screenshot({ path: path.join(FRAMES, `preview_${t.toFixed(2).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }

  await page.evaluate(t => renderAt(t), DURATION - 0.5);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_KONIEC_ROKU_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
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
    path.join(OUT, 'ROLKA_KONIEC_ROKU_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
