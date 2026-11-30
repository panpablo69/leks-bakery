// Renderuje materiały do katalogu nadrzędnego. Uruchom: node render.js
const {chromium} = require('playwright');
const path = require('path');
const OUT = path.resolve(__dirname, '..');
const url = f => 'file://' + path.join(__dirname, f);
const MM = 96 / 25.4;
(async () => {
  const b = await chromium.launch();
  const shot = async (file, vw, vh, dsf, out, clip) => {
    const p = await b.newPage({viewport: {width: vw, height: vh}, deviceScaleFactor: dsf});
    await p.goto(url(file)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const png = out.endsWith('.png');
    await p.screenshot({path: out, type: png ? 'png' : 'jpeg', ...(png ? {} : {quality: 95}), clip});
    await p.close();
  };
  const pdf = async (file, out) => {
    const p = await b.newPage(); await p.goto(url(file));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await p.pdf({path: out, printBackground: true, preferCSSPageSize: true}); await p.close();
  };
  // TV 4K + FHD, FB (2x -> zmniejszane w post.py)
  await shot('ekran_tv.html', 1920, 1080, 2, `${OUT}/EKRAN_TV_4K_3840x2160_ZBIORCZA_3W1.jpg`);
  await shot('facebook.html', 1080, 1080, 2, `${__dirname}/_fb_2x.png`);
  // druk
  for (const [f, w, h, bl, prevW, name] of [
    ['ulotka_a6.html', 105, 148, 3, 1240, 'ULOTKA_A6'],
    ['plakat_a3.html', 297, 420, 3, 3508, 'PLAKAT_A3']]) {
    await pdf(f, `${OUT}/${name}_DRUK_ZE_SPADAMI_3MM_ZBIORCZA_3W1.pdf`);
    const W = (w + 2*bl) * MM, H = (h + 2*bl) * MM, dsf = prevW / (w * MM);
    await shot(f, Math.ceil(W), Math.ceil(H), dsf, `${OUT}/${name}_PODGLAD_ZBIORCZA_3W1.jpg`,
      {x: bl*MM, y: bl*MM, width: w*MM, height: h*MM});
  }
  await b.close();
})();
