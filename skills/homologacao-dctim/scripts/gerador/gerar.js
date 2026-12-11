(async () => {
  await require('./anexo_b')(); await require('./anexo_c')(); await require('./anexo_lgpd_g')();
  await require('./anexo_a')(); await require('./manual')(); await require('./contingencia')();
  console.log('ok');
})().catch(e => { console.error(e); process.exit(1); });
