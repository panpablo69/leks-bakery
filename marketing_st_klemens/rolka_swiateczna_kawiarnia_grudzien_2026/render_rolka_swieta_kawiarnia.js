// Rolka "St Klemens w świątecznej szacie" – szybki spacer po kawiarni (grudzień 2026, publikacja na FB)
// Materiał: 4 klipy z WhatsAppa od p. Jarosława Króla (10.12.2026) – zdjecia_zrodlowe/ (poza repo).
// Koncept: hook-pytanie "Widzieliście już St Klemens w świątecznej szacie?" → szybka "lista obecności"
//   (Choinka ✓ Prezenty ✓ Świąteczne menu ✓ Świeże wypieki ✓ Ciasta i desery ✓ Nowości tygodnia ✓)
//   → "Brakuje tylko Ciebie" → plansza końcowa z akcją: udostępnij rolkę, pokaż w kawiarni, odbierz słodki upominek.
// Cięcia leżą na siatce 0,5 s (120 uderzeń/min) – muzykę dodaje się w aplikacji.
// Uruchom z folderu leks-bakery:
//   node "marketing_st_klemens/rolka_swiateczna_kawiarnia_grudzien_2026/render_rolka_swieta_kawiarnia.js" [frames_dir]
// ONLY_PREVIEW=1 → tylko podgląd nakładki (preview_*.png) na szarym tle, bez wideo.
// FFMPEG=<ścieżka do ffmpeg> (np. z imageio_ffmpeg), PW_CHANNEL=chrome (domyślnie).
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const OUT = __dirname;
const SRC = path.join(OUT, 'zdjecia_zrodlowe');
const FRAMES = process.argv[2] || path.join(OUT, '_frames');
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const FPS = 30;
const NAME = 'ROLKA_SWIETA_KAWIARNIA';

// ---------- montaż: [plik, start w źródle (s), długość w rolce (s), prędkość, zoom: 'in' | 'out', rozmycie] ----------
const A = 'a_gablota_wypieki.mp4', C = 'c_menu_choinki.mp4', D = 'd_spacer_po_kawiarni.mp4';
const SEGS = [
  [D, 0.15, 2.0, 1, 'in'],    //  0,0  szyld St Klemens (hook)
  [D, 7.95, 1.0, 1, 'in'],    //  2,0  choinka – góra
  [D, 9.45, 1.0, 1, 'out'],   //  3,0  prezenty pod choinką
  [C, 0.40, 1.0, 1, 'in'],    //  4,0  menu Gofry/Tosty + papierowe choinki
  [D, 10.60, 1.0, 1, 'in'],   //  5,0  wypieki z czerwoną zawieszką
  [A, 0.30, 0.5, 1.5, 'out'], //  6,0  przejazd po gablocie
  [D, 18.40, 1.0, 1, 'in'],   //  6,5  ciasta
  [D, 13.20, 0.5, 1, 'out'],  //  7,5  lada – desery, kanapki
  [D, 5.35, 1.0, 1, 'in'],    //  8,0  tablica kredowa
  [D, 2.70, 1.5, 1, 'in'],    //  9,0  stoliki
  [D, 7.95, 4.5, 0.5, 'in', true], // 10,5  tło planszy końcowej: choinka, zwolniona i rozmyta
];
const CUTS = []; { let t = 0; for (const s of SEGS) { CUTS.push(t); t += s[2]; } }
const DURATION = SEGS.reduce((a, s) => a + s[2], 0); // 15,0 s
const T_END = CUTS[CUTS.length - 1];

const FONTS = `@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700;1,800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');`;
function rnd(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

const PIN = `<svg width="40" height="40" viewBox="0 0 24 24" style="display:block"><path fill="#F1D99A" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>`;
const CHECK = `<svg viewBox="0 0 24 24" width="62" height="62" style="display:block"><path d="M5 12.5l4.6 4.6L19 7.6" stroke="#FBF3E4" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const GIFT = `<svg viewBox="0 0 64 64" width="70" height="70" style="display:block"><rect x="8" y="26" width="48" height="30" rx="4" fill="#FBF3E4"/><rect x="4" y="16" width="56" height="13" rx="4" fill="#FBF3E4"/><rect x="27" y="16" width="10" height="40" fill="#D9B25F"/><path d="M32 16c-6-12-20-10-16-2 2 4 10 3 16 2zm0 0c6-12 20-10 16-2-2 4-10 3-16 2z" fill="none" stroke="#D9B25F" stroke-width="4" stroke-linejoin="round"/></svg>`;

// sznur lampek u góry kadru
function lights() {
  const r = rnd(7); let bulbs = '';
  const cols = ['#FFD98A', '#FFF1C2', '#FF8A7A', '#9FE3B8'];
  const y = x => { const t = (x + 20) / 1120; return 40 + 250 * t * (1 - t); };
  for (let i = 0; i <= 15; i++) {
    const x = 30 + i * 68, yy = y(x) + 4, c = cols[i % 4];
    bulbs += `<g class="bulb" data-ph="${(r() * 6.28).toFixed(2)}" data-sp="${(2 + r() * 3).toFixed(2)}" transform="translate(${x} ${yy.toFixed(1)})">
      <circle r="26" fill="${c}" opacity=".35" filter="url(#glow)"/><rect x="-4" y="-10" width="8" height="8" rx="1.5" fill="#3B3222"/><ellipse cx="0" cy="5" rx="8" ry="11" fill="${c}"/></g>`;
  }
  return `<svg class="lights" width="1080" height="240" viewBox="0 0 1080 240"><defs><filter id="glow" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="9"/></filter></defs>
    <path d="M-20 40 Q540 165 1100 40" stroke="#16382B" stroke-width="4" fill="none"/>${bulbs}</svg>`;
}
function snow() {
  const r = rnd(23); let s = '';
  for (let i = 0; i < 70; i++) {
    const size = 5 + r() * 13;
    s += `<i class="fl" data-x="${(r() * 1080).toFixed(0)}" data-y="${(r() * 2100).toFixed(0)}" data-v="${(90 + r() * 170).toFixed(0)}" data-a="${(14 + r() * 30).toFixed(0)}" data-ph="${(r() * 6.28).toFixed(2)}" style="width:${size.toFixed(1)}px;height:${size.toFixed(1)}px;opacity:${(0.45 + r() * 0.5).toFixed(2)};filter:blur(${size > 13 ? 1.6 : 0.3}px)"></i>`;
  }
  return s;
}

const CAPS = [
  [CUTS[1], CUTS[2], 'Choinka'],
  [CUTS[2], CUTS[3], 'Prezenty'],
  [CUTS[3], CUTS[4], 'Świąteczne menu'],
  [CUTS[4], CUTS[6], 'Świeże wypieki'],
  [CUTS[6], CUTS[8], 'Ciasta i desery'],
  [CUTS[8], CUTS[9], 'Nowości tygodnia'],
];

const REEL_HTML = `<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><style>
${FONTS}
*{box-sizing:border-box;margin:0;padding:0}
:root{--pine:#0F3326;--deep:#08201A;--gold:#D9B25F;--gold2:#F1D99A;--berry:#A3192F;--cream:#FBF3E4}
html,body{background:transparent}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Plus Jakarta Sans',sans-serif;color:var(--cream)}
body.pv{background:#7c7c7c}
.abs{position:absolute}
.serif{font-family:'Playfair Display',serif}
.script{font-family:'Great Vibes',cursive;font-weight:400}
.lights{position:absolute;left:0;top:0}
.fl{position:absolute;left:0;top:0;border-radius:50%;background:#fff}
#shade{left:0;right:0;bottom:0;height:1150px;background:linear-gradient(to top,rgba(4,18,13,.86) 0%,rgba(4,18,13,.62) 38%,rgba(4,18,13,0) 100%)}
#topshade{left:0;right:0;top:0;height:330px;background:linear-gradient(to bottom,rgba(4,18,13,.55),rgba(4,18,13,0))}
#flash{inset:0;background:#fff;opacity:0}
/* hook */
#hook{left:0;right:0;top:1010px;text-align:center}
#hook .k{display:inline-block;background:var(--berry);color:var(--cream);font-weight:800;font-size:44px;letter-spacing:5px;padding:16px 40px 18px;border-radius:60px;box-shadow:0 12px 30px rgba(0,0,0,.4)}
#hook .n{font-size:142px;font-weight:900;line-height:1;margin-top:34px;text-shadow:0 6px 30px rgba(0,0,0,.65)}
#hook .s{font-size:148px;line-height:1.05;color:var(--gold2);margin-top:2px;text-shadow:0 6px 26px rgba(0,0,0,.7)}
/* lista obecności */
.cap{left:0;right:0;top:1250px;display:flex;justify-content:center}
.cap .in{display:flex;align-items:center;gap:26px;background:var(--cream);color:var(--pine);border-radius:90px;padding:20px 54px 20px 22px;box-shadow:0 18px 44px rgba(0,0,0,.5);border:5px solid var(--gold)}
.cap .ck{width:104px;height:104px;border-radius:50%;background:var(--berry);display:flex;align-items:center;justify-content:center;flex:none}
.cap b{font-family:'Playfair Display',serif;font-weight:900;font-size:80px;line-height:1.1;white-space:nowrap;padding-bottom:8px}
#you{left:0;right:0;top:1150px;text-align:center}
#you .a{font-size:60px;font-weight:800;letter-spacing:6px;color:var(--gold2);text-shadow:0 4px 18px rgba(0,0,0,.7)}
#you .b{font-size:150px;font-weight:900;font-style:italic;line-height:1.05;margin-top:10px;text-shadow:0 8px 34px rgba(0,0,0,.75)}
/* plansza końcowa */
#end{inset:0;background:radial-gradient(ellipse at 50% 36%,rgba(23,74,56,.80) 0%,rgba(12,45,33,.86) 45%,rgba(5,22,16,.93) 100%);opacity:0}
#end .sub{left:0;right:0;top:318px;text-align:center;font-weight:700;font-size:34px;letter-spacing:9px;color:var(--gold2)}
#end .logo{left:0;right:0;top:366px;text-align:center;font-size:138px;font-weight:800;line-height:1.1}
#end .live{left:0;right:0;top:560px;text-align:center;font-size:150px;line-height:1.1;color:var(--gold2)}
#card{left:80px;right:80px;top:770px;background:var(--cream);border-radius:46px;overflow:hidden;box-shadow:0 26px 70px rgba(0,0,0,.55);border:6px solid var(--gold);color:var(--pine)}
#card .hd{background:var(--berry);color:var(--cream);display:flex;align-items:center;justify-content:center;gap:22px;padding:22px 20px;font-weight:800;font-size:44px;letter-spacing:3px}
#card .rows{padding:26px 40px 32px}
.row{display:flex;align-items:center;gap:30px;padding:17px 0}
.row .nr{width:92px;height:92px;border-radius:50%;background:var(--pine);color:var(--gold2);font-family:'Playfair Display',serif;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center;flex:none;padding-bottom:6px}
.row b{font-family:'Playfair Display',serif;font-weight:800;font-size:54px;line-height:1.12;white-space:nowrap}
.row.hl b{color:var(--berry);font-weight:900}
#addr{left:0;right:0;top:1392px;display:flex;justify-content:center;align-items:center;gap:14px;font-weight:700;font-size:38px}
#more{left:0;right:0;top:1460px;text-align:center;font-weight:600;font-size:28px;letter-spacing:2px;color:rgba(251,243,228,.8)}
</style></head><body>
<div class="abs" id="topshade"></div><div class="abs" id="shade"></div>

<div class="abs" id="hook">
  <div><span class="k" data-in="-0.4">WIDZIELIŚCIE JUŻ</span></div>
  <div class="n serif" data-in="0.1">St Klemens</div>
  <div class="s script" data-in="0.4">w świątecznej szacie?</div>
</div>

${CAPS.map(([a, b, txt]) => `<div class="abs cap" data-a="${a}" data-b="${b}"><div class="in"><div class="ck"><span>${CHECK}</span></div><b>${txt}</b></div></div>`).join('\n')}

<div class="abs" id="you"><div class="a">BRAKUJE TYLKO</div><div class="b serif">Ciebie.</div></div>

<div class="abs" id="end">
  <div class="abs sub" data-e="0.15">CUKIERNIA &amp; KAWIARNIA</div>
  <div class="abs logo serif" data-e="0.15">St Klemens</div>
  <div class="abs live script" data-e="0.4">Zobacz to na żywo!</div>
  <div class="abs" id="card" data-e="0.75">
    <div class="hd">${GIFT}<span>SŁODKI UPOMINEK</span></div>
    <div class="rows">
      <div class="row" data-e="1.15"><div class="nr">1</div><b>Udostępnij tę rolkę</b></div>
      <div class="row" data-e="1.5"><div class="nr">2</div><b>Pokaż ją w kawiarni</b></div>
      <div class="row hl" data-e="1.85"><div class="nr">3</div><b>Odbierz słodki upominek</b></div>
    </div>
  </div>
  <div class="abs" id="addr" data-e="2.3">${PIN}<span>Park Handlowy BIG · Gorzów Wielkopolski</span></div>
  <div class="abs" id="more" data-e="2.5">SZCZEGÓŁY W OPISIE POSTA</div>
</div>

<div id="snow">${snow()}</div>
${lights()}
<div class="abs" id="flash"></div>
<script>
const CUTS=${JSON.stringify(CUTS)}, T_END=${T_END}, T_HOOK_END=${CUTS[1]}, T_YOU=${CUTS[9]};
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const ease=p=>1-Math.pow(1-p,3);
const back=p=>{const c=1.9;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
window.renderAt=function(t){
  // śnieg + lampki
  $$('.fl').forEach(f=>{const d=f.dataset;const y=((+d.y+ +d.v*t)%2100)-90;const x=+d.x+Math.sin(t*1.3+ +d.ph)*+d.a;f.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px)'});
  $$('.bulb').forEach(b=>{b.style.opacity=(0.62+0.38*Math.sin(t*+b.dataset.sp+ +b.dataset.ph)).toFixed(3)});
  // błysk na cięciach
  let fl=0; for(const c of CUTS){ if(c>0 && t>=c) fl=Math.max(fl,0.6*Math.exp(-(t-c)*16)); }
  $('#flash').style.opacity=fl.toFixed(3);
  // hook
  const hk=$('#hook'); hk.style.display=t<T_HOOK_END?'block':'none';
  hk.querySelectorAll('[data-in]').forEach(e=>{const L=t-+e.dataset.in;const p=clamp(L/0.32);
    e.style.opacity=p<=0?0:1; e.style.display='inline-block';
    e.style.transform='translateY('+(60*(1-back(p))).toFixed(1)+'px) scale('+(0.8+0.2*back(p)).toFixed(3)+')';});
  hk.querySelectorAll('.n,.s').forEach(e=>{e.style.display='block'});
  // lista obecności
  $$('.cap').forEach(c=>{const a=+c.dataset.a,b=+c.dataset.b;const on=t>=a&&t<b;c.style.display=on?'flex':'none';if(!on)return;
    const L=t-a,p=clamp(L/0.22);const inn=c.firstElementChild;
    inn.style.transform='scale('+(0.6+0.4*back(p)).toFixed(3)+') rotate('+(-2.5+2.5*p).toFixed(2)+'deg)';
    const q=clamp((L-0.18)/0.2);const ck=inn.querySelector('.ck span');
    ck.style.display='block';ck.style.opacity=q<=0?0:1;ck.style.transform='scale('+(q<=0?0:0.3+0.7*back(q)).toFixed(3)+')';
    inn.querySelector('.ck').style.transform='scale('+(1+0.16*Math.exp(-Math.max(0,L-0.18)*9)*(L>0.18?1:0)).toFixed(3)+')';});
  // "brakuje tylko Ciebie"
  const you=$('#you');const onY=t>=T_YOU&&t<T_END;you.style.display=onY?'block':'none';
  if(onY){const L=t-T_YOU;const p1=clamp(L/0.25),p2=clamp((L-0.3)/0.3);
    you.querySelector('.a').style.opacity=p1;you.querySelector('.a').style.transform='translateY('+(30*(1-ease(p1))).toFixed(1)+'px)';
    const b=you.querySelector('.b');b.style.opacity=p2<=0?0:1;b.style.transform='scale('+(0.6+0.4*back(p2)).toFixed(3)+')';}
  // cienie pod napisy (na planszy końcowej zbędne)
  $('#shade').style.opacity=t>=T_END?0:(t<T_HOOK_END||t>=T_YOU?1:0.4);
  // plansza końcowa
  const en=$('#end');const E=t-T_END;en.style.display=E>=0?'block':'none';
  if(E>=0){en.style.opacity=clamp(E/0.25);
    en.querySelectorAll('[data-e]').forEach(e=>{const L=E-+e.dataset.e;const p=clamp(L/0.35);
      e.style.opacity=clamp(L/0.2);
      const isRow=e.classList.contains('row');
      e.style.transform=isRow?'translateX('+(-70*(1-ease(p))).toFixed(1)+'px)':'translateY('+(46*(1-back(p))).toFixed(1)+'px)';});
    // puls nagrody
    const hl=en.querySelector('.row.hl .nr');const L3=E-2.2;hl.style.transform='scale('+(1+(L3>0?0.14*Math.abs(Math.sin(L3*3.2))*Math.exp(-L3*0.5):0)).toFixed(3)+')';
    hl.style.background='#A3192F';hl.style.color='#FBF3E4';}
};
renderAt(0);
</script></body></html>`;

function buildVideo() {
  const args = ['-y', '-v', 'error', '-stats'];
  const chains = [];
  SEGS.forEach(([file, ss, dur, speed, zoom, blur], i) => {
    args.push('-ss', String(ss), '-t', String(dur * speed + 0.2), '-i', path.join(SRC, file));
    const z = zoom === 'in' ? `(1.03+0.09*t/${dur})` : `(1.12-0.09*t/${dur})`;
    chains.push(`[${i}:v]setpts=(PTS-STARTPTS)/${speed},fps=${FPS},scale=w='2*trunc(540*${z})':h=-2:eval=frame:flags=lanczos,crop=1080:1920,setsar=1,` +
      (blur ? 'gblur=sigma=14,eq=saturation=1.1:brightness=-0.03' : 'unsharp=5:5:0.7:5:5:0.0,eq=saturation=1.14:contrast=1.05') +
      `,trim=duration=${dur},setpts=PTS-STARTPTS,format=yuv420p[v${i}]`);
  });
  const n = SEGS.length;
  args.push('-framerate', String(FPS), '-i', path.join(FRAMES, 'o%04d.png'));
  args.push('-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100');
  const fc = chains.join(';') + ';' + SEGS.map((_, i) => `[v${i}]`).join('') + `concat=n=${n}:v=1:a=0[base];[base][${n}:v]overlay=0:0:format=auto,format=yuv420p[out]`;
  const mp4 = path.join(OUT, `${NAME}_1080x1920.mp4`);
  args.push('-filter_complex', fc, '-map', '[out]', '-map', `${n + 1}:a`, '-t', String(DURATION), '-r', String(FPS),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '4800k', '-bufsize', '9600k', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', mp4);
  execFileSync(FFMPEG, args, { stdio: 'inherit' });
  console.log('mp4 OK');
  // okładka = plansza końcowa (komplet informacji)
  execFileSync(FFMPEG, ['-y', '-v', 'error', '-ss', String(DURATION - 0.5), '-i', mp4, '-frames:v', '1', '-q:v', '2',
    path.join(OUT, `${NAME}_OKLADKA_1080x1920.jpg`)], { stdio: 'inherit' });
  console.log('okładka OK');
}

(async () => {
  fs.mkdirSync(FRAMES, { recursive: true });
  if (process.env.ONLY_VIDEO) { buildVideo(); return; }
  const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || 'chrome' });
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.setContent(REEL_HTML, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  if (process.env.ONLY_PREVIEW) {
    await page.evaluate(() => document.body.classList.add('pv'));
    const times = process.env.PREVIEW_T ? process.env.PREVIEW_T.split(',').map(Number) : [0.2, 1.5, 2.1, 2.6, 4.5, 8.5, 9.9, 11.5, 14.5];
    for (const t of times) {
      await page.evaluate(t => renderAt(t), t);
      await page.screenshot({ path: path.join(FRAMES, `preview_${t.toFixed(1)}.png`) });
    }
    await browser.close(); return;
  }
  const N = Math.round(DURATION * FPS);
  for (let i = 0; i < N; i++) {
    await page.evaluate(t => renderAt(t), i / FPS);
    await page.screenshot({ path: path.join(FRAMES, `o${String(i).padStart(4, '0')}.png`), omitBackground: true });
    if (i % 60 === 0) console.log(`klatka ${i}/${N}`);
  }
  await browser.close();
  buildVideo();
})();
