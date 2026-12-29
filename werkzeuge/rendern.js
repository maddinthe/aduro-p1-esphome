// Aufruf im Ordner docs/bilder: node ../../werkzeuge/rendern.js datei.svg  (braucht Playwright)
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const svg = fs.readFileSync(process.argv[2], 'utf8');
  const [, w, h] = svg.match(/width="(\d+)" height="(\d+)"/);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 2 });
  await p.setContent('<body style="margin:0">' + svg);
  await p.screenshot({ path: process.argv[2].replace('.svg', '.png') });
  await b.close();
})();
