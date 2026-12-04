// Rolka "Zimowa czy jesienna?" – St Klemens, świąteczna karta herbat (grudzień 2026), każda 18,00 zł
// Koncept: "Brrr…" → dwie rozgrzewające herbaty → najpierw zimowa, potem jesienna → "Którą wybierasz?"
// Tło: butelkowa zieleń, girlanda z lampkami, kołyszące się złote dzwoneczki (mocniej przy zmianie sceny),
// bombki, delikatny śnieg, złote bokeh.
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/herbaty_zimowa_jesienna_grudzien_2026/07_ROLKA_INSTAGRAM/render_rolka_herbaty.js" [frames_dir]
// ONLY_PREVIEW=1 → tylko okładka + klatki podglądu do frames_dir.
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
const DURATION = 17.4;
// momenty "dzwonienia" dzwoneczków = zmiany scen
const RINGS = [0.0, 3.4, 8.0, 12.6];

const b64 = f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(PHOTOS, f)).toString('base64');
const IMG = { zimowa: b64('zimowa.jpg'), jesienna: b64('jesienna.jpg') };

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
.brrr{font-family:'Playfair Display',serif;font-weight:900;font-size:250px;line-height:1;letter-spacing:4px;
  background:linear-gradient(180deg,#FFFFFF 0%,#E4F3FB 45%,#A9D3EA 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 26px rgba(190,230,255,.45)) drop-shadow(0 10px 24px rgba(0,0,0,.4))}
.ring{position:absolute;border-radius:50%;overflow:hidden;border:7px solid var(--gold);box-shadow:0 0 0 5px rgba(251,243,228,.85),0 22px 50px rgba(0,0,0,.55)}
.ring img{width:100%;height:100%;object-fit:cover;display:block}
.card{position:absolute;border-radius:40px;overflow:hidden;border:7px solid var(--gold);background:#08201A}
.card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.card:after{content:'';position:absolute;inset:0;border-radius:33px;box-shadow:inset 0 0 0 2px rgba(255,241,194,.35),inset 0 -90px 120px -40px rgba(8,32,26,.55)}
.medal{position:absolute;width:230px;height:230px;border-radius:50%;z-index:6;
  background:radial-gradient(circle at 38% 30%,#C23A52 0%,#8E1F33 55%,#5E1020 100%);border:6px solid var(--gold);
  box-shadow:0 0 0 4px rgba(251,243,228,.9),0 18px 40px rgba(0,0,0,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--cream)}
.medal b{font-family:'Playfair Display',serif;font-weight:900;font-size:76px;line-height:1}
.medal span{font-weight:800;font-size:34px;margin-top:2px;color:var(--gold2)}
.chips{position:absolute;left:80px;right:80px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px 14px}
.chip{display:inline-flex;align-items:center;gap:12px;padding:12px 26px 12px 16px;border-radius:999px;border:2px solid rgba(217,178,95,.85);
  background:rgba(8,32,26,.72);font-size:29px;font-weight:700;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.35)}
.chip i{width:26px;height:26px;border-radius:50%;box-shadow:inset -4px -5px 0 rgba(0,0,0,.22),inset 3px 3px 0 rgba(255,255,255,.3)}
.halo{position:absolute;border-radius:60px;background:radial-gradient(ellipse,rgba(241,217,154,.55) 0%,rgba(241,217,154,.12) 50%,transparent 72%);filter:blur(10px)}
.tagp{display:inline-flex;align-items:baseline;gap:16px;padding:14px 46px 20px;border-radius:26px;color:#3A1A08;
  background:linear-gradient(160deg,#FBE6B0 0%,#E6C06A 55%,#C9963A 100%);border:4px solid #FFF6E2;box-shadow:0 18px 40px rgba(0,0,0,.5)}
`;

const ING = {
  zimowa: [['#F59B23', 'pomarańcza z goździkami'], ['#B9783E', 'jabłko z cynamonem'], ['#B3122E', 'żurawina'], ['#D8345F', 'malina']],
  jesienna: [['#4B2E6B', 'owoce leśne'], ['#E8445A', 'truskawka'], ['#D77FB0', 'pąki róży'], ['#4FAE7A', 'mięta'], ['#F2D23A', 'cytryna z goździkami']],
};

const CARD = { left: 200, top: 486, w: 680, h: 850 };

const prodScene = (s, e, key, icon, label, name, sub) => `
<section class="scene" data-s="${s}" data-e="${e}" data-prod="1">
  <div class="abs c" style="top:200px" data-in="0.05" data-fx="down"><span class="pill" style="font-size:30px;padding:12px 34px 12px 26px">${icon}${label}</span></div>
  <h2 class="abs c serif" style="top:268px;font-size:98px;font-weight:800;line-height:1.05" data-in="0.15" data-fx="up">${name}</h2>
  <div class="abs c script gold" style="top:384px;font-size:68px;line-height:1" data-in="0.3" data-fx="up">${sub}</div>
  <div class="halo" style="left:${CARD.left - 60}px;top:${CARD.top - 60}px;width:${CARD.w + 120}px;height:${CARD.h + 120}px" data-glow="1"></div>
  <div class="abs" style="left:${CARD.left}px;top:${CARD.top}px;width:${CARD.w}px;height:${CARD.h}px" data-in="0" data-fx="card" data-d="0.6">
    <div class="card" style="inset:0"><img class="kb" src="${IMG[key]}"></div>
    <div class="medal" style="right:-64px;bottom:-54px" data-in="0.95" data-fx="stamp"><b>18,00</b><span>zł</span></div>
  </div>
  <div class="chips" style="top:1408px">
    ${ING[key].map(([c, t], i) => `<span class="chip" data-in="${(1.35 + i * 0.22).toFixed(2)}" data-fx="chip"><i style="background:${c}"></i>${t}</span>`).join('')}
  </div>
</section>`;

const hookScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-nofadein="1">
  <div class="abs c" style="top:292px;font-size:44px;font-weight:700;letter-spacing:8px;color:var(--gold2)" data-in="-0.3" data-fx="down">ZA OKNEM GRUDZIEŃ</div>
  <div class="abs c" style="top:352px" data-in="-0.25" data-fx="pop" data-d="0.4"><span class="brrr" id="brrr" style="display:inline-block">Brrr…</span></div>
  <div class="abs c" style="top:640px;font-size:52px;font-weight:700;line-height:1.3" data-in="0.75" data-fx="up">Na rozgrzanie mamy<br><b class="gold" style="font-weight:800">dwie świąteczne herbaty</b></div>
  <div class="ring" style="left:110px;top:840px;width:350px;height:350px" data-in="1.25" data-fx="pop"><img src="${IMG.zimowa}" style="transform:scale(1.25);transform-origin:50% 45%"></div>
  <div class="ring" style="left:620px;top:840px;width:350px;height:350px" data-in="1.4" data-fx="pop"><img src="${IMG.jesienna}" style="transform:scale(1.3);transform-origin:50% 40%"></div>
  <div class="abs c script gold" style="top:960px;font-size:96px;line-height:1" data-in="1.6" data-fx="pop">czy</div>
  <div class="abs serif" style="left:110px;width:350px;top:1218px;text-align:center;font-size:46px;font-weight:800;display:flex;justify-content:center;align-items:center;gap:12px" data-in="1.5" data-fx="up">${FLAKE('#F1D99A', 34)}zimowa</div>
  <div class="abs serif" style="left:620px;width:350px;top:1218px;text-align:center;font-size:46px;font-weight:800;display:flex;justify-content:center;align-items:center;gap:12px" data-in="1.65" data-fx="up">${LEAF('#F1D99A', 34)}jesienna</div>
  <div class="abs c serif" style="top:1330px;font-size:84px;font-weight:800;font-style:italic;color:var(--gold)" data-in="2.0" data-fx="slam" data-d="0.3">Którą wybierasz?</div>
</section>`;

const endScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-noout="1">
  <div class="abs c serif" style="top:226px;font-size:92px;font-weight:800;letter-spacing:2px" data-in="0.05" data-fx="down">St Klemens</div>
  <div class="abs c" style="top:340px;font-size:26px;font-weight:700;letter-spacing:9px;color:var(--gold)" data-in="0.15" data-fx="fade">CUKIERNIA &amp; KAWIARNIA</div>
  <div class="abs c script gold" style="top:392px;font-size:86px;line-height:1.1" data-in="0.3" data-fx="up">Świąteczna karta herbat</div>
  <div class="ring" style="left:130px;top:548px;width:330px;height:330px" data-in="0.45" data-fx="pop"><img src="${IMG.zimowa}" style="transform:scale(1.25);transform-origin:50% 45%"></div>
  <div class="ring" style="left:620px;top:548px;width:330px;height:330px" data-in="0.58" data-fx="pop"><img src="${IMG.jesienna}" style="transform:scale(1.3);transform-origin:50% 40%"></div>
  <div class="abs c script gold" style="top:662px;font-size:84px;line-height:1" data-in="0.75" data-fx="pop">czy</div>
  <div class="abs serif" style="left:95px;width:400px;top:906px;display:flex;justify-content:center;align-items:center;gap:12px;font-size:42px;font-weight:800;white-space:nowrap" data-in="0.65" data-fx="up">${FLAKE('#F1D99A', 30)}Herbata zimowa</div>
  <div class="abs serif" style="left:585px;width:400px;top:906px;display:flex;justify-content:center;align-items:center;gap:12px;font-size:42px;font-weight:800;white-space:nowrap" data-in="0.78" data-fx="up">${LEAF('#F1D99A', 30)}Herbata jesienna</div>
  <div class="abs c" style="top:976px;font-size:30px;font-weight:600;color:rgba(251,243,228,.85)" data-in="0.9" data-fx="fade">gorąca herbata · owocowy syrop · suszone dodatki</div>
  <div class="abs c" style="top:1062px" data-in="1.0" data-fx="stamp"><span class="tagp"><span style="font-weight:800;font-size:34px;letter-spacing:4px">KAŻDA</span><b class="serif" style="font-size:96px;font-weight:900;line-height:1">18,00</b><span style="font-weight:800;font-size:40px">zł</span></span></div>
  <div class="abs c" style="top:1250px;font-size:44px;font-weight:800;display:flex;justify-content:center;align-items:center;gap:10px" data-in="1.35" data-fx="up">Napisz w komentarzu, którą wybierasz <span data-bob="1">${ARROW('#F1D99A', 44)}</span></div>
  <div class="abs c" style="top:1346px;display:flex;justify-content:center;align-items:center;gap:12px;font-size:29px;font-weight:800;letter-spacing:2px" data-in="1.5" data-fx="fade">${PIN('#D9B25F', 34)}PARK HANDLOWY BIG · GORZÓW WLKP.</div>
  <div class="abs c script gold" style="top:1408px;font-size:100px;line-height:1.1" data-in="1.7" data-fx="pop">Wesołych Świąt!</div>
</section>`;

const REEL_HTML = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>
${bokeh(16)}
<div class="vign"></div>
${snow(48)}
${firs()}
${garland()}
${hookScene(0, 3.4)}
${prodScene(3.4, 8.0, 'zimowa', FLAKE('#F1D99A', 34), 'ZIMOWA', 'Herbata zimowa', 'smakuje jak święta w filiżance')}
${prodScene(8.0, 12.6, 'jesienna', LEAF('#F1D99A', 34), 'JESIENNA', 'Herbata jesienna', 'owocowo, kwiatowo, rozgrzewająco')}
${endScene(12.6, DURATION)}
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
const brrr=document.getElementById('brrr');
// "dzwonienie": wygasające drganie po każdym RING
function ring(t,k){let a=0;for(const r of RINGS){const d=t-r;if(d>=0&&d<3)a+=Math.exp(-d*1.6)*Math.sin(d*11*k)}return a}
function fx(el,p,type){
  const e=easeOut(p), b=back(p);
  let o=clamp(p*1.6), tr='';
  switch(type){
    case 'up': tr='translateY('+(56*(1-e))+'px)'; break;
    case 'down': tr='translateY('+(-46*(1-e))+'px)'; break;
    case 'pop': tr='scale('+(0.6+0.4*b)+')'; break;
    case 'card': tr='translateY('+(90*(1-e))+'px) scale('+(0.9+0.1*e)+')'; o=clamp(p*2); break;
    case 'slam': tr='scale('+(1.7-0.7*e)+')'; o=clamp(p*3); break;
    case 'stamp': tr='scale('+(2.1-1.1*b)+') rotate('+(-8+(8)*e)+'deg)'; o=clamp(p*3); break;
    case 'chip': tr='translateY('+(30*(1-e))+'px) scale('+(0.7+0.3*b)+')'; o=clamp(p*2.5); break;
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
    sc.querySelectorAll('.kb').forEach(im=>{const p=clamp(L/4.6);im.style.transform='scale('+(1.13-0.1*p)+') translateY('+(-14*p)+'px)'});
    sc.querySelectorAll('[data-glow]').forEach(g=>{g.style.opacity=(clamp((L-0.4)/0.6)*(0.6+0.4*Math.sin(L*2.6))).toFixed(3)});
    sc.querySelectorAll('[data-bob]').forEach(a=>{a.style.display='inline-block';a.style.transform='translateY('+(Math.abs(Math.sin(L*4))*-10).toFixed(1)+'px)'});
  });
  // "Brrr…" – dreszcze, potem się uspokaja
  if(brrr){const k=clamp(1-(t-1.0)/0.8);brrr.style.transform='translate('+(Math.sin(t*61)*7*k).toFixed(1)+'px,'+(Math.cos(t*47)*4*k).toFixed(1)+'px) rotate('+(Math.sin(t*39)*1.6*k).toFixed(2)+'deg)'}
};
renderAt(0);
</script></body></html>`;

(async () => {
  const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || 'chrome' });
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.setContent(REEL_HTML, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  // okładka = plansza końcowa (obie herbaty + cena)
  await page.evaluate(t => renderAt(t), 16.6);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_HERBATY_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
  console.log('okładka OK');

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    for (const t of [0.0, 0.4, 1.2, 1.9, 2.6, 3.2, 3.7, 4.3, 5.2, 7.0, 8.4, 9.6, 11.8, 12.9, 13.6, 14.6, 16.6]) {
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
    path.join(OUT, 'ROLKA_HERBATY_ZIMOWA_JESIENNA_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
