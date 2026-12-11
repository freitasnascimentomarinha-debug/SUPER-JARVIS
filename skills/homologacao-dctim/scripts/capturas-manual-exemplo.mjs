// Sobe o SISFERIAS com dados FICTÍCIOS e tira as capturas de tela do Manual do Usuário.
// Uso: node capturas.mjs <pasta-de-saida>
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';

const ROOT = '/home/user/SISFERIAS';
const { startServer, ADMIN_PASSWORD } = await import(path.join(ROOT, 'tests/helpers.mjs'));
const pw = createRequire(path.join(execSync('npm root -g', { encoding: 'utf8' }).trim(), '/'))('playwright');
const OUT = process.argv[2];
fs.mkdirSync(OUT, { recursive: true });
const AV = path.join(path.dirname(new URL(import.meta.url).pathname), 'avatares');
const foto = (i) => `data:image/jpeg;base64,${fs.readFileSync(path.join(AV, `a${i}.jpg`)).toString('base64')}`;

const srv = await startServer({ env: { BCRYPT_COST: '4' } });
const browser = await pw.chromium.launch();
const W = { width: 1440, height: 900 };

async function session() {
  const ctx = await browser.newContext({ viewport: W, deviceScaleFactor: 1.5, locale: 'pt-BR', timezoneId: 'America/Sao_Paulo' });
  const page = await ctx.newPage();
  page.on('dialog', d => d.accept());
  return page;
}
const api = (page, method, p, body) => page.evaluate(async ({ method, p, body }) => {
  const r = await fetch('/api' + p, { method, headers: { 'X-Requested-With': 'sisferias', ...(body ? { 'Content-Type': 'application/json' } : {}) }, body: body ? JSON.stringify(body) : undefined });
  let data = null; try { data = await r.json(); } catch {}
  return { status: r.status, data };
}, { method, p, body });
async function login(page, id, pass) {
  await page.goto(srv.base); await page.waitForSelector('text=Entrar');
  await page.fill('input[type=text]', id); await page.fill('input[type=password]', pass);
  await page.click('button[type=submit]'); await page.waitForTimeout(1500);
}
const shot = async (page, name, opts = {}) => { await page.waitForTimeout(opts.wait ?? 700); await page.screenshot({ path: path.join(OUT, `${name}.png`), fullPage: !!opts.full, clip: opts.clip }); console.log('captura', name); };
const nav = async (page, label) => { await page.click(`header >> text=${label}`); await page.waitForTimeout(1200); };

// ---------------------------------------------------------------- dados fictícios
const P = (s, e, nup) => ({ startDate: s, endDate: e, days: Math.round((Date.parse(e) - Date.parse(s)) / 86400000) + 1, ...(nup ? { nup } : {}) });
let n = 300;
const NUP = () => `62012.000${n++}/2026-${String(10 + (n % 80)).padStart(2, '0')}`;
const PEOPLE = [
  { name: 'Rafael Amostra Teixeira', war: 'TEIXEIRA', cat: 'praca', rank: '1SG', sector: '10', parcels: [P('2026-01-05', '2026-01-19', NUP()), P('2026-07-06', '2026-07-20', NUP())] },
  { name: 'Patrícia Teste Lima', war: 'PATRÍCIA', cat: 'oficial', rank: 'CT', sector: '10', parcels: [P('2026-03-02', '2026-03-11', NUP()), P('2026-10-05', '2026-10-24', NUP())] },
  { name: 'Lucas Simulado Souza', war: 'SOUZA', cat: 'praca', rank: 'CB', sector: '20', parcels: [P('2026-04-06', '2026-04-20', NUP()), P('2026-10-08', '2026-10-22')] },
  { name: 'Camila Modelo Alves', war: 'CAMILA', cat: 'praca', rank: '3SG', sector: '20', parcels: [P('2026-02-02', '2026-02-16', NUP()), P('2026-10-20', '2026-11-03')] },
  { name: 'Fernando Ensaio Dias', war: 'FERNANDO', cat: 'oficial', rank: 'CC', sector: '30', parcels: [P('2026-05-04', '2026-05-18', NUP()), P('2026-11-16', '2026-11-30')], justification: 'Segunda parcela em novembro para acompanhar compromisso familiar previamente agendado (exemplo fictício).' },
  { name: 'Gabriela Exemplo Araújo', war: 'GABRIELA', cat: 'praca', rank: 'SO', sector: '30', parcels: [P('2026-08-03', '2026-09-01', NUP())] },
  { name: 'Henrique Teste Barros', war: 'BARROS', cat: 'praca', rank: 'MN', sector: '40', parcels: [P('2026-12-07', '2026-12-16')], justification: 'Solicito gozo em dezembro em razão de curso realizado no segundo semestre (exemplo fictício).' },
  { name: 'Isabela Amostra Costa', war: 'ISABELA', cat: 'civil', rank: 'SC', sector: '01', parcels: [P('2026-01-12', '2026-02-10', NUP())] },
  { name: 'João Simulado Oliveira', war: 'OLIVEIRA', cat: 'praca', rank: '2SG', sector: '40', parcels: [P('2026-03-16', '2026-03-25', NUP()), P('2026-06-15', '2026-06-24', NUP()), P('2026-10-12', '2026-10-21', NUP())] },
  { name: 'Karina Modelo Vieira', war: 'KARINA', cat: 'oficial', rank: '1Ten', sector: '01', parcels: [P('2026-09-14', '2026-09-28', NUP()), P('2026-11-03', '2026-11-17')] },
  { name: 'Leonardo Ensaio Nunes', war: 'NUNES', cat: 'praca', rank: 'CB', sector: '02', parcels: null },
  { name: 'Mônica Exemplo Ramos', war: 'MÔNICA', cat: 'praca', rank: '3SG', sector: '02', parcels: null },
  { name: 'Nelson Teste Santos', war: 'NELSON', cat: 'praca', rank: 'SO', sector: '10', parcels: [P('2026-06-01', '2026-06-30', NUP())] },
  { name: 'Otávio Amostra Pereira', war: 'OTÁVIO', cat: 'oficial', rank: 'CF', sector: '30', parcels: [P('2026-01-19', '2026-02-02', NUP()), P('2026-10-19', '2026-11-02')] },
  { name: 'Renata Simulado Queiroz', war: 'RENATA', cat: 'praca', rank: '1SG', sector: '40', parcels: [P('2026-07-13', '2026-07-27', NUP())] },
  { name: 'Tiago Modelo Silva', war: 'TIAGO', cat: 'praca', rank: 'MN', sector: '20', parcels: [P('2026-05-11', '2026-05-25', NUP()), P('2026-09-21', '2026-10-05', NUP())] },
];
const DEMO = { name: 'Marina Exemplo Rocha', war: 'MARINA', cat: 'praca', rank: 'CB', sector: '20', nip: '99100001', email: 'marina.exemplo@homologacao.invalid', pass: 'Marina@2026#',
  parcels: [P('2026-02-02', '2026-02-16', '62012.000210/2026-31'), P('2026-10-26', '2026-11-04')],
  justification: 'Solicito o parcelamento para conciliar as férias com o curso de especialização previsto para o segundo semestre (exemplo fictício).' };

const A = await session();
await login(A, 'admin', ADMIN_PASSWORD);
if (await A.isVisible('text=Defina uma Nova Senha')) {
  await api(A, 'POST', '/auth/password', { current_password: ADMIN_PASSWORD, password: 'Admin@Manual26' });
  await login(A, 'admin', 'Admin@Manual26');
}
const ADMIN_PASS = (await api(A, 'POST', '/auth/elevate', { password: ADMIN_PASSWORD })).status === 200 ? ADMIN_PASSWORD : 'Admin@Manual26';
await api(A, 'POST', '/auth/elevate', { password: ADMIN_PASS });
const me = (await api(A, 'GET', '/auth/me')).data.user;
await api(A, 'PATCH', `/profiles/${me.id}`, { view_all_sectors: true });
const s = (await api(A, 'GET', '/settings')).data;
await api(A, 'PUT', '/settings', { ...s, institution_name: 'CENTRO DE OPERAÇÕES DO ABASTECIMENTO', total_manpower: 18,
  privacy_officer: 'Encarregado pelo Tratamento de Dados Pessoais do COpAb', privacy_contact: 'secretaria@exemplo.mb – ramal 0000 (fictício)',
  staff_json: {
    diretor: { name: 'Carlos Exemplo Fictício', nip: '99000101', rank: 'CMG', category: 'oficial', function: 'Diretor' },
    viceDiretor: { name: 'Roberto Modelo Fictício', nip: '99000102', rank: 'CF', category: 'oficial', function: 'Vice-Diretor' },
    encPessoal: { name: 'Sandra Teste Fictícia', nip: '99000103', rank: 'CT', category: 'oficial', function: 'Encarregada do Dep. Pessoal' },
  } });
await api(A, 'PUT', '/settings/deadline', { deadline: '2026-11-30' });
await api(A, 'POST', '/notices', { title: 'Prazo para lançamento das férias', content: 'O planejamento das férias deve ser lançado no SISFERIAS até 30/11. Após essa data, os lançamentos serão bloqueados automaticamente.', is_pinned: true });
await api(A, 'POST', '/notices', { title: 'Papeletas no SIGAD', content: 'Insira a papeleta no SIGAD com pelo menos 15 dias de antecedência do início das férias e informe o NUP no sistema.' });

const anon = await session();
await anon.goto(srv.base); await anon.waitForSelector('text=Entrar');
let i = 0;
for (const p of [DEMO, ...PEOPLE]) {
  const nip = p.nip || `991${String(i).padStart(5, '0')}`;
  const email = p.email || `${p.war.toLowerCase().normalize('NFD').replace(/[^a-z]/g, '')}${i}@homologacao.invalid`;
  const r = await api(anon, 'POST', '/auth/register', { name: p.name, war_name: p.war, nip, category: p.cat, rank: p.rank, sector: p.sector, email, password: p.pass || 'Teste@2026#', privacy_ack: true });
  p.id = r.data.id;
  if (p.parcels) {
    await api(A, 'POST', '/employees', { user_id: p.id, planning_year: 2025, name: p.name, war_name: p.war, nip, sector: p.sector, category: p.cat, rank: p.rank,
      total_vacation_days: 30, photo_url: foto(i % 17), justification: p.justification || '',
      vacation_parcels: p.parcels.map((x, k) => ({ id: `p${i}-${k}`, ...x })) });
  }
  i += 1;
}
await api(A, 'PUT', `/print-preferences/${DEMO.id}`, { phone: '(21) 90000-0000', address: { street: 'Rua Exemplo Fictícia', number: '100', complement: 'Apto 201', zip: '00000-000', city: 'Rio de Janeiro', state: 'RJ' },
  encarregado: { name: 'Paulo Encarregado Fictício', nip: '99000104', rank: 'CC', category: 'oficial', function: 'Encarregado da Divisão' }, specialization: 'AD' });
console.log('dados fictícios prontos');

// ---------------------------------------------------------------- telas públicas
const U = await session();
await U.goto(srv.base); await U.waitForSelector('text=Entrar');
await shot(U, '01-login');
await U.click('text=Aviso de Privacidade (LGPD)'); await U.waitForSelector('#aviso-privacidade-titulo');
await shot(U, '02-aviso-privacidade');
await U.click('[role=dialog] button:has-text("Fechar")');
await U.click('text=Cadastre-se'); await U.waitForTimeout(800);
await U.fill('input[placeholder="Seu nome completo"]', 'Exemplo de Preenchimento');
await U.fill('input[placeholder="Nome de guerra"]', 'EXEMPLO');
await U.fill('input[placeholder="Número de Identificação Pessoal"]', '99999999');
await U.fill('input[placeholder="seu@email.com"]', 'exemplo@homologacao.invalid');
const pws = U.locator('input[placeholder="********"]');
await pws.nth(0).fill('Exemplo@2026'); await pws.nth(1).fill('Exemplo@2026');
await U.check('input[name=privacy_ack]');
await shot(U, '03-cadastro', { full: true });

// ---------------------------------------------------------------- usuário
await login(U, DEMO.nip, DEMO.pass);
await shot(U, '04-inicio');
await nav(U, 'Minhas Férias');
await shot(U, '05-minhas-ferias', { full: true });
await nav(U, 'Impressão');
await shot(U, '06-impressao', { full: true });
const [popup] = await Promise.all([U.waitForEvent('popup'), (async () => {
  await U.fill('input[placeholder^="Ex: 62012"]', '62012.000245/2026-17').catch(() => {});
  await U.click('button:has-text("Salvar Dados")'); await U.waitForTimeout(800);
  await U.click('button:has-text("Imprimir Documento")');
})()]);
await popup.waitForLoadState(); await popup.setViewportSize({ width: 1500, height: 1060 });
await popup.evaluate(() => { window.print = () => {}; });
await popup.waitForTimeout(800);
await popup.screenshot({ path: path.join(OUT, '07-papeleta.png'), fullPage: false }); console.log('captura 07-papeleta');
await popup.close();
await U.click('header button[title="Alterar minha senha"]').catch(() => {});
await U.waitForTimeout(600);
if (await U.isVisible('text=Senha atual')) { await shot(U, '08-trocar-senha'); await U.keyboard.press('Escape'); }

// ---------------------------------------------------------------- administrador
await A.goto(srv.base); await A.waitForTimeout(1500);
await nav(A, 'Painel');
await shot(A, '10-painel');
await shot(A, '11-painel-completo', { full: true });
await A.click('button:has-text("Diagnóstico")'); await A.waitForTimeout(800);
await shot(A, '12-diagnostico');
await A.keyboard.press('Escape'); await A.goto(srv.base); await A.waitForTimeout(1200);
await nav(A, 'Calendário');
await shot(A, '13-calendario-ano', { full: true });
await A.hover('text=Outubro').catch(() => {}); await A.waitForTimeout(600);
await shot(A, '14-calendario-tooltip');
await A.click('text=Outubro').catch(() => {}); await A.waitForTimeout(900);
await shot(A, '15-calendario-mes', { full: true });
await nav(A, 'Justificativas');
await shot(A, '16-justificativas', { full: true });
await nav(A, 'Trâmite');
await shot(A, '17-tramite', { full: true });
await nav(A, 'Segurança');
if (await A.isVisible('text=sua senha de login')) {
  await A.fill('input[type=password]', ADMIN_PASS); await A.click('button:has-text("Acessar")'); await A.waitForTimeout(1000);
}
for (const [label, name] of [['Gestão de Contas', '20-gestao-contas'], ['Visibilidade', '21-visibilidade'], ['Usuários', '22-usuarios-prazo'], ['Sistema', '23-sistema'], ['Auditoria Detalhada', '24-auditoria'], ['Registro de Operações', '25-registro-operacoes'], ['Dados e Backup', '26-dados-backup']]) {
  await A.click(`button:has-text("${label}")`); await A.waitForTimeout(1000);
  await shot(A, name, { full: true });
}

await browser.close();
await srv.stop();
console.log('fim');
