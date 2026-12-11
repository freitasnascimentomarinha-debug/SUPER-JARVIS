import path from 'node:path';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
const ROOT = '/home/user/SISFERIAS';
const { startServer, ADMIN_PASSWORD } = await import(path.join(ROOT, 'tests/helpers.mjs'));
const pw = createRequire(path.join(execSync('npm root -g', { encoding: 'utf8' }).trim(), '/'))('playwright');
const OUT = process.argv[2];
const srv = await startServer({ env: { BCRYPT_COST: '4' } });
const browser = await pw.chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1440, height: 800 }, deviceScaleFactor: 2, locale: 'pt-BR' });
const p = await ctx.newPage();
await p.goto(srv.base); await p.waitForSelector('text=Entrar');
await p.fill('input[type=text]', 'admin'); await p.fill('input[type=password]', ADMIN_PASSWORD);
await p.click('button[type=submit]'); await p.waitForTimeout(1500);
await p.evaluate(async (pw) => { await fetch('/api/auth/password', { method: 'POST', headers: { 'X-Requested-With': 'sisferias', 'Content-Type': 'application/json' }, body: JSON.stringify({ current_password: pw, password: 'Admin@Teste26' }) }); }, ADMIN_PASSWORD);
await p.goto(srv.base + '/#/home').catch(()=>{}); await p.reload(); await p.waitForTimeout(1500);
for (const w of [1024, 1280, 1366, 1440, 1600, 1920]) {
  await p.setViewportSize({ width: w, height: 800 }); await p.waitForTimeout(400);
  const r = await p.evaluate(() => {
    const h = document.querySelector('header > div'); const kids = [...h.children];
    const boxes = kids.map(k => { const b = k.getBoundingClientRect(); return { l: Math.round(b.left), r: Math.round(b.right), vis: getComputedStyle(k).display !== 'none' }; });
    const nav = h.querySelector('nav'); const ov = nav && getComputedStyle(nav).display !== 'none' ? nav.scrollWidth > nav.clientWidth + 1 : false;
    return { boxes, navOverflow: ov, url: location.href };
  });
  const vis = r.boxes.filter(b => b.vis);
  let overlap = false; for (let i = 1; i < vis.length; i++) if (vis[i].l < vis[i-1].r) overlap = true;
  console.log(w, JSON.stringify(vis), 'sobrepoe=' + overlap, 'navOverflow=' + r.navOverflow);
  await p.screenshot({ path: `${OUT}/cab-${w}.png`, clip: { x: 0, y: 0, width: w, height: 90 } });
}
await browser.close(); await srv.stop();
