// Renderiza uma lista de HTMLs locais em PNG com um só navegador. Uso: node render-lote.cjs lista.json
// lista.json: [{ "html": "/caminho.html", "png": "/saida.png", "w": 290, "h": 260, "s": 2, "omit": true }]
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const lista = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  for (const it of lista) {
    const p = await b.newPage({ viewport: { width: it.w, height: it.h }, deviceScaleFactor: it.s || 1 });
    await p.goto('file://' + it.html);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(120);
    await p.screenshot({ path: it.png, omitBackground: !!it.omit });
    await p.close();
    process.stdout.write('.');
  }
  await b.close();
  process.stdout.write('\n');
})();
