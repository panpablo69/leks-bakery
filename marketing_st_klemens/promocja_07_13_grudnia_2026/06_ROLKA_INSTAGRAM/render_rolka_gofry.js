// Rolka "Gofry na wytrawnie" – St Klemens, promocja 07.12–13.12.2026
// Gofr Camembert & Prosciutto i Gofr Mozzarella & Pomodoro: 19,00 zł (zamiast 25,00 zł*)
// Koncept: "Grudzień w skrócie" – lista słodkości odhaczana po kolei → "Masz już dość słodkiego?"
// → gofry na wytrawnie, taniej o 6 zł. Tło jak w rolce z herbatami: girlanda, dzwoneczki, bombki, świerk, śnieg.
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/promocja_07_13_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_gofry.js" [frames_dir]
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
const DURATION = 19.0;
// momenty "dzwonienia" dzwoneczków = zmiany scen
const RINGS = [0.0, 3.8, 5.6, 10.0, 14.4];

const b64 = f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(PHOTOS, f)).toString('base64');
const IMG = { camembert: b64('gofr_camembert.jpg'), mozzarella: b64('gofr_mozzarella.jpg') };
const LEGAL = 'Promocja obowiązuje od 7 do 13 grudnia 2026 lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni (przed obniżką)';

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

/* lista grudniowa (hook) */
.list{position:absolute;left:170px;top:420px;width:740px;padding:36px 54px 40px;border-radius:26px;color:#3A1A08;
  background:linear-gradient(170deg,#FFF9EE 0%,#F3E6CC 100%);border:5px solid var(--gold);box-shadow:0 0 0 4px rgba(142,31,51,.85),0 30px 70px rgba(0,0,0,.55)}
.list h3{font-family:'Great Vibes',cursive;font-weight:400;font-size:84px;line-height:1;color:#8E1F33;text-align:center;margin-bottom:18px}
.row{position:relative;display:flex;align-items:center;gap:26px;height:84px;font-size:44px;font-weight:700}
.row+.row{border-top:2px dashed rgba(169,119,43,.4)}
.box{position:relative;flex:none;width:50px;height:50px;border-radius:10px;border:4px solid #8E1F33;background:#FFFDF7}
.box svg{position:absolute;left:-6px;top:-14px;overflow:visible}
.txt{position:relative;white-space:nowrap}
.strk{position:absolute;left:-6px;top:54%;height:5px;border-radius:3px;background:#8E1F33;width:0}
.row.last{font-family:'Great Vibes',cursive;font-weight:400;font-size:70px;color:#8E1F33}
.row.last .box{border-color:#C9963A;background:#FFF3D6}
/* medal z ceną promocyjną */
.medal .was{position:relative;font-size:25px;font-weight:700;color:rgba(251,243,228,.88);margin-bottom:4px;white-space:nowrap}
.medal .was .strike{position:absolute;left:-4px;top:52%;height:4px;background:#F1D99A;border-radius:2px;width:0}
.save{display:inline-flex;align-items:center;gap:12px;border-radius:999px;padding:14px 38px;font-weight:800;letter-spacing:4px;color:#3A1A08;
  background:linear-gradient(160deg,#FBE6B0 0%,#E6C06A 55%,#C9963A 100%);border:3px solid #FFF6E2;box-shadow:0 14px 34px rgba(0,0,0,.45)}
`;

const ING = {
  camembert: [['#F3E9D2', 'camembert'], ['#E8907E', 'prosciutto'], ['#4E9A3C', 'rukola'], ['#B07A3A', 'orzechy włoskie'], ['#A3142E', 'konfitura']],
  mozzarella: [['#FBF8F0', 'mozzarella'], ['#E0301E', 'pomidor'], ['#4E9A3C', 'rukola'], ['#4A2A1A', 'krem balsamiczny'], ['#D9B880', 'słonecznik']],
};

const CARD = { left: 222, top: 470, w: 636, h: 848 };
const CHECK = (c = '#8E1F33') => `<svg width="66" height="66" viewBox="0 0 66 66"><path class="ck" d="M10 36 L26 52 L58 10" fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="80" stroke-dashoffset="80"/></svg>`;
const STAR = `<svg width="66" height="66" viewBox="0 0 24 24" style="left:-8px;top:-8px"><path class="ck" d="M12 1.8l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.7-6.2 3.7 1.6-7L2 9l7.1-.6z" fill="#E6B84F" stroke="#9A6A1F" stroke-width="1" opacity="0"/></svg>`;
const WAFFLE = (s = 150) => {
  let cells = '';
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) cells += `<rect x="${14 + j * 19}" y="${14 + i * 19}" width="15" height="15" rx="3" fill="rgba(122,76,20,.45)"/>`;
  return `<svg viewBox="0 0 100 100" width="${s}" height="${s}" style="display:block;filter:drop-shadow(0 12px 18px rgba(0,0,0,.45))"><defs><linearGradient id="wg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F9DB94"/><stop offset=".6" stop-color="#E0A649"/><stop offset="1" stop-color="#B57A26"/></linearGradient></defs>
    <rect x="6" y="6" width="88" height="88" rx="16" fill="url(#wg)" stroke="#9A6420" stroke-width="2"/>${cells}</svg>`;
};

const SWEETS = [['pierniczki', 0.45], ['makowiec', 0.75], ['sernik', 1.05], ['czekoladki z kalendarza', 1.35]];

const hookScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-nofadein="1">
  <div class="abs c" style="top:300px;font-size:46px;font-weight:800;letter-spacing:7px;color:var(--gold2)" data-in="-0.3" data-fx="down">GRUDZIEŃ W SKRÓCIE:</div>
  <div class="list" data-in="-0.3" data-fx="pop">
    <h3>Lista smaków</h3>
    ${SWEETS.map(([t, at]) => `<div class="row" data-check="${at}"><span class="box">${CHECK()}</span><span class="txt">${t}<i class="strk"></i></span></div>`).join('')}
    <div class="row last" data-check="2.85" data-in="2.25" data-fx="up"><span class="box">${STAR}</span><span class="txt">coś wytrawnego?</span></div>
  </div>
  <div class="abs c serif" style="top:1150px;font-size:80px;font-weight:800;font-style:italic;color:var(--gold)" data-in="1.75" data-fx="slam" data-d="0.3">Masz już dość słodkiego?</div>
</section>`;

const twistScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}">
  <div class="abs" style="left:465px;top:470px" data-in="0" data-fx="spin">${WAFFLE(150)}</div>
  <div class="abs c" style="top:690px;font-size:52px;font-weight:700" data-in="0.15" data-fx="up">W tym tygodniu</div>
  <div class="abs c serif" style="top:762px;font-size:150px;font-weight:900;line-height:1" data-in="0.3" data-fx="pop">gofry</div>
  <div class="abs c script gold" style="top:916px;font-size:140px;line-height:1" data-in="0.5" data-fx="up">na wytrawnie</div>
  <div class="abs c" style="top:1130px" data-in="0.85" data-fx="stamp"><span class="save" style="font-size:36px">TANIEJ O 6 ZŁ · 7–13.12</span></div>
</section>`;

const prodScene = (s, e, key, nr, name, sub) => `
<section class="scene" data-s="${s}" data-e="${e}" data-prod="1">
  <div class="abs c" style="top:196px" data-in="0.05" data-fx="down"><span class="pill" style="font-size:28px;padding:12px 32px 12px 26px">GOFR NA WYTRAWNIE · ${nr}/2</span></div>
  <h2 class="abs c serif" style="top:258px;font-size:78px;font-weight:800;line-height:1.05;white-space:nowrap" data-in="0.15" data-fx="up">${name}</h2>
  <div class="abs c script gold" style="top:356px;font-size:64px;line-height:1" data-in="0.3" data-fx="up">${sub}</div>
  <div class="halo" style="left:${CARD.left - 60}px;top:${CARD.top - 60}px;width:${CARD.w + 120}px;height:${CARD.h + 120}px" data-glow="1"></div>
  <div class="abs" style="left:${CARD.left}px;top:${CARD.top}px;width:${CARD.w}px;height:${CARD.h}px" data-in="0" data-fx="card" data-d="0.6">
    <div class="card" style="inset:0"><img class="kb" src="${IMG[key]}" style="transform-origin:50% 56%"></div>
    <div class="medal" style="right:-74px;bottom:-62px;width:250px;height:250px" data-in="0.95" data-fx="stamp">
      <div class="was">25,00 zł*<i class="strike" data-strike="1.45"></i></div><b data-in="1.6" data-fx="pop" data-d="0.35">19,00</b><span>zł</span></div>
  </div>
  <div class="chips" style="top:1392px">
    ${ING[key].map(([c, t], i) => `<span class="chip" data-in="${(1.4 + i * 0.2).toFixed(2)}" data-fx="chip"><i style="background:${c}"></i>${t}</span>`).join('')}
  </div>
</section>`;

const endCol = (x, key, name, d, pos) => `
  <div class="ring" style="left:${x + 65}px;top:548px;width:330px;height:330px" data-in="${d}" data-fx="pop"><img src="${IMG[key]}" style="${pos}"></div>
  <div class="abs" style="left:${x}px;width:460px;top:904px;text-align:center" data-in="${d + 0.15}" data-fx="up">
    <div class="serif" style="font-size:36px;font-weight:800;white-space:nowrap">${name}</div>
    <div class="tagp" style="margin-top:14px;padding:8px 30px 12px;border-radius:20px"><b class="serif" style="font-size:66px;font-weight:900;line-height:1">19,00</b><span style="font-weight:800;font-size:30px">zł</span></div>
    <div style="font-size:24px;font-weight:600;margin-top:10px;color:rgba(251,243,228,.82)">zamiast <span style="text-decoration:line-through;text-decoration-thickness:2px">25,00 zł</span>*</div>
  </div>`;

const endScene = (s, e) => `
<section class="scene" data-s="${s}" data-e="${e}" data-noout="1">
  <div class="abs c serif" style="top:226px;font-size:92px;font-weight:800;letter-spacing:2px" data-in="0.05" data-fx="down">St Klemens</div>
  <div class="abs c" style="top:340px;font-size:26px;font-weight:700;letter-spacing:9px;color:var(--gold)" data-in="0.15" data-fx="fade">CUKIERNIA &amp; KAWIARNIA</div>
  <div class="abs c script gold" style="top:392px;font-size:92px;line-height:1.1" data-in="0.3" data-fx="up">Gofry na wytrawnie</div>
  ${endCol(65, 'camembert', 'Camembert &amp; Prosciutto', 0.45, 'transform:scale(1.45);transform-origin:52% 50%')}
  ${endCol(555, 'mozzarella', 'Mozzarella &amp; Pomodoro', 0.6, 'transform:scale(1.45);transform-origin:52% 52%')}
  <div class="abs c" style="top:1168px" data-in="1.0" data-fx="pop"><span class="pill" style="font-size:30px;padding:14px 38px">7–13 GRUDNIA · TANIEJ O 6 ZŁ</span></div>
  <div class="abs c" style="top:1262px;font-size:40px;font-weight:800;display:flex;justify-content:center;align-items:center;gap:10px" data-in="1.25" data-fx="up">Camembert czy mozzarella? Napisz w komentarzu <span data-bob="1">${ARROW('#F1D99A', 40)}</span></div>
  <div class="abs c" style="top:1338px;display:flex;justify-content:center;align-items:center;gap:12px;font-size:29px;font-weight:800;letter-spacing:2px" data-in="1.4" data-fx="fade">${PIN('#D9B25F', 34)}PARK HANDLOWY BIG · GORZÓW WLKP.</div>
  <div class="abs c" style="top:1398px;font-size:22px;font-weight:500;line-height:1.5;color:rgba(251,243,228,.75)" data-in="1.5" data-fx="fade">${LEGAL}</div>
</section>`;

const REEL_HTML = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>
${bokeh(16)}
<div class="vign"></div>
${snow(48)}
${firs()}
${garland()}
${hookScene(0, 3.8)}
${twistScene(3.8, 5.6)}
${prodScene(5.6, 10.0, 'camembert', 1, 'Camembert &amp; Prosciutto', 'kremowo, słono, z nutą słodyczy')}
${prodScene(10.0, 14.4, 'mozzarella', 2, 'Mozzarella &amp; Pomodoro', 'po włosku, w samym środku grudnia')}
${endScene(14.4, DURATION)}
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
    case 'pop': tr='scale('+(0.6+0.4*b)+')'; break;
    case 'card': tr='translateY('+(90*(1-e))+'px) scale('+(0.9+0.1*e)+')'; o=clamp(p*2); break;
    case 'slam': tr='scale('+(1.7-0.7*e)+')'; o=clamp(p*3); break;
    case 'stamp': tr='scale('+(2.1-1.1*b)+') rotate('+(-8+(8)*e)+'deg)'; o=clamp(p*3); break;
    case 'chip': tr='translateY('+(30*(1-e))+'px) scale('+(0.7+0.3*b)+')'; o=clamp(p*2.5); break;
    case 'spin': tr='rotate('+(-200*(1-e))+'deg) scale('+(0.3+0.7*b)+')'; o=clamp(p*3); break;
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
    sc.querySelectorAll('.kb').forEach(im=>{const p=clamp(L/4.4);im.style.transform='scale('+(1.42-0.1*p)+') translateY('+(-10*p)+'px)'});
    sc.querySelectorAll('[data-glow]').forEach(g=>{g.style.opacity=(clamp((L-0.4)/0.6)*(0.6+0.4*Math.sin(L*2.6))).toFixed(3)});
    sc.querySelectorAll('[data-bob]').forEach(a=>{a.style.display='inline-block';a.style.transform='translateY('+(Math.abs(Math.sin(L*4))*-10).toFixed(1)+'px)'});
  });
  // lista: odhaczanie (ptaszek się rysuje, potem przekreślenie pozycji)
  document.querySelectorAll('[data-check]').forEach(r=>{
    const at=+r.dataset.check, p=clamp((t-at)/0.16), q=easeOut(clamp((t-at-0.12)/0.18));
    const ck=r.querySelector('.ck');
    if(ck.tagName==='path'&&ck.getAttribute('stroke-dasharray')){ck.style.strokeDashoffset=(80*(1-p)).toFixed(1)}
    else{ck.style.opacity=p.toFixed(2);ck.style.transformOrigin='12px 12px';ck.style.transform='scale('+(0.4+0.6*back(p))+') rotate('+(-60*(1-p))+'deg)'}
    const st=r.querySelector('.strk'); if(st) st.style.width=(q*106)+'%';
    if(st) r.querySelector('.txt').style.opacity=(1-0.45*q).toFixed(2);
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

  // okładka = plansza końcowa (obie herbaty + cena)
  await page.evaluate(t => renderAt(t), 18.4);
  await page.screenshot({ path: path.join(OUT, 'ROLKA_GOFRY_OKLADKA_1080x1920.jpg'), type: 'jpeg', quality: 93 });
  console.log('okładka OK');

  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_PREVIEW) {
    for (const t of [0.0, 0.6, 1.2, 1.9, 2.6, 3.3, 4.2, 4.8, 6.0, 7.2, 9.4, 11.5, 13.6, 15.0, 16.0, 18.4]) {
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
    path.join(OUT, 'ROLKA_GOFRY_NA_WYTRAWNIE_1080x1920.mp4')], { stdio: 'inherit' });
  console.log('mp4 OK');
})();
