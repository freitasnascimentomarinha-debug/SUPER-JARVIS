import { createRequire } from 'node:module'; import { execSync } from 'node:child_process';
const pw = createRequire(execSync('npm root -g',{encoding:'utf8'}).trim()+'/')('playwright');
const [,, html, out] = process.argv;
const b = await pw.chromium.launch(); const p = await b.newPage();
await p.goto('file://' + html); 
await p.pdf({ path: out, format: 'A4', margin: { top: '22mm', bottom: '18mm', left: '20mm', right: '20mm' }, displayHeaderFooter: true,
  headerTemplate: '<div style="font-size:8px;width:100%;text-align:right;padding-right:20mm;color:#555">Marinha do Brasil · COpAb · SISFERIAS 3.0.6 – Documentação do Sistema</div>',
  footerTemplate: '<div style="font-size:8px;width:100%;text-align:right;padding-right:20mm;color:#555"><span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
await b.close();
