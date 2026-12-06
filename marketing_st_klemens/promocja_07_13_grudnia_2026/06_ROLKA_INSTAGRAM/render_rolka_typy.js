// Rolka "Jak kupujesz prezenty? 4 typy" – St Klemens, promocja 07.12–13.12.2026 (publikacja: środa 9.12.2026)
// Wszystkie 4 produkty tygodnia:
//   Tartaletka z malinami i kruszonką 7,50 zł (9,50 zł*) · Smoothie żółte 10,00 zł (12,90 zł*)
//   Gofr Camembert & Prosciutto 19,00 zł (25,00 zł*) · Gofr Mozzarella & Pomodoro 19,00 zł (25,00 zł*)
// Koncept: "Środa, 9 grudnia – do Wigilii zostało 15 dni. Jak kupujesz prezenty? Znajdź swój typ 1–4".
// Każdy typ to bilecik prezentowy zawieszony na girlandzie + odpowiedź St Klemens + produkt z ceną.
// Plansza końcowa (okładka): cztery typy = cztery produkty z cenami, CTA "Napisz 1, 2, 3 lub 4".
// Warstwa świąteczna (girlanda, dzwoneczki, świerk, śnieg, bokeh) i silnik – jak w render_rolka_gofry.js.
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/promocja_07_13_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_typy.js" [frames_dir]
// ONLY_PREVIEW=1 → tylko klatki podglądu do frames_dir (okładka i mp4 nie są nadpisywane).
// FFMPEG=<ścieżka do ffmpeg> (np. z imageio_ffmpeg), PW_CHANNEL=chrome (domyślnie).
// UWAGA: liczba dni do Wigilii (DAYS_LEFT) i data na pigułce (DAY_LABEL) pasują TYLKO do publikacji 9.12.2026.
//        Przy innej dacie publikacji zmień obie stałe i wyrenderuj ponownie.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const OUT = __dirname;
const PHOTOS = path.join(OUT, '..', '00_ZDJECIA_PRODUKTOW');
const FRAMES = process.argv[2] || path.join(OUT, '_frames');
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const FPS = 30;
const DURATION = 21.5;
const DAY_LABEL = 'ŚRODA · 9 GRUDNIA';
const DAYS_LEFT = 15; // 9.12 → 24.12
// sceny: hook, 4 typy, plansza końcowa
const T = { hook: 0, p1: 2.6, p2: 6.2, p3: 9.8, p4: 13.4, end: 17.0 };
// momenty "dzwonienia" dzwoneczków = zmiany scen
const RINGS = [T.hook, T.p1, T.p2, T.p3, T.p4, T.end];

const b64 = f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(PHOTOS, f)).toString('base64');
const IMG = {
  tart: b64('tartaletka_bok_kw.jpg'),
  smoothie: b64('smoothie_kw.jpg'),
  camembert: b64('gofr_camembert_kw.jpg'),
  mozzarella: b64('gofr_mozzarella_kw.jpg'),
};
const LEGAL = 'Promocja obowiązuje od 7 do 13 grudnia 2026<br>lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni (przed obniżką)';

const FONTS = `@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700;1,800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');`;

function rnd(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

// ---------- ikony ----------
const PIN = (c = '#D9B25F', s = 34) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" style="display:block"><path fill="${c}" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>`;
const FLAKE = (c = '#F1D99A', s = 34) => {
  let arms = '';
  for (let i = 0; i < 6; i++) arms += `<g transform="rotate(${i * 60} 50 50)"><path d="M50 50V8M50 22l-10-9M50 22l10-9M50 36l-8-7M50 36l8-7"/></g>`;
  return `<svg viewBox="0 0 100 100" width="${s}" height="${s}" style="display:block"><g stroke="${c}" stroke-width="7" stroke-linecap="round" fill="none">${arms}</g></svg>`;
};
const LEAF = (c = '#F1D99A', s = 34) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" style="display:block"><path d="M20.5 3.5C11 3.5 4.5 8.5 4.5 15.5c0 1.6.4 3 1 4.2C8 13 12 10 16 8.5c-4.4 2.6-7.7 6.4-9.4 11.4 1.3.7 2.7 1.1 4.3 1.1 7 0 9.6-7.5 9.6-17.5z" fill="${c}"/></svg>`;
const ARROW = (c = '#F1D99A', s = 40) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" style="display:block"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5" stroke="${c}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

// złoty dzwoneczek (punkt zawieszenia = (0,0) w układzie grupy)
const BELL = (id, sc = 1) => `<g transform="scale(${sc})">
  <path d="M0 6 C-15 6 -23 18 -23 36 L-25 58 C-25 64 -33 67 -36 74 L36 74 C33 67 25 64 25 58 L23 36 C23 18 15 6 0 6Z" fill="url(#bellG)"/>
  <path d="M-36 74 L36 74 C36 79 30 82 0 82 C-30 82 -36 79 -36 74Z" fill="#A87C2C"/>
  <path d="M-12 16 C-17 26 -18 40 -19 58" stroke="rgba(255,248,220,.75)" stroke-width="5" fill="none" stroke-linecap="round"/>
  <circle cx="0" cy="86" r="8" fill="url(#bellG)"/>
  <circle cx="0" cy="4" r="6" fill="none" stroke="#C99A3E" stroke-width="3"/>
</g>`;
const BOW = `<g>
  <path d="M0 0 C-26 -22 -50 -8 -40 8 C-32 20 -12 10 0 0Z" fill="#9B1B32"/>
  <path d="M0 0 C26 -22 50 -8 40 8 C32 20 12 10 0 0Z" fill="#9B1B32"/>
  <path d="M0 0 L-16 34 L-8 32 L-4 40 Z M0 0 L16 34 L8 32 L4 40Z" fill="#7E1428"/>
  <circle r="8" fill="#B3243D"/>
</g>`;
const BALL = (c1, c2, r) => `<g><rect x="-${r * 0.28}" y="-4" width="${r * 0.56}" height="${r * 0.32 + 4}" rx="2" fill="#C99A3E"/>
  <circle cx="0" cy="${r * 1.15}" r="${r}" fill="url(#${c1})"/>
  <path d="M${-r * 0.92} ${r * 1.2} Q0 ${r * 1.55} ${r * 0.92} ${r * 1.2}" stroke="${c2}" stroke-width="${Math.max(2, r * 0.09)}" fill="none" opacity=".9"/>
  <ellipse cx="${-r * 0.35}" cy="${r * 0.75}" rx="${r * 0.22}" ry="${r * 0.32}" fill="rgba(255,255,255,.35)" transform="rotate(30 ${-r * 0.35} ${r * 0.75})"/></g>`;

// girlanda z lampkami: krzywa P0(-20,26) P1(540,186) P2(1100,26) → y(x) = 26 + 320·t(1−t), t=(x+20)/1120
const curveY = x => { const t = (x + 20) / 1120; return 26 + 320 * t * (1 - t); };
function garland() {
  const r = rnd(11);
  let bulbs = '';
  const cols = ['#FFD98A', '#FFF1C2', '#FFB86B', '#FFE7A8'];
  for (let i = 0; i <= 22; i++) {
    const x = 10 + i * 48, y = curveY(x) + 5;
    bulbs += `<g class="bulb" data-ph="${(r() * 6.28).toFixed(2)}" data-sp="${(1.4 + r() * 2.2).toFixed(2)}" transform="translate(${x} ${y})">
      <circle r="17" fill="${cols[i % 4]}" opacity=".28" filter="url(#glow)"/><rect x="-3" y="-8" width="6" height="6" rx="1" fill="#6E5A2E"/><ellipse cx="0" cy="3" rx="5.5" ry="7.5" fill="${cols[i % 4]}"/></g>`;
  }
  // zawieszki: [x, długość nitki, typ]
  const hangs = [
    [62, 48, BALL('ballBerry', '#E8C57A', 30), 0.9, 'o'],
    [176, 92, `<g transform="translate(0 6)">${BOW}<g class="bell" data-k="1.0" transform="translate(-20 18) rotate(14)">${BELL('a', 0.95)}</g><g class="bell" data-k="1.25" transform="translate(20 18) rotate(-14)">${BELL('b', 0.95)}</g></g>`, 1, 'b'],
    [300, 22, BALL('ballGold', '#8E1F33', 20), 1.3, 'o'],
    [790, 26, BALL('ballGreen', '#E8C57A', 19), 1.1, 'o'],
    [926, 82, `<g transform="translate(0 4)"><g class="bell" data-k="1.15">${BELL('c', 1.0)}</g><g transform="translate(0 2)">${BOW.replace('<g>', '<g transform="scale(.7)">')}</g></g>`, 1, 'b'],
    [1024, 44, BALL('ballBerry', '#E8C57A', 26), 0.8, 'o'],
  ];
  const items = hangs.map(([x, len, g, k, typ], i) => {
    const y0 = curveY(x) + 4;
    return `<g class="hang" data-k="${k}" data-t="${typ}" data-ph="${(i * 1.7).toFixed(2)}" data-x="${x}" data-y="${y0.toFixed(1)}" transform="translate(${x} ${y0.toFixed(1)})">
      <line x1="0" y1="0" x2="0" y2="${len}" stroke="#D9B25F" stroke-width="2.2"/><g transform="translate(0 ${len})">${g}</g></g>`;
  }).join('');
  return `<svg class="garland" width="1080" height="420" viewBox="0 0 1080 420">
    <defs>
      <filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="6"/></filter>
      <linearGradient id="bellG" x1="0" x2="1"><stop offset="0" stop-color="#FFF0BF"/><stop offset=".35" stop-color="#E9C46F"/><stop offset=".75" stop-color="#C08E2E"/><stop offset="1" stop-color="#8A6420"/></linearGradient>
      <radialGradient id="ballBerry" cx=".35" cy=".3"><stop offset="0" stop-color="#E0566B"/><stop offset=".55" stop-color="#8E1F33"/><stop offset="1" stop-color="#4A0A16"/></radialGradient>
      <radialGradient id="ballGold" cx=".35" cy=".3"><stop offset="0" stop-color="#FFF1C2"/><stop offset=".55" stop-color="#D9B25F"/><stop offset="1" stop-color="#7A5517"/></radialGradient>
      <radialGradient id="ballGreen" cx=".35" cy=".3"><stop offset="0" stop-color="#5FA584"/><stop offset=".55" stop-color="#23604A"/><stop offset="1" stop-color="#0C2A1F"/></radialGradient>
    </defs>
    <path d="M-20 26 Q540 186 1100 26" stroke="#2C5A45" stroke-width="3" fill="none"/>
    <path d="M-20 30 Q540 190 1100 30" stroke="rgba(217,178,95,.45)" stroke-width="1.5" fill="none"/>
    ${items}${bulbs}</svg>`;
}

// gałązki świerku w dolnych rogach (z czerwonymi owocami i bombkami)
function branch(len, seed) {
  const r = rnd(seed); let nd = '';
  for (let s = 6; s < len; s += 8) {
    const L = 46 * (1 - 0.55 * s / len) + r() * 8;
    for (const side of [-1, 1]) {
      const a = (side * (50 + r() * 14)) * Math.PI / 180;
      const x2 = s + Math.cos(a) * L * 0.55 + 10, y2 = Math.sin(a) * L;
      nd += `<line x1="${s}" y1="0" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${r() < 0.5 ? '#1E5A42' : '#2B7255'}"/>`;
      if (r() < 0.35) nd += `<line x1="${(s + 2).toFixed(1)}" y1="0" x2="${(x2 + 4).toFixed(1)}" y2="${(y2 * 0.9).toFixed(1)}" stroke="#3E8A69" stroke-width="2.5"/>`;
    }
  }
  return `<g stroke-linecap="round" stroke-width="4.5"><line x1="0" y1="0" x2="${len}" y2="0" stroke="#4A3220" stroke-width="5"/>${nd}</g>`;
}
function firs() {
  const side = (mx) => {
    const bs = [[-40, 1960, -38, 430, 1], [-60, 1840, -12, 330, 2], [-30, 2010, -70, 360, 3], [-20, 1905, -24, 250, 4]]
      .map(([x, y, a, l, sd]) => `<g transform="translate(${x} ${y}) rotate(${a})">${branch(l, sd + mx)}</g>`).join('');
    const berries = [[190, 1800], [212, 1812], [198, 1826], [96, 1720], [112, 1708]]
      .map(([x, y]) => `<circle cx="${x}" cy="${y}" r="10" fill="url(#berryG)"/><circle cx="${x - 3}" cy="${y - 3}" r="2.6" fill="rgba(255,255,255,.6)"/>`).join('');
    return `<g class="fir" ${mx ? 'transform="translate(1080 0) scale(-1 1)"' : ''}>${bs}${berries}
      <g transform="translate(${mx ? 236 : 250} 1755)">${BALL('fBall' + (mx ? 'B' : 'G'), mx ? '#8E1F33' : '#E8C57A', 34).replace(/<rect[^>]*>/, '')}</g></g>`;
  };
  return `<svg class="firs" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
    <radialGradient id="berryG" cx=".35" cy=".3"><stop offset="0" stop-color="#FF6B6B"/><stop offset=".6" stop-color="#C21F2F"/><stop offset="1" stop-color="#6E0E18"/></radialGradient>
    <radialGradient id="fBallG" cx=".35" cy=".3"><stop offset="0" stop-color="#E0566B"/><stop offset=".55" stop-color="#8E1F33"/><stop offset="1" stop-color="#4A0A16"/></radialGradient>
    <radialGradient id="fBallB" cx=".35" cy=".3"><stop offset="0" stop-color="#FFF1C2"/><stop offset=".55" stop-color="#D9B25F"/><stop offset="1" stop-color="#7A5517"/></radialGradient>
  </defs>${side(0)}${side(1)}</svg>`;
}

// śnieg – delikatny, pada przez całą rolkę
function snow(n, seed = 7) {
  const r = rnd(seed); let out = '';
  for (let i = 0; i < n; i++) {
    const sz = 3 + r() * 7, o = 0.2 + r() * 0.5;
    out += `<i class="flake" data-x="${(30 + r() * 1020).toFixed(0)}" data-y="${(r() * 2040).toFixed(0)}" data-v="${(40 + r() * 80).toFixed(0)}" data-a="${(8 + r() * 24).toFixed(0)}" data-ph="${(r() * 6.28).toFixed(2)}" data-o="${o.toFixed(2)}" style="width:${sz.toFixed(1)}px;height:${sz.toFixed(1)}px"></i>`;
  }
  return out;
}
// złote bokeh w tle
function bokeh(n, seed = 3) {
  const r = rnd(seed); let out = '';
  for (let i = 0; i < n; i++) {
    const sz = 40 + r() * 130;
    out += `<i class="bok" data-ph="${(r() * 6.28).toFixed(2)}" data-o="${(0.08 + r() * 0.16).toFixed(2)}" style="left:${(r() * 1080 - sz / 2).toFixed(0)}px;top:${(300 + r() * 1650).toFixed(0)}px;width:${sz.toFixed(0)}px;height:${sz.toFixed(0)}px"></i>`;
  }
  return out;
}

const CSS = `
${FONTS}
*{margin:0;padding:0;box-sizing:border-box}
:root{--pine:#0F3326;--pine2:#174A38;--deep:#08201A;--gold:#D9B25F;--gold2:#F1D99A;--berry:#8E1F33;--berry2:#5E1020;--cream:#FBF3E4}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Plus Jakarta Sans',sans-serif;color:var(--cream);
  background:radial-gradient(ellipse at 50% 34%,#1E5843 0%,#123D2E 42%,#08201A 100%)}
.vign{position:absolute;inset:0;z-index:2;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(3,14,10,.55) 100%)}
.firs{position:absolute;left:0;top:0;z-index:4;filter:drop-shadow(0 -6px 18px rgba(0,0,0,.35))}
.garland{position:absolute;left:0;top:0;z-index:40;overflow:visible}
.flake{position:absolute;left:0;top:0;z-index:3;border-radius:50%;background:#FFFDF6;box-shadow:0 0 6px rgba(255,253,246,.7)}
.bok{position:absolute;z-index:1;border-radius:50%;background:radial-gradient(circle,rgba(241,217,154,.9) 0%,rgba(241,217,154,.35) 45%,transparent 70%);filter:blur(4px)}
.serif{font-family:'Playfair Display',serif}
.script{font-family:'Great Vibes',cursive;font-weight:400}
.gold{color:var(--gold2)}
.scene{position:absolute;inset:0;z-index:10}
.abs{position:absolute}
.c{left:0;right:0;text-align:center}
.pill{display:inline-flex;align-items:center;gap:14px;border:2px solid var(--gold);color:var(--gold2);border-radius:999px;font-weight:800;letter-spacing:6px;background:rgba(8,32,26,.45)}
.card{position:absolute;border-radius:40px;overflow:hidden;border:7px solid var(--gold);background:#08201A}
.card:after{content:'';position:absolute;inset:0;border-radius:33px;box-shadow:inset 0 0 0 2px rgba(255,241,194,.35),inset 0 -90px 120px -40px rgba(8,32,26,.55)}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.ph.tart{background-image:url(${IMG.tart})}
.ph.smoothie{background-image:url(${IMG.smoothie})}
.ph.camembert{background-image:url(${IMG.camembert})}
.ph.mozzarella{background-image:url(${IMG.mozzarella})}
.medal{position:absolute;width:244px;height:244px;border-radius:50%;z-index:6;
  background:radial-gradient(circle at 38% 30%,#C23A52 0%,#8E1F33 55%,#5E1020 100%);border:6px solid var(--gold);
  box-shadow:0 0 0 4px rgba(251,243,228,.9),0 18px 40px rgba(0,0,0,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--cream)}
.medal b{font-family:'Playfair Display',serif;font-weight:900;font-size:76px;line-height:1}
.medal span{font-weight:800;font-size:34px;margin-top:2px;color:var(--gold2)}
.medal .was{position:relative;font-size:28px;font-weight:700;color:rgba(251,243,228,.9);margin-bottom:4px;white-space:nowrap}
.medal .was .strike{position:absolute;left:-4px;top:52%;height:4px;background:#F1D99A;border-radius:2px;width:0}
.halo{position:absolute;border-radius:60px;background:radial-gradient(ellipse,rgba(241,217,154,.55) 0%,rgba(241,217,154,.12) 50%,transparent 72%);filter:blur(10px)}
.tagp{display:inline-flex;align-items:baseline;gap:10px;padding:6px 24px 10px;border-radius:18px;color:#3A1A08;white-space:nowrap;
  background:linear-gradient(160deg,#FBE6B0 0%,#E6C06A 55%,#C9963A 100%);border:3px solid #FFF6E2;box-shadow:0 12px 26px rgba(0,0,0,.45)}
.save{display:inline-flex;align-items:center;gap:12px;border-radius:999px;padding:14px 38px;font-weight:800;letter-spacing:4px;color:#3A1A08;
  background:linear-gradient(160deg,#FBE6B0 0%,#E6C06A 55%,#C9963A 100%);border:3px solid #FFF6E2;box-shadow:0 14px 34px rgba(0,0,0,.45)}

/* hook: odliczanie do Wigilii */
.big{font-family:'Playfair Display',serif;font-weight:900;font-size:430px;line-height:1;letter-spacing:-6px;font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1;
  background:linear-gradient(180deg,#FFF6D8 0%,#F1D99A 38%,#D9B25F 68%,#B07F2A 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 30px rgba(241,217,154,.35)) drop-shadow(0 14px 26px rgba(0,0,0,.45))}
.nums{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:34px}
.nb{width:124px;height:124px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-family:'Playfair Display',serif;font-weight:900;font-size:70px;line-height:1;color:var(--cream);padding-bottom:8px;
  background:radial-gradient(circle at 38% 30%,#C23A52 0%,#8E1F33 55%,#5E1020 100%);border:5px solid var(--gold);
  box-shadow:0 0 0 4px rgba(251,243,228,.9),0 16px 34px rgba(0,0,0,.5)}

/* bilecik prezentowy zawieszony na girlandzie */
.hang-tag{position:absolute;left:0;top:0;width:1080px;height:520px;transform-origin:540px 108px}
.hang-tag .str{position:absolute;left:538px;top:-420px;width:3px;height:740px;background:linear-gradient(180deg,#B88A35,#F1D99A)}
.gtag{position:absolute;left:130px;top:300px;width:820px;height:172px;border-radius:24px;color:#3A1A08;text-align:center;
  background:linear-gradient(170deg,#FFF9EE 0%,#F3E6CC 100%);border:5px solid var(--gold);box-shadow:0 0 0 4px rgba(142,31,51,.85),0 26px 54px rgba(0,0,0,.5)}
.gtag .hole{position:absolute;left:50%;top:9px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:#123D2E;border:3px solid #C9963A}
.gtag .typ{margin-top:40px;font-size:28px;font-weight:800;letter-spacing:8px;color:#8E1F33;line-height:1.1}
.gtag .q{font-family:'Playfair Display',serif;font-style:italic;font-weight:800;font-size:52px;line-height:1.2;white-space:nowrap;margin-top:4px}
.lab{position:absolute;left:22px;top:22px;z-index:5;padding:9px 22px;border-radius:999px;font-size:28px;font-weight:800;letter-spacing:4px;
  color:var(--gold2);background:rgba(8,32,26,.82);border:2px solid var(--gold)}

/* plansza końcowa: cztery typy = cztery produkty */
.erow{position:absolute;left:56px;width:968px;height:154px;display:flex;align-items:center;gap:20px;padding:0 20px 0 16px;border-radius:30px;
  background:rgba(8,32,26,.6);border:2px solid rgba(217,178,95,.6);box-shadow:0 14px 30px rgba(0,0,0,.3)}
.erow .num{flex:none;width:62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;padding-bottom:4px;
  font-family:'Playfair Display',serif;font-weight:900;font-size:38px;line-height:1;color:var(--cream);
  background:radial-gradient(circle at 38% 30%,#C23A52 0%,#8E1F33 55%,#5E1020 100%);border:3px solid var(--gold)}
.erow .th{position:relative;flex:none;width:130px;height:130px;border-radius:50%;overflow:hidden;border:5px solid var(--gold);box-shadow:0 0 0 3px rgba(251,243,228,.85)}
.erow .en{flex:1;min-width:0}
.erow .en b{display:block;font-family:'Playfair Display',serif;font-weight:800;font-size:35px;line-height:1.12}
.erow .en i{display:block;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:28px;line-height:1.15;color:var(--gold2);margin-top:6px;white-space:nowrap}
.erow .ep{flex:none;text-align:center;min-width:236px}
.erow .ep .tagp{min-width:236px;justify-content:center}
.erow .ep .was{font-size:28px;font-weight:700;color:rgba(251,243,228,.88);margin-bottom:6px;white-space:nowrap}
.erow .ep .was s{text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:#F1D99A}
`;

// typ kupującego prezenty → odpowiedź St Klemens → produkt z promocji
const PRODUCTS = [
  { key: 'tart', quote: 'Mam wszystko od listopada', answer: 'Brawo! Należy Ci się nagroda.',
    name: 'Tartaletka', nameSize: 78, sub: 'z malinami i kruszonką', subSize: 40, full: 'Tartaletka z malinami<br>i kruszonką',
    was: '9,50', now: '7,50', z0: 1.12, z1: 1.01, org: '50% 56%', th: 'transform:scale(1.04);transform-origin:50% 55%' },
  { key: 'smoothie', quote: 'Biegam od sklepu do sklepu', answer: 'Zwolnij na jeden łyk.',
    name: 'Smoothie żółte', nameSize: 78, sub: 'kolor słońca w środku grudnia', subSize: 34, full: 'Smoothie żółte',
    was: '12,90', now: '10,00', z0: 1.16, z1: 1.04, org: '48% 52%', th: 'transform:scale(1.2);transform-origin:46% 52%' },
  { key: 'camembert', quote: 'Najpierw jem, potem kupuję', answer: 'Na głodnego się nie wybiera!', lab: 'GOFR WYTRAWNY',
    name: 'Gofr Camembert &amp; Prosciutto', nameSize: 60, sub: 'camembert · prosciutto · rukola · orzechy włoskie · konfitura', subSize: 29, full: 'Gofr Camembert<br>&amp; Prosciutto',
    was: '25,00', now: '19,00', z0: 1.34, z1: 1.2, org: '53% 50%', th: 'transform:scale(1.5);transform-origin:53% 50%' },
  { key: 'mozzarella', quote: 'Kupię 23 grudnia', answer: 'To masz jeszcze czas na gofra.', lab: 'GOFR WYTRAWNY',
    name: 'Gofr Mozzarella &amp; Pomodoro', nameSize: 60, sub: 'mozzarella · pomidor · rukola · krem balsamiczny · słonecznik', subSize: 29, full: 'Gofr Mozzarella<br>&amp; Pomodoro',
    was: '25,00', now: '19,00', z0: 1.34, z1: 1.2, org: '53% 52%', th: 'transform:scale(1.5);transform-origin:53% 52%' },
];

const hookScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-nofadein="1">
  <div class="abs c" style="top:208px" data-in="-0.5" data-fx="down"><span class="pill" style="font-size:30px;padding:12px 34px">${DAY_LABEL}</span></div>
  <div class="abs c" style="top:318px;font-size:58px;font-weight:800;letter-spacing:1px" data-in="-0.5" data-fx="fade">Do Wigilii zostało</div>
  <div class="abs c" style="top:362px"><span class="big" style="display:inline-block" data-tick="${DAYS_LEFT}" data-from="${DAYS_LEFT + 3}" data-step="0.14">${DAYS_LEFT}</span></div>
  <div class="abs c serif" style="top:806px;font-size:112px;font-weight:800;font-style:italic;line-height:1" data-in="-0.5" data-fx="fade">dni</div>
  <div class="abs c serif" style="top:1030px;font-size:84px;font-weight:800;font-style:italic;color:var(--gold2);white-space:nowrap" data-in="0.85" data-fx="slam" data-d="0.3">Jak kupujesz prezenty?</div>
  <div class="abs c" style="top:1182px" data-in="1.3" data-fx="stamp"><span class="save" style="font-size:38px">ZNAJDŹ SWÓJ TYP</span></div>
  <div class="nums" style="top:1312px">
    ${[1, 2, 3, 4].map((n, i) => `<div class="nb" data-in="${(1.5 + i * 0.13).toFixed(2)}" data-fx="pop" data-d="0.35">${n}</div>`).join('')}
  </div>
</section>`;

const CARD = { left: 220, top: 600, w: 640, h: 640 };
const prodScene = (s, e, p, nr) => `
<section class="scene" data-s="${s}" data-e="${e}" data-dur="${(e - s).toFixed(2)}">
  <div class="hang-tag" data-tag="1">
    <i class="str"></i>
    <div class="gtag"><i class="hole"></i><div class="typ">TYP ${nr} Z 4</div><div class="q">„${p.quote}”</div></div>
  </div>
  <div class="abs c script gold" style="top:496px;font-size:70px;line-height:1.1;white-space:nowrap" data-in="0.6" data-fx="up">${p.answer}</div>
  <div class="halo" style="left:${CARD.left - 60}px;top:${CARD.top - 60}px;width:${CARD.w + 120}px;height:${CARD.h + 120}px" data-glow="1"></div>
  <div class="abs" style="left:${CARD.left}px;top:${CARD.top}px;width:${CARD.w}px;height:${CARD.h}px" data-in="0.1" data-fx="card" data-d="0.55">
    <div class="card" style="inset:0"><div class="ph kb ${p.key}" data-z0="${p.z0}" data-z1="${p.z1}" style="transform-origin:${p.org}"></div>${p.lab ? `<span class="lab">${p.lab}</span>` : ''}</div>
    <div class="medal" style="right:-76px;bottom:-58px" data-in="0.95" data-fx="stamp">
      <div class="was">${p.was} zł*<i class="strike" data-strike="1.35"></i></div><b data-in="1.5" data-fx="pop" data-d="0.35">${p.now}</b><span>zł</span></div>
  </div>
  <h2 class="abs c serif" style="top:${p.nameSize > 70 ? 1304 : 1316}px;font-size:${p.nameSize}px;font-weight:800;line-height:1.05;white-space:nowrap" data-in="0.45" data-fx="up">${p.name}</h2>
  <div class="abs c" style="top:1408px;font-size:${p.subSize}px;font-weight:700;color:var(--gold2);white-space:nowrap;line-height:1.2" data-in="0.75" data-fx="up">${p.sub}</div>
</section>`;

const endRow = (p, i) => `
  <div class="erow" style="top:${494 + i * 166}px" data-in="${(0.4 + i * 0.16).toFixed(2)}" data-fx="left">
    <span class="num">${i + 1}</span>
    <span class="th"><span class="ph ${p.key}" style="${p.th}"></span></span>
    <span class="en"><b>${p.full}</b><i>„${p.quote}”</i></span>
    <span class="ep"><div class="was"><s>${p.was} zł</s>*</div><span class="tagp"><b class="serif" style="font-size:56px;font-weight:900;line-height:1">${p.now}</b><span style="font-weight:800;font-size:28px">zł</span></span></span>
  </div>`;

const endScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-noout="1">
  <div class="abs c serif" style="top:216px;font-size:88px;font-weight:800;letter-spacing:2px;line-height:1.1" data-in="0.05" data-fx="down">St Klemens</div>
  <div class="abs c" style="top:322px;font-size:28px;font-weight:700;letter-spacing:9px;color:var(--gold)" data-in="0.15" data-fx="fade">CUKIERNIA &amp; KAWIARNIA</div>
  <div class="abs c script gold" style="top:368px;font-size:92px;line-height:1.1;white-space:nowrap" data-in="0.25" data-fx="up">Jak kupujesz prezenty?</div>
  ${PRODUCTS.map(endRow).join('')}
  <div class="abs c" style="top:1166px" data-in="1.15" data-fx="pop"><span class="pill" style="font-size:28px;letter-spacing:5px;padding:11px 34px">PROMOCJE TYGODNIA · 7–13 GRUDNIA</span></div>
  <div class="abs c" style="top:1242px;font-size:42px;font-weight:800;display:flex;justify-content:center;align-items:center;gap:12px;white-space:nowrap" data-in="1.3" data-fx="up">Który typ to Ty? Napisz 1, 2, 3 lub 4 <span data-bob="1">${ARROW('#F1D99A', 44)}</span></div>
  <div class="abs c" style="top:1314px;display:flex;justify-content:center;align-items:center;gap:12px;font-size:29px;font-weight:800;letter-spacing:2px" data-in="1.45" data-fx="fade">${PIN('#D9B25F', 34)}PARK HANDLOWY BIG · GORZÓW WLKP.</div>
  <div class="abs c" style="top:1368px;font-size:25px;font-weight:600;line-height:1.4;color:rgba(251,243,228,.82)" data-in="1.55" data-fx="fade">${LEGAL}</div>
</section>`;

const REEL_HTML = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>
${bokeh(16)}
<div class="vign"></div>
${snow(48)}
${firs()}
${garland()}
${hookScene(T.hook, T.p1)}
${prodScene(T.p1, T.p2, PRODUCTS[0], 1)}
${prodScene(T.p2, T.p3, PRODUCTS[1], 2)}
${prodScene(T.p3, T.p4, PRODUCTS[2], 3)}
${prodScene(T.p4, T.end, PRODUCTS[3], 4)}
${endScene(T.end, DURATION)}
<script>
const RINGS=${JSON.stringify(RINGS)};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const easeOut=x=>1-Math.pow(1-x,3);
const back=x=>{const c1=1.7,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const scenes=[...document.querySelectorAll('.scene')];
const flakes=[...document.querySelectorAll('.flake')];
const boks=[...document.querySelectorAll('.bok')];
const bulbs=[...document.querySelectorAll('.bulb')];
const hangs=[...document.querySelectorAll('.hang')];
const bells=[...document.querySelectorAll('.bell')];
// "dzwonienie": wygasające drganie po każdym RING
function ring(t,k){let a=0;for(const r of RINGS){const d=t-r;if(d>=0&&d<3)a+=Math.exp(-d*1.6)*Math.sin(d*11*k)}return a}
function fx(el,p,type){
  const e=easeOut(p), b=back(p);
  let o=clamp(p*1.6), tr='';
  switch(type){
    case 'up': tr='translateY('+(56*(1-e))+'px)'; break;
    case 'down': tr='translateY('+(-46*(1-e))+'px)'; break;
    case 'left': tr='translateX('+(-90*(1-e))+'px)'; break;
    case 'pop': tr='scale('+(0.6+0.4*b)+')'; break;
    case 'card': tr='translateY('+(90*(1-e))+'px) scale('+(0.9+0.1*e)+')'; o=clamp(p*2); break;
    case 'slam': tr='scale('+(1.7-0.7*e)+')'; o=clamp(p*3); break;
    case 'stamp': tr='scale('+(2.1-1.1*b)+') rotate('+(-8+(8)*e)+'deg)'; o=clamp(p*3); break;
    case 'fade': break;
  }
  el.style.opacity=o; el.style.transform=tr;
}
window.renderAt=function(t){
  flakes.forEach(f=>{
    const y=((+f.dataset.y)+t*(+f.dataset.v))%2040-60;
    const x=(+f.dataset.x)+Math.sin(t*0.8+(+f.dataset.ph))*(+f.dataset.a);
    f.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px)';
    f.style.opacity=f.dataset.o;
  });
  boks.forEach(b=>{const ph=+b.dataset.ph;b.style.opacity=((+b.dataset.o)*(0.55+0.45*Math.sin(t*1.1+ph))).toFixed(3);b.style.transform='translateY('+(Math.sin(t*0.4+ph)*14).toFixed(1)+'px)'});
  bulbs.forEach(b=>{const v=0.55+0.45*Math.sin(t*(+b.dataset.sp)+(+b.dataset.ph));b.style.opacity=v.toFixed(3)});
  // zawieszki kołyszą się na wietrze; dzwoneczki mocniej przy zmianie sceny
  hangs.forEach(h=>{
    const k=+h.dataset.k, ph=+h.dataset.ph, bell=h.dataset.t==='b';
    const ang=2.2*Math.sin(t*1.5*k+ph)+(bell?9:2.5)*ring(t,k*0.8);
    h.setAttribute('transform','translate('+h.dataset.x+' '+h.dataset.y+') rotate('+ang.toFixed(2)+')');
  });
  bells.forEach(b=>{
    if(!b.dataset.base){b.dataset.base=b.getAttribute('transform')}
    const k=+b.dataset.k;
    b.setAttribute('transform',b.dataset.base+' rotate('+(14*ring(t,k*1.3)+3*Math.sin(t*2*k)).toFixed(2)+' 0 6)');
  });
  scenes.forEach(sc=>{
    const s=+sc.dataset.s, e=+sc.dataset.e, L=t-s;
    if(t<s-0.01||t>e+0.3){sc.style.display='none';return}
    sc.style.display='block';
    let o=1, sc_=1;
    if(!sc.dataset.nofadein){o=Math.min(o,clamp(L/0.25))}
    if(!sc.dataset.noout){const out=clamp((t-e)/0.25); o=Math.min(o,1-out); sc_=1+0.05*out}
    sc.style.opacity=o; sc.style.transform='scale('+sc_+')';
    sc.querySelectorAll('[data-in]').forEach(el=>{
      const d=+(el.dataset.d||0.45); fx(el,clamp((L-(+el.dataset.in))/d),el.dataset.fx);
    });
    sc.querySelectorAll('.strike').forEach(st=>{st.style.width=(easeOut(clamp((L-(+st.dataset.strike))/0.25))*108)+'%'});
    // ken-burns: powolne oddalanie przez całą scenę
    const dur=+(sc.dataset.dur||4);
    sc.querySelectorAll('.kb').forEach(im=>{const p=clamp(L/dur);const z0=+im.dataset.z0,z1=+im.dataset.z1;im.style.transform='scale('+(z0+(z1-z0)*p).toFixed(4)+')'});
    sc.querySelectorAll('[data-glow]').forEach(g=>{g.style.opacity=(clamp((L-0.4)/0.6)*(0.6+0.4*Math.sin(L*2.6))).toFixed(3)});
    sc.querySelectorAll('[data-bob]').forEach(a=>{a.style.display='inline-block';a.style.transform='translateY('+(Math.abs(Math.sin(L*4))*-10).toFixed(1)+'px)'});
    // bilecik: zjeżdża na sznurku z girlandy i kołysze się jak wahadło
    sc.querySelectorAll('[data-tag]').forEach(tg=>{
      const p=clamp(L/0.5), drop=-470*(1-back(p));
      const ang=4.5*Math.exp(-L*2.3)*Math.sin(L*8.5)+0.6*Math.sin(L*1.9);
      tg.style.transform='rotate('+ang.toFixed(2)+'deg) translateY('+drop.toFixed(1)+'px)';
    });
    // hook: licznik dni "przeskakuje" w dół do właściwej liczby
    sc.querySelectorAll('[data-tick]').forEach(n=>{
      const fin=+n.dataset.tick, from=+n.dataset.from, st=+n.dataset.step;
      const k=Math.min(from-fin,Math.max(0,Math.floor(L/st)));
      n.textContent=String(from-k);
      const since=L-k*st, last=(k===from-fin);
      const pulse=(last?0.22:0.07)*Math.exp(-since*(last?7:16));
      n.style.transform='scale('+(1+pulse).toFixed(4)+')';
    });
  });
};
renderAt(0);
</script></body></html>`;

(async () => {
  const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || 'chrome' });
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.setContent(REEL_HTML, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    const times = (process.env.PREVIEW_T ? process.env.PREVIEW_T.split(',').map(Number)
      : [0.0, 0.2, 0.6, 1.2, 2.3, 2.8, 3.4, 4.6, 6.0, 6.8, 9.5, 10.4, 13.1, 14.0, 16.7, 17.5, 18.4, 20.9]);
    for (const t of times) {
      await page.evaluate(t => renderAt(t), t);
      await page.screenshot({ path: path.join(FRAMES, `preview_${t.toFixed(1)}.jpg`), type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }

  // okładka = plansza końcowa (cztery typy, cztery produkty, ceny)
  await page.evaluate(t => renderAt(t), DURATION - 0.6);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_TYPY_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
  console.log('okładka OK');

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
    path.join(OUT, 'ROLKA_TYPY_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
