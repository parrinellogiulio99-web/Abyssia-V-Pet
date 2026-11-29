// Stampa un HTML in PDF A4 con Chromium (Playwright preinstallato). Uso: node stampa_pdf.js in.html out.pdf
const { chromium } = require('playwright');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + inp, { waitUntil: 'load', timeout: 0 });
  await page.pdf({
    path: out, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7pt;width:100%;text-align:right;padding-right:16mm;color:#777">3D6 ABYSSIS — Edizione LB2</div>',
    footerTemplate: '<div style="font-size:7.5pt;width:100%;text-align:center;color:#555"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' }, timeout: 0, outline: true, tagged: true,
  });
  await browser.close();
})();
