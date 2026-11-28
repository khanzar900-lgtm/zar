const { chromium } = require('playwright');
(async () => {
  const [,, mode, ...names] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1587, height: 1123 }, deviceScaleFactor: 1 });
  if (mode === 'pdf') {
    await p.goto('file://' + process.cwd() + '/out/set.html');
    await p.pdf({ path: 'out/The_Arc_R1.pdf', width: '420mm', height: '297mm', printBackground: true });
  } else {
    for (const n of names) {
      await p.goto('file://' + process.cwd() + '/out/' + n + '.svg');
      await p.screenshot({ path: 'out/' + n + '.png' });
    }
  }
  await b.close();
})();
