// Rolka "Otwórz grudzień" – St Klemens, promocja 30.11–06.12.2026 (start grudnia, Mikołajki 6.12)
// Koncept: kalendarz adwentowy. Plan: jedno okienko dziennie. Wykonanie: wszystkie naraz.
// "Spokojnie. Mamy 3 większe okienka w niższych cenach" → każde okienko otwiera się na produkt.
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/promocja_30_listopada_06_grudnia_2026/06_ROLKA_INSTAGRAM/render_otworz_grudzien.js" [frames_dir]
// ONLY_PREVIEW=1 → tylko okładka + kilka klatek podglądu do frames_dir.
// FFMPEG=<ścieżka do ffmpeg> (np. z imageio_ffmpeg), PW_CHANNEL=chrome (domyślnie).
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const OUT = __dirname;
const PHOTOS = path.join(OUT, '..', '00_ZDJECIA_PRODUKTOW');
const FRAMES = process.argv[2] || path.join(OUT, '_frames');
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const FPS = 30;
const DURATION = 17.6;

const b64 = f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(PHOTOS, f)).toString('base64');
const IMG = { bite: b64('bite.jpg'), granola: b64('granola.jpg'), chmurka: b64('chmurka.jpg') };

const LEGAL = 'Promocja obowiązuje od 30 listopada do 6 grudnia 2026 lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni (przed obniżką)';

const FONTS = `@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700;1,800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');`;

const PIN = (c = '#D9A84E', s = 34) => `<svg class="pin" width="${s}" height="${s}" viewBox="0 0 24 24"><path fill="${c}" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>`;
// ikona okienka (dwuskrzydłowe drzwiczki)
const DOOR = (c = '#F2D08A', s = 34) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" style="display:block"><rect x="3.5" y="2.5" width="17" height="19" rx="2.6" fill="none" stroke="${c}" stroke-width="2"/><path d="M12 2.5v19" stroke="${c}" stroke-width="1.6"/><circle cx="9.5" cy="12" r="1.15" fill="${c}"/><circle cx="14.5" cy="12" r="1.15" fill="${c}"/></svg>`;
const SPARKLE = (c = '#D9A84E', s = 30) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" style="display:block"><path d="M12 0c.9 6.6 4.5 10.2 12 12-7.5 1.8-11.1 5.4-12 12-.9-6.6-4.5-10.2-12-12 7.5-1.8 11.1-5.4 12-12z" fill="${c}"/></svg>`;
// czapka Mikołaja (scena z chmurką)
const HAT = (s = 150) => `<svg viewBox="0 0 130 112" width="${s}" height="${s * 112 / 130}" style="display:block;filter:drop-shadow(0 10px 16px rgba(0,0,0,.45))">
  <path d="M16 84C18 44 48 8 86 12c20 3 30 22 27 46-7-13-17-18-27-13 11 12 15 26 15 39z" fill="#C8232F"/>
  <path d="M30 60C36 40 54 22 78 18" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="5" stroke-linecap="round"/>
  <rect x="6" y="76" width="104" height="27" rx="13.5" fill="#FFF7EA"/>
  <circle cx="113" cy="62" r="13" fill="#FFF7EA"/></svg>`;

function rnd(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

// śnieg – pada przez całą rolkę (za scenami)
function snow(n, seed = 7) {
  const r = rnd(seed); let out = '';
  for (let i = 0; i < n; i++) {
    const sz = 4 + r() * 9, o = 0.25 + r() * 0.55;
    out += `<i class="flake" data-x="${(50 + r() * 980).toFixed(0)}" data-y="${(r() * 2040).toFixed(0)}" data-v="${(55 + r() * 110).toFixed(0)}" data-a="${(8 + r() * 26).toFixed(0)}" data-ph="${(r() * 6.28).toFixed(2)}" data-o="${o.toFixed(2)}" style="width:${sz.toFixed(1)}px;height:${sz.toFixed(1)}px"></i>`;
  }
  return out;
}

// mały kalendarz adwentowy w hooku: 24 okienka w losowej kolejności (jak w prawdziwym)
function calendar(seed = 5) {
  const r = rnd(seed);
  const nums = Array.from({ length: 24 }, (_, i) => i + 1);
  for (let i = 23; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [nums[i], nums[j]] = [nums[j], nums[i]]; }
  const pal = [['#7A1E2C', '#FFF3E3'], ['#D9A84E', '#4A0F1A'], ['#2F5241', '#F2D08A'], ['#5B3A24', '#FFF3E3']];
  return nums.map((n, i) => {
    const [bg, fg] = pal[(i + Math.floor(i / 4)) % 4];
    const crumbs = Array.from({ length: 4 }, () => `<i class="crumb" style="left:${(18 + r() * 64).toFixed(0)}%;top:${(22 + r() * 56).toFixed(0)}%;width:${(5 + r() * 6).toFixed(0)}px;height:${(4 + r() * 5).toFixed(0)}px;transform:rotate(${(r() * 90).toFixed(0)}deg)"></i>`).join('');
    return `<div class="cell"><div class="hole"><i class="mold"></i>${crumbs}</div><div class="hd" data-n="${n}" data-dir="${(r() * 2 - 1).toFixed(2)}" style="background:linear-gradient(160deg,${bg},${bg} 60%,rgba(0,0,0,.18) 140%),${bg};color:${fg}">${n}</div></div>`;
  }).join('');
}

const CSS = `
${FONTS}
*{margin:0;padding:0;box-sizing:border-box}
:root{--bordo:#4A0F1A;--bordo2:#7A1E2C;--gold:#D9A84E;--gold2:#F2D08A;--cream:#F7F1E6}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Plus Jakarta Sans',sans-serif;color:var(--cream);
  background:radial-gradient(ellipse at 50% 38%,#7C2030 0%,#551422 45%,#2B080F 100%)}
.frame{position:absolute;inset:34px;border:3px solid var(--gold);pointer-events:none;z-index:50}
.frame:after{content:'';position:absolute;inset:9px;border:1px solid rgba(217,168,78,.7)}
.flake{position:absolute;left:0;top:0;z-index:1;border-radius:50%;background:#FFF7EA;box-shadow:0 0 8px rgba(255,247,234,.7)}
.serif{font-family:'Playfair Display',serif}
.gold{color:var(--gold2)}
.scene{position:absolute;inset:0;z-index:5}
.abs{position:absolute}
.c{left:0;right:0;text-align:center}
.pill{display:inline-flex;align-items:center;gap:14px;border:2px solid var(--gold);color:var(--gold2);border-radius:999px;font-weight:800;letter-spacing:5px}
.tag{background:linear-gradient(160deg,#F9E2A8 0%,#E6BC62 55%,#CB9838 100%);border:4px solid #FFF3E3;border-radius:26px;color:#3A0A13;text-align:center;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.tag .old{position:relative;display:inline-block;font-weight:800;opacity:.9}
.tag .strike{position:absolute;left:-6px;top:52%;height:5px;background:#8E1A28;border-radius:3px}
.tag .new{font-family:'Playfair Display',serif;font-weight:900;line-height:1;white-space:nowrap}
.tag .new small{font-size:.42em;margin-left:6px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800}
.pname{font-size:78px;font-weight:800;white-space:nowrap}
.joke{font-size:46px;font-weight:800;line-height:1.38;padding:0 70px}
.joke em{font-style:normal;color:var(--gold2);font-weight:600;font-size:39px}
/* hook: kalendarz adwentowy */
.cal{position:absolute;left:160px;top:440px;width:760px;height:800px;border-radius:30px;background:linear-gradient(170deg,#F7EEDD,#EBDCC0);border:5px solid var(--gold);box-shadow:0 30px 70px rgba(0,0,0,.55);padding:22px 28px 28px}
.calhead{display:flex;justify-content:space-between;align-items:center;height:70px;margin-bottom:16px}
.calhead b{font-family:'Playfair Display',serif;font-weight:900;font-size:50px;color:#6B1626;letter-spacing:1px}
.count{display:inline-block;background:#6B1626;color:#FFF3E3;font-weight:800;font-size:30px;letter-spacing:2px;padding:10px 22px;border-radius:999px;white-space:nowrap}
.count i{font-style:normal;color:var(--gold2);display:inline-block;min-width:92px;text-align:right}
.grid{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:1fr;gap:14px;height:calc(100% - 86px)}
.cell{position:relative}
.hole{position:absolute;inset:0;border-radius:12px;background:#DCC9A6;box-shadow:inset 0 7px 12px rgba(74,40,20,.5),inset 0 -2px 0 rgba(255,255,255,.5);overflow:hidden}
.mold{position:absolute;left:50%;top:50%;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;border:3px dashed rgba(107,66,38,.35)}
.crumb{position:absolute;background:#5B3A24;border-radius:40%}
.hd{position:absolute;inset:0;z-index:3;border-radius:12px;display:flex;align-items:center;justify-content:center;font-family:'Playfair Display',serif;font-weight:900;font-size:52px;box-shadow:0 4px 8px rgba(74,40,20,.35),inset 0 0 0 3px rgba(255,255,255,.22)}
/* duże okienko z produktem */
.stage{perspective:4000px}
.card{position:absolute;inset:0;border-radius:44px;overflow:hidden;border:7px solid var(--gold);box-shadow:0 30px 70px rgba(0,0,0,.55);background:#2B080F}
.card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.card .shade{position:absolute;inset:0;box-shadow:inset 0 0 160px 60px rgba(20,4,8,.85)}
.leaf{position:absolute;top:7px;width:383px;height:766px;transform-style:preserve-3d}
.leaf.L{left:7px;transform-origin:left center}
.leaf.R{left:390px;transform-origin:right center}
.face{position:absolute;inset:0;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.leaf.L .face{border-radius:37px 0 0 37px}
.leaf.R .face{border-radius:0 37px 37px 0}
.face.back{transform:rotateY(180deg);background:linear-gradient(90deg,#CDB68E,#E3D2B0);box-shadow:inset 0 0 0 3px rgba(169,119,43,.45)}
.dface{position:absolute;top:0;width:766px;height:766px;background:linear-gradient(165deg,#FBF4E6 0%,#EFE1C6 100%)}
.leaf.R .dface{left:-383px}
.dface:before{content:'';position:absolute;inset:26px;border:4px dashed var(--gold);border-radius:22px}
.dface .num{position:absolute;left:0;right:0;top:118px;text-align:center;font-family:'Playfair Display',serif;font-weight:900;font-size:430px;line-height:1;color:#6B1626}
.dface .lab{position:absolute;left:0;right:0;text-align:center;font-weight:800;letter-spacing:10px;color:#A9772B}
.dface .seam{position:absolute;left:381px;top:0;bottom:0;width:4px;background:rgba(107,66,38,.45)}
.dface .knob{position:absolute;top:366px;width:34px;height:34px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F9E2A8,#C08E2E);box-shadow:0 4px 8px rgba(0,0,0,.35)}
.dface .sp{position:absolute}
.spark{position:absolute;width:14px;height:14px;border-radius:50%;background:#FFE7A8;box-shadow:0 0 16px 4px rgba(242,208,138,.9);opacity:0}
.ptag{position:absolute;right:-40px;bottom:-70px;padding:18px 34px 22px;transform:rotate(4deg);z-index:6}
.plus{position:absolute;left:-34px;top:26px;z-index:6;background:linear-gradient(160deg,#F9E2A8,#D9A84E);color:#3A0A13;font-weight:800;letter-spacing:3px;font-size:34px;padding:10px 26px 10px 22px;border-radius:999px;border:3px solid #FFF3E3;box-shadow:0 12px 30px rgba(0,0,0,.45);transform:rotate(-6deg);white-space:nowrap}
.hat{position:absolute;right:-46px;top:-48px;z-index:6;transform:rotate(14deg)}
/* mini okienka w scenie "Spokojnie." */
.mini{position:relative;display:inline-block;width:190px;height:230px;border-radius:22px;border:5px solid var(--gold);background:linear-gradient(165deg,#FBF4E6,#EFE1C6);box-shadow:0 18px 40px rgba(0,0,0,.5);font-family:'Playfair Display',serif;font-weight:900;font-size:150px;line-height:215px;color:#6B1626;text-align:center}
.mini:before{content:'';position:absolute;inset:10px;border:3px dashed var(--gold);border-radius:12px}
.mini:after{content:'';position:absolute;left:50%;top:0;bottom:0;width:3px;margin-left:-1.5px;background:rgba(107,66,38,.35)}
`;

const SPARKS = n => Array.from({ length: n }, (_, i) => `<i class="spark" data-a="${(i / n * 6.283 + 0.3).toFixed(2)}"></i>`).join('');

const PRODUCTS = [
  { s: 4.6, e: 7.8, nr: 1, name: 'Mini pączek Bite', sub: 'z nadzieniem owocowym', img: IMG.bite, old: '2,15 zł*', price: '1,70',
    joke: 'Jedno okienko = jeden kęs.<br><em>Nikt nie liczy, ile otworzysz.</em>' },
  { s: 7.8, e: 11.0, nr: 2, name: 'Deser śniadaniowy', sub: 'z granolą', img: IMG.granola, old: '15,00 zł*', price: '12,00',
    joke: 'Deser na śniadanie?<br><em>W grudniu wolno. Taniej o <b class="gold">3 zł</b>.</em>' },
  { s: 11.0, e: 14.2, nr: 3, name: 'Czekoladowa chmurka', sub: 'gorąca czekolada pod czapą bitej śmietany', img: IMG.chmurka, old: '16,00 zł*', price: '13,00', santa: 1,
    joke: 'Czapa śmietany jak broda Mikołaja.<br><em>Pod nią gorąca czekolada. Taniej o <b class="gold">3 zł</b>.</em>' },
];

const doorFace = nr => `<div class="dface">
  <div class="lab" style="top:64px;font-size:30px">OKIENKO</div>
  <div class="num">${nr}</div>
  <div class="lab" style="bottom:62px;font-size:24px;letter-spacing:8px">ST KLEMENS</div>
  <i class="sp" style="left:92px;top:150px">${SPARKLE('#D9A84E', 44)}</i><i class="sp" style="right:92px;top:150px">${SPARKLE('#D9A84E', 44)}</i>
  <i class="sp" style="left:110px;bottom:150px">${SPARKLE('#E6C988', 30)}</i><i class="sp" style="right:110px;bottom:150px">${SPARKLE('#E6C988', 30)}</i>
  <i class="seam"></i><i class="knob" style="left:330px"></i><i class="knob" style="left:402px"></i>
</div>`;

const prodScene = p => `
<section class="scene" data-s="${p.s}" data-e="${p.e}" data-door="1">
  <div class="abs c" style="top:222px" data-in="0.05" data-fx="down"><span class="pill" style="font-size:30px;padding:12px 32px 12px 26px">${DOOR('#F2D08A', 36)}OKIENKO <b style="color:#FFF3E3;letter-spacing:3px">${p.nr}/3</b></span></div>
  <h2 class="abs c serif pname" style="top:306px" data-in="0.15" data-fx="up">${p.name}</h2>
  <div class="abs c serif" style="top:412px;font-size:40px;font-style:italic;font-weight:700;color:var(--gold2)" data-in="0.25" data-fx="up">${p.sub}</div>
  <div class="abs stage" style="top:530px;left:150px;width:780px;height:780px" data-in="0" data-fx="pop">
    <div class="card"><img class="kb" src="${p.img}"><i class="shade"></i></div>
    <div class="leaf L"><div class="face front">${doorFace(p.nr)}</div><div class="face back"></div></div>
    <div class="leaf R"><div class="face front">${doorFace(p.nr)}</div><div class="face back"></div></div>
    <div class="abs" style="left:50%;top:50%">${SPARKS(12)}</div>
    ${p.santa ? `<div class="hat" data-in="1.25" data-fx="pop">${HAT(150)}</div><div class="plus" data-in="1.35" data-fx="pop">MIKOŁAJKI 6.12</div>` : ''}
    <div class="tag ptag" data-in="1.15" data-fx="stamp">
      <div class="old" style="font-size:36px"><span>${p.old}</span><i class="strike" data-strike="1.5"></i></div>
      <div class="new" style="font-size:112px" data-in="1.65" data-fx="pop" data-d="0.35">${p.price}<small>zł</small></div>
    </div>
  </div>
  <p class="abs c joke" style="top:1408px" data-in="1.55" data-fx="up">${p.joke}</p>
</section>`;

const CTA_ITEMS = [
  // kadry pod prawdziwe zdjęcia (28.11): produkt na środku sceny
  [IMG.bite, '1,70 zł', '2,15 zł', 'Mini pączek Bite', 'z nadzieniem owocowym', 'transform:scale(1.4);transform-origin:52% 50%'],
  [IMG.granola, '12,00 zł', '15,00 zł', 'Deser śniadaniowy', 'z granolą', 'transform:scale(1.1);transform-origin:50% 55%'],
  [IMG.chmurka, '13,00 zł', '16,00 zł', 'Czekoladowa chmurka', 'gorąca czekolada', 'transform:scale(1.08);transform-origin:50% 55%'],
];

const ctaScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-noout="1">
  <div class="abs c serif" style="top:160px;font-size:84px;font-weight:800;letter-spacing:5px" data-in="0.05" data-fx="down">ST KLEMENS</div>
  <div class="abs" style="top:272px;left:410px;width:260px;height:3px;background:var(--gold)" data-in="0.15" data-fx="fade"></div>
  <div class="abs c" style="top:294px;font-size:28px;font-weight:700;letter-spacing:6px;color:var(--gold2)" data-in="0.2" data-fx="fade">CUKIERNIA • KAWIARNIA</div>
  <div class="abs c" style="top:372px" data-in="0.25" data-fx="pop">
    <span class="pill" style="font-size:30px;padding:12px 34px 12px 28px;background:rgba(217,168,78,.14);box-shadow:0 0 40px rgba(242,208,138,.35);color:#FFF3E3;letter-spacing:4px">${DOOR('#F2D08A', 38)}3 OKIENKA · 3 NIŻSZE CENY</span>
    <div style="position:absolute;left:50%;top:34px">${SPARKS(14)}</div>
  </div>
  <div class="abs c serif" style="top:482px;font-size:114px;font-weight:800;line-height:1" data-in="0.35" data-fx="up">Otwórz grudzień</div>
  <div class="abs c serif" style="top:610px;font-size:124px;font-weight:800;font-style:italic;line-height:1;color:var(--gold)" data-in="0.5" data-fx="up">na słodko</div>
  <div class="abs c" style="top:800px;display:flex;justify-content:center;gap:16px">
    ${CTA_ITEMS.map(([img, pr, old, nm, sub, pos], i) => `
    <div style="width:304px;text-align:center" data-in="${0.65 + i * 0.12}" data-fx="pop">
      <div style="width:240px;height:240px;margin:0 auto;border-radius:50%;overflow:hidden;border:6px solid var(--gold);box-shadow:0 0 0 4px rgba(255,243,227,.85),0 18px 40px rgba(0,0,0,.5)"><img src="${img}" style="width:100%;height:100%;object-fit:cover;${pos}"></div>
      <div class="tag" style="display:inline-flex;align-items:center;height:80px;margin-top:-34px;position:relative;padding:0 22px;border-radius:18px;font-family:'Playfair Display',serif;font-weight:900;font-size:46px;white-space:nowrap">${pr}</div>
      <div style="font-size:25px;font-weight:600;margin-top:10px;color:rgba(247,241,230,.82);white-space:nowrap">zamiast <span style="text-decoration:line-through;text-decoration-thickness:2px">${old}</span>*</div>
      <div style="font-size:27px;font-weight:800;margin-top:10px;white-space:nowrap">${nm}</div>
      <div style="font-size:24px;font-weight:600;margin-top:2px;color:var(--gold2);white-space:nowrap">${sub}</div>
    </div>`).join('')}
  </div>
  <div class="abs c" style="top:1262px" data-in="1.1" data-fx="pop"><span class="pill" style="font-size:34px;padding:16px 42px;background:rgba(217,168,78,.12)">30.11 – 6.12 · DO MIKOŁAJEK</span></div>
  <div class="abs c" style="top:1368px;display:flex;justify-content:center;align-items:center;gap:12px;font-size:32px;font-weight:800;letter-spacing:1.5px" data-in="1.25" data-fx="fade">${PIN()}PARK HANDLOWY BIG · GORZÓW WLKP.</div>
  <div class="abs c" style="top:1440px;font-size:22px;font-weight:500;line-height:1.5;color:rgba(247,241,230,.78)" data-in="1.35" data-fx="fade">${LEGAL}</div>
</section>`;

const REEL_HTML = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>
${snow(64)}
<div class="frame"></div>

<!-- S1: HOOK – kalendarz adwentowy, plan kontra wykonanie -->
<section class="scene" data-s="0" data-e="2.9" data-nofadein="1">
  <div class="abs c serif" style="top:200px;font-size:82px;font-weight:900;letter-spacing:1px" data-in="-0.5" data-fx="pop" data-d="0.35">Kalendarz adwentowy</div>
  <div class="abs c" style="top:334px;font-size:50px;font-weight:700" data-in="0.2" data-fx="up"><b class="gold" style="font-weight:800;letter-spacing:3px">PLAN:</b> jedno okienko dziennie.</div>
  <div class="cal" id="cal" data-in="-0.5" data-fx="pop">
    <div class="calhead"><b>Grudzień</b><span class="count" id="count">ZJEDZONE: <i id="cnt">0/24</i></span></div>
    <div class="grid">${calendar()}</div>
  </div>
  <div class="abs c" style="top:1296px;font-size:54px;font-weight:800" data-in="1.75" data-fx="slam" data-d="0.3"><b class="gold" style="letter-spacing:3px">WYKONANIE:</b> wszystkie naraz.</div>
  <div class="abs c serif" style="top:1392px;font-size:64px;font-weight:800;font-style:italic;color:var(--gold2)" data-in="2.15" data-fx="up">Nie oceniamy.</div>
</section>

<!-- S2: TWIST -->
<section class="scene" data-s="2.9" data-e="4.6">
  <div class="abs c serif" style="top:500px;font-size:128px;font-weight:800;font-style:italic" data-in="0.05" data-fx="pop">Spokojnie.</div>
  <div class="abs c" style="top:720px;font-size:62px;font-weight:800" data-in="0.4" data-fx="up">Mamy 3 większe okienka</div>
  <div class="abs c serif" style="top:805px;font-size:98px;font-weight:800;font-style:italic;color:var(--gold)" data-in="0.55" data-fx="up">w niższych cenach</div>
  <div class="abs c" style="top:1050px;display:flex;justify-content:center;gap:54px">
    <span data-in="0.8" data-fx="drip"><span class="mini" style="transform:rotate(-5deg)">1</span></span>
    <span data-in="0.92" data-fx="drip"><span class="mini">2</span></span>
    <span data-in="1.04" data-fx="drip"><span class="mini" style="transform:rotate(5deg)">3</span></span>
  </div>
</section>

${PRODUCTS.map(prodScene).join('')}
${ctaScene(14.2, DURATION)}

<script>
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const easeOut=x=>1-Math.pow(1-x,3);
const easeInOut=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const mix=(a,b,p)=>a.map((v,i)=>Math.round(v+(b[i]-v)*p));
const scenes=[...document.querySelectorAll('.scene')];
const flakes=[...document.querySelectorAll('.flake')];
const hds=[...document.querySelectorAll('.hd')];
const cal=document.getElementById('cal'), cnt=document.getElementById('cnt'), count=document.getElementById('count');
// okienko nr 1 otwiera się "zgodnie z planem", potem lawina 2…24
const openAt=n=>n===1?0.62:0.98+0.7*Math.pow((n-2)/22,0.85);
function fx(el,p,type){
  const e=easeOut(p), b=back(p);
  let o=clamp(p*1.6), tr='';
  switch(type){
    case 'up': tr='translateY('+(60*(1-e))+'px)'; break;
    case 'down': tr='translateY('+(-50*(1-e))+'px)'; break;
    case 'pop': tr='scale('+(0.6+0.4*b)+')'; break;
    case 'slam': tr='scale('+(1.9-0.9*e)+')'; o=clamp(p*3); break;
    case 'stamp': tr='scale('+(2.2-1.2*b)+') rotate('+(4+10*(1-e))+'deg)'; o=clamp(p*3); break;
    case 'drip': tr='translateY('+(-260*(1-b))+'px) scale('+(0.7+0.3*b)+')'; o=clamp(p*3); break;
    case 'fade': break;
  }
  if(el.classList.contains('plus')) tr+=' rotate(-6deg)';
  if(el.classList.contains('hat')) tr+=' rotate(14deg)';
  el.style.opacity=o; el.style.transform=tr;
}
function sparks(root,p){
  root.querySelectorAll('.spark').forEach(sp=>{
    const a=+sp.dataset.a, r=40+400*easeOut(p);
    sp.style.opacity=p<=0||p>=1?0:(1-p);
    sp.style.transform='translate('+(Math.cos(a)*r-7)+'px,'+(Math.sin(a)*r-7)+'px) scale('+(1.3-0.8*p)+')';
  });
}
window.renderAt=function(t){
  // śnieg
  flakes.forEach(f=>{
    const y=((+f.dataset.y)+t*(+f.dataset.v))%2040-60;
    const x=(+f.dataset.x)+Math.sin(t*0.9+(+f.dataset.ph))*(+f.dataset.a);
    f.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px)';
    f.style.opacity=((+f.dataset.o)*(1-0.6*clamp((t-14.2)/0.5))).toFixed(3);
  });
  // hook: okienka odpadają, licznik rośnie, kalendarz się trzęsie w czasie "lawiny"
  let eaten=0;
  hds.forEach(d=>{
    const n=+d.dataset.n, dir=+d.dataset.dir, q=clamp((t-openAt(n))/0.45);
    if(t>=openAt(n)) eaten++;
    if(q<=0){d.style.transform='none';d.style.opacity=1;return}
    d.style.transform='translate('+(dir*70*q)+'px,'+(-46*q+420*q*q)+'px) rotate('+(dir*80*q)+'deg) scale('+(1+0.12*Math.sin(q*3.14))+')';
    d.style.opacity=q>=1?0:1-q*q;
  });
  cnt.textContent=eaten+'/24';
  const frenzy=t>0.98&&t<1.72;
  const bump=clamp(1-(t-1.68)/0.35);
  count.style.transform=eaten>=24&&t<2.05?'scale('+(1+0.22*bump)+')':'scale(1)';
  count.style.background=eaten>=24?'#B0232A':'#6B1626';

  scenes.forEach(sc=>{
    const s=+sc.dataset.s, e=+sc.dataset.e, L=t-s;
    if(t<s-0.01||t>e+0.3){sc.style.display='none';return}
    sc.style.display='block';
    let o=1, sc_=1;
    if(!sc.dataset.nofadein){o=Math.min(o,clamp(L/0.22))}
    if(!sc.dataset.noout){const out=clamp((t-e)/0.22); o=Math.min(o,1-out); sc_=1+0.06*out}
    sc.style.opacity=o; sc.style.transform='scale('+sc_+')';
    sc.querySelectorAll('[data-in]').forEach(el=>{
      const d=+(el.dataset.d||0.45); fx(el,clamp((L-(+el.dataset.in))/d),el.dataset.fx);
    });
    sc.querySelectorAll('.kb').forEach(im=>{im.style.transform='scale('+(1.14-0.1*clamp(L/3.2))+')'});
    sc.querySelectorAll('.strike').forEach(st=>{const p=easeOut(clamp((L-(+st.dataset.strike))/0.25)); st.style.width=(p*108)+'%'});
    if(sc.dataset.door){
      // drzwiczki: najpierw lekko się uchylają (zajawka), potem otwierają na oścież
      const o0=0.5, o1=1.12, p=easeInOut(clamp((L-o0)/(o1-o0)));
      const tease=L<o0?5*Math.pow(Math.sin(clamp((L-0.22)/0.28)*Math.PI),2):0;
      const ang=tease+96*p;
      const lf=sc.querySelector('.leaf.L'), rf=sc.querySelector('.leaf.R');
      lf.style.transform='rotateY('+(-ang).toFixed(2)+'deg)';
      rf.style.transform='rotateY('+ang.toFixed(2)+'deg)';
      sc.querySelectorAll('.face.front').forEach(f=>{f.style.filter='brightness('+(1-0.3*p).toFixed(3)+')'});
      sc.querySelector('.shade').style.opacity=(1-p).toFixed(3);
      const done=clamp((L-(o1-0.2))/0.7);
      const card=sc.querySelector('.card');
      const glow=done>0?(1-done):0;
      card.style.boxShadow='0 30px 70px rgba(0,0,0,.55),0 0 '+(90*glow)+'px '+(22*glow)+'px rgba(242,208,138,'+(0.9*glow)+')';
      card.style.borderColor=glow>0?'rgb('+mix([217,168,78],[255,240,200],glow).join(',')+')':'';
      sparks(sc,clamp((L-(o1-0.25))/0.75));
    } else if(sc.dataset.noout){
      sparks(sc,clamp((L-0.3)/0.8));
    }
  });
  // drżenie kalendarza nakładamy po animacji wejścia (fx nadpisuje transform)
  if(frenzy&&cal){cal.style.transform='translate('+(Math.sin(t*70)*5).toFixed(1)+'px,'+(Math.cos(t*53)*3).toFixed(1)+'px) rotate('+(Math.sin(t*41)*0.7).toFixed(2)+'deg)'}
};
renderAt(0);
</script></body></html>`;

(async () => {
  const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || 'chrome' });
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.setContent(REEL_HTML, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  // okładka = plansza końcowa (z cenami)
  await page.evaluate(t => renderAt(t), 17.2);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_OTWORZ_GRUDZIEN_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
  console.log('okładka OK');

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    for (const t of [0.1, 0.5, 0.8, 1.3, 1.9, 2.6, 3.3, 4.2, 4.9, 5.3, 5.6, 6.2, 7.4, 8.5, 9.0, 10.6, 11.7, 12.3, 13.8, 14.7]) {
      await page.evaluate(t => renderAt(t), t);
      await page.screenshot({ path: path.join(FRAMES, `preview_${t.toFixed(1)}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }

  const N = Math.round(DURATION * FPS);
  for (let i = 0; i < N; i++) {
    await page.evaluate(t => renderAt(t), i / FPS);
    await page.screenshot({ path: path.join(FRAMES, `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 94 });
    if (i % 60 === 0) console.log(`klatka ${i}/${N}`);
  }
  await browser.close();

  execFileSync(FFMPEG, ['-y', '-framerate', String(FPS), '-i', path.join(FRAMES, 'f%04d.jpg'),
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100', '-shortest',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart',
    path.join(OUT, 'ROLKA_OTWORZ_GRUDZIEN_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
