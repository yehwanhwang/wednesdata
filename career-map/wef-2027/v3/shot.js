// usage: node shot.js scale file1.html [file2.html ...]  -> same name .png
const { chromium } = require('playwright');
(async () => {
  const [scale, ...files] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const f of files) {
    const p = await b.newPage({ deviceScaleFactor: Number(scale), viewport: { width: 1200, height: 800 } });
    await p.goto('file://' + f);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const el = await p.$('#c');
    await el.screenshot({ path: f.replace(/\.html$/, '.png') });
    await p.close();
  }
  await b.close();
})();
