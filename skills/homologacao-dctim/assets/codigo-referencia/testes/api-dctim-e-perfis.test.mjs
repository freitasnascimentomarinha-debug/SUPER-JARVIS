// Trechos de tests/api.test.mjs do SISFERIAS: bateria das normas da DCTIM e testes de perfis.
// Depende de helpers.mjs (startServer, client). Adapte ao seu projeto.

describe('conformidade com as normas da DCTIM', () => {
  let s4;
  let adm;
  before(async () => {
    s4 = await startServer();
    adm = client(s4.base);
    await adm.login('admin', ADMIN_PASSWORD);
    await adm.post('/auth/elevate', { password: ADMIN_PASSWORD });
    await client(s4.base).post('/auth/register', { name: 'Davi Lima', war_name: 'DAVI', email: 'davi@mb.mil.br', nip: '40000004', password: 'Davi@123456', sector: '10', privacy_ack: true });
  });
  after(async () => { await s4?.stop(); });

  it('3.1.d: respostas da API e a página não ficam em cache', async () => {
    const api = await fetch(`${s4.base}/api/health`);
    assert.equal(api.headers.get('cache-control'), 'no-store');
  });

  it('3.1.f: login só por POST', async () => {
    assert.equal((await fetch(`${s4.base}/api/auth/login?login=admin&password=x`)).status, 405);
  });

  it('3.2.f: a mesma mensagem para usuário inexistente, senha errada e conta bloqueada', async () => {
    const anon = client(s4.base);
    const a = await anon.login('99999999', 'Qualquer@123');
    const b = await anon.login('40000004', 'Errada@12345');
    assert.equal(a.status, 401);
    assert.equal(b.status, 401);
    assert.equal(a.data.error, b.data.error);
    assert.match(a.data.error, /Usuário e\/ou senha inválidos/);
    assert.equal((await anon.login('40000004', 'Davi@123456')).status, 200, 'erro anterior não acumula após acerto');
  });

  it('3.2.g: 5 tentativas inválidas seguidas bloqueiam a conta até o admin liberar', async () => {
    const davi = client(s4.base);
    assert.equal((await davi.login('40000004', 'Davi@123456')).status, 200);
    const anon = client(s4.base);
    const first = await anon.login('40000004', 'Errada@00001');
    for (let i = 2; i <= 5; i += 1) await anon.login('40000004', `Errada@0000${i}`);
    const locked = await anon.login('40000004', 'Davi@123456');
    assert.equal(locked.status, 401, 'senha certa não entra com a conta bloqueada');
    assert.equal(locked.data.error, first.data.error, 'sem revelar o bloqueio');
    assert.equal((await davi.get('/auth/me')).data.user, null, 'sessões abertas são encerradas');
    const p = (await adm.get('/profiles')).data.find(x => x.nip === '40000004');
    assert.equal(p.account_locked, true);
    const audit = (await adm.get('/audit-logs')).data;
    assert.ok(audit.some(l => l.field === 'Conta de acesso bloqueada'), 'bloqueio registrado na auditoria');
    const unlocked = await adm.patch(`/profiles/${p.id}`, { unlock: true });
    assert.equal(unlocked.data.account_locked, false);
    assert.equal((await anon.login('40000004', 'Davi@123456')).status, 200);
  });

  it('3.2.d: senha provisória do admin inicial exige troca no primeiro acesso', async () => {
    const s5 = await startServer({ env: { ADMIN_PASSWORD: '' } });
    try {
      const info = fs.readFileSync(path.join(s5.dataDir, 'ADMIN_INICIAL.txt'), 'utf8');
      const temp = /Senha provisória: (\S+)/.exec(info)[1];
      const c = client(s5.base);
      assert.equal((await c.login('admin', temp)).data.user.must_change_password, true);
      assert.equal((await c.get('/profiles')).data.code, 'password_change_required');
    } finally {
      await s5.stop();
    }
  });

  it('3.2.c: senhas guardadas só como hash (ID + senha, bcrypt)', async () => {
    const rows = await s4.sql('SELECT password_hash FROM auth_users');
    assert.ok(rows.every(r => r.password_hash.startsWith('sf2$$2')), 'formato novo');
    assert.ok(!rows.some(r => r.password_hash.includes('Davi@123456')));
  });

  it('3.3 / 30-17 4.5: dados pessoais cifrados no banco (AES-256-GCM)', async () => {
    const rows = await s4.sql("SELECT name, email, nip, war_name FROM profiles");
    for (const r of rows) for (const v of Object.values(r)) assert.match(v, /^enc:v1:/);
    const emails = await s4.sql('SELECT email FROM auth_users');
    assert.ok(emails.every(r => r.email.startsWith('enc:v1:')));
    // Mesmo o superusuário do banco só vê o texto cifrado.
    const all = JSON.stringify(await s4.sql('SELECT * FROM profiles', [], { role: 'postgres' }));
    assert.doesNotMatch(all, /Davi Lima|40000004|davi@mb/);
  });

  it('30-17 4.1: usuário de banco da aplicação com privilégio mínimo', async () => {
    await assert.rejects(s4.sql('CREATE TABLE invasora (x int)'), /permission denied/);
    await assert.rejects(s4.sql('DROP TABLE profiles'), /must be owner/);
    await assert.rejects(s4.sql('DELETE FROM operation_log'), /permission denied/);
    await assert.rejects(s4.sql("UPDATE audit_logs SET action = 'x'"), /permission denied/);
    await assert.rejects(s4.sql('DELETE FROM audit_logs'), /permission denied/);
    assert.ok((await s4.sql('SELECT COUNT(*)::int c FROM profiles'))[0].c >= 1, 'mas lê e grava dados normalmente');
  });

  it('30-17 4.4: registro de todas as operações, inclusive recusadas', async () => {
    const ops = (await adm.get('/admin/operations')).data;
    const names = ops.map(o => o.operation);
    assert.ok(names.includes('Login'));
    assert.ok(ops.some(o => o.operation === 'Login' && o.status === 401 && /Falha de login/.test(o.detail)), 'tentativa recusada registrada');
    assert.ok(names.includes('Alteração de usuário'), 'desbloqueio registrado');
    assert.ok(ops.some(o => o.user === 'Administrador' && o.ip), 'quem e de onde');
    const raw = await s4.sql('SELECT user_label, ip, detail FROM operation_log WHERE user_label IS NOT NULL LIMIT 5');
    assert.ok(raw.every(r => r.user_label.startsWith('enc:v1:') && r.ip.startsWith('enc:v1:')), 'cifrado no banco');
  });

  it('30-17 4.3: ambiente de homologação identificado e dados fictícios', async () => {
    assert.equal((await fetch(`${s4.base}/api/ambiente`).then(r => r.json())).environment, 'producao');
    const s6 = await startServer({ env: { AMBIENTE: 'homologacao' } });
    try {
      assert.equal((await fetch(`${s6.base}/api/ambiente`).then(r => r.json())).environment, 'homologacao');
    } finally {
      await s6.stop();
    }
  });

  it('chave errada ou ausente: o sistema não inicia (não grava dados ilegíveis)', async () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'sisferias-chave-'));
    const s7 = await startServer({ dataDir: dir });
    await s7.stop();
    const keyFile = path.join(dir, 'chave-dados.key');
    const original = fs.readFileSync(keyFile);
    fs.writeFileSync(keyFile, Buffer.alloc(32, 7).toString('base64'));
    await assert.rejects(startServer({ dataDir: dir }), /não corresponde a este banco/);
    fs.rmSync(keyFile);
    await assert.rejects(startServer({ dataDir: dir }), /chave de criptografia dos dados não foi encontrada/);
    fs.writeFileSync(keyFile, original);
    const ok = await startServer({ dataDir: dir });
    await ok.stop();
  });
});


describe('encarregado de setor (admin "Apenas Setor")', () => {
  let diego;
  before(async () => {
    diego = client(srv.base);
    const r = await register(client(srv.base), { name: 'Diego Encarregado', war_name: 'DIEGO', email: 'diego@mb.mil.br', nip: '40000004', sector: '10' });
    ids.diego = r.data.id;
    await admin.post('/auth/elevate', { password: ADMIN_PASSWORD });
    assert.equal((await admin.patch(`/profiles/${ids.diego}`, { role: 'admin' })).data.view_all_sectors, false, 'promovido sem Visão Global');
    assert.equal((await diego.login('40000004', 'Senha@12345')).status, 200);
  });

  it('não entra na área de Segurança nem muda a própria visão', async () => {
    const e = await diego.post('/auth/elevate', { password: 'Senha@12345' });
    assert.equal(e.status, 403);
    assert.equal(e.data.code, 'global_admin_required');
    assert.equal((await diego.get('/auth/elevation')).data.elevated, false);
    assert.equal((await diego.patch(`/profiles/${ids.diego}`, { view_all_sectors: true })).status, 403);
    assert.equal((await admin.get(`/profiles/${ids.diego}`)).data.view_all_sectors, false);
  });

  it('não gerencia contas, senhas, exportação, auditoria nem configurações', async () => {
    const tentativas = [
      ['post', '/admin/reset-password', { userId: ids.bruno, password: 'Invasao@1234' }],
      ['patch', `/profiles/${ids.bruno}`, { is_blocked: true, unlock: true }],
      ['del', `/profiles/${ids.carla}`],
      ['get', '/admin/export'],
      ['get', '/admin/stats'],
      ['get', '/audit-logs'],
      ['put', '/settings', { institution_name: 'X' }],
      ['post', '/profiles/block-all', { status: true }],
    ];
    for (const [m, p, body] of tentativas) assert.equal((await diego[m](p, body)).status, 403, `${m} ${p}`);
    assert.equal((await diego.get('/suggestions')).data.every(s => s.user_id === ids.diego), true, 'só as próprias sugestões');
  });

  it('vê e altera somente os lançamentos do próprio setor', async () => {
    const emps = (await diego.get('/employees')).data;
    assert.ok(emps.length > 0 && emps.every(e => e.sector === '10'));
    const ok = await diego.patch(`/employees/${ids.brunoEmp}`, { justification: 'ajuste do encarregado' });
    assert.equal(ok.status, 200, 'setor 10: permitido');
    assert.equal((await diego.get(`/print-preferences/${ids.bruno}`)).status, 200);
    assert.equal((await diego.patch(`/employees/${ids.brunoEmp}`, { sector: '20' })).status, 403, 'não leva o militar para outro setor');
    assert.equal((await diego.patch(`/employees/${ids.carlaEmp}`, { justification: 'x' })).status, 403, 'setor 20: recusado');
    assert.equal((await diego.del(`/employees/${ids.carlaEmp}`)).status, 403);
    assert.equal((await diego.post('/employees', { user_id: ids.carla, planning_year: 2025, sector: '10' })).status, 403);
    assert.equal((await diego.get(`/print-preferences/${ids.carla}`)).status, 403);
    assert.equal((await diego.get(`/profiles/${ids.carla}`)).status, 403);
    const perfis = (await diego.get('/profiles')).data;
    assert.equal(perfis.find(p => p.id === ids.bruno).name, 'Bruno Costa', 'perfil do próprio setor completo');
    assert.equal(perfis.find(p => p.id === ids.carla).name, undefined, 'outro setor sem dados pessoais');
  });

  it('não muda o próprio setor para ganhar a visão de outro', async () => {
    const r = await diego.post('/employees', { user_id: ids.diego, planning_year: 2025, name: 'Diego Encarregado', sector: '10', vacation_parcels: [] });
    assert.equal(r.status, 200);
    assert.equal((await diego.patch(`/employees/${r.data.id}`, { sector: '20' })).status, 403);
    assert.equal((await diego.post('/employees', { user_id: ids.diego, planning_year: 2026, sector: '20' })).status, 403);
  });

  it('sempre resta um administrador com Visão Global', async () => {
    const me = (await admin.get('/auth/me')).data.user;
    assert.equal((await admin.patch(`/profiles/${me.id}`, { view_all_sectors: false })).status, 400);
    assert.equal((await admin.patch(`/profiles/${ids.diego}`, { view_all_sectors: true })).status, 200, 'o global concede a visão');
    assert.equal((await diego.post('/auth/elevate', { password: 'Senha@12345' })).status, 200, 'com Visão Global, entra na Segurança');
    await admin.patch(`/profiles/${ids.diego}`, { role: 'user', view_all_sectors: false });
  });
});

describe('Direção (Visão Global somente leitura)', () => {
  let helena;
  before(async () => {
    helena = client(srv.base);
    const r = await register(client(srv.base), { name: 'Helena Diretora', war_name: 'HELENA', email: 'helena@mb.mil.br', nip: '60000006', sector: '01' });
    ids.helena = r.data.id;
    await admin.post('/auth/elevate', { password: ADMIN_PASSWORD });
    const p = await admin.patch(`/profiles/${ids.helena}`, { role: 'admin', view_all_sectors: true, read_only: true });
    assert.equal(p.data.read_only, true);
    assert.equal((await helena.login('60000006', 'Senha@12345')).status, 200);
  });

  it('vê toda a OM, com os dados completos', async () => {
    const emps = (await helena.get('/employees')).data;
    assert.ok(emps.some(e => e.sector === '10') && emps.some(e => e.sector === '20'));
    assert.equal(emps.find(e => e.user_id === ids.carla).justification !== undefined, true, 'vê justificativas');
    assert.equal((await helena.get('/profiles')).data.find(p => p.id === ids.carla).name, 'Carla Dias');
    assert.equal((await helena.get(`/profiles/${ids.carla}`)).status, 200);
    assert.equal((await helena.get(`/print-preferences/${ids.carla}`)).status, 200, 'consulta a papeleta');
  });

  it('não altera nada de outras pessoas nem entra na Segurança', async () => {
    assert.equal((await helena.patch(`/employees/${ids.carlaEmp}`, { justification: 'x' })).status, 403);
    assert.equal((await helena.del(`/employees/${ids.brunoEmp}`)).status, 403);
    assert.equal((await helena.post('/employees', { user_id: ids.bruno, planning_year: 2027, sector: '10' })).status, 403);
    assert.equal((await helena.put(`/print-preferences/${ids.carla}`, { address: 'x' })).status, 403);
    const e = await helena.post('/auth/elevate', { password: 'Senha@12345' });
    assert.equal(e.status, 403);
    assert.equal(e.data.code, 'global_admin_required');
    for (const [m, p, body] of [['post', '/admin/reset-password', { userId: ids.bruno, password: 'Invasao@1234' }], ['get', '/audit-logs'], ['get', '/admin/export'], ['patch', `/profiles/${ids.helena}`, { read_only: false }]]) {
      assert.equal((await helena[m](p, body)).status, 403, `${m} ${p}`);
    }
  });

  it('lança as próprias férias normalmente', async () => {
    const r = await helena.post('/employees', { user_id: ids.helena, planning_year: 2025, name: 'Helena Diretora', sector: '01', vacation_parcels: [] });
    assert.equal(r.status, 200);
  });

  it('o administrador de consulta não conta como gestor do sistema', async () => {
    const me = (await admin.get('/auth/me')).data.user;
    assert.equal((await admin.patch(`/profiles/${me.id}`, { read_only: true })).status, 400, 'o último gestor não vira consulta');
  });
});

