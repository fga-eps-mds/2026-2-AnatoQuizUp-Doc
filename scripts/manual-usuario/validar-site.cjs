const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '../../../2026-2-AnatoQuizUp-Web/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    const root = process.env.DOCS_URL || 'http://127.0.0.1:8765';
    await page.goto(`${root}/`, {waitUntil:'load'});
    await page.getByRole('link',{name:'Operação',exact:true}).first().click();
    await page.getByRole('link',{name:'Manual de Uso',exact:true}).first().click();
    if (!page.url().includes('/operacao/manual-de-uso/')) throw new Error('Item de navegação não abriu o manual');
    const broken = await page.locator('article img').evaluateAll(imgs => imgs.filter(img => !img.complete || !img.naturalWidth).length);
    if (broken) throw new Error('Imagens não carregaram');
    const deadAnchors = await page.locator('article a[href^="#"]').evaluateAll(links => links.map(a => decodeURIComponent(a.hash.slice(1))).filter(id => id && !document.getElementById(id)));
    if (deadAnchors.length) throw new Error(`Âncoras ausentes: ${deadAnchors.join(', ')}`);
    for (const section of ['manual-do-aluno','manual-do-professor','manual-do-administrador']) {
      await page.locator(`#${section}`).scrollIntoViewIfNeeded();
      await page.screenshot({path:`/private/tmp/anatoquizup-${section}.png`,animations:'disabled'});
      console.log(section,'OK');
    }
    await page.setViewportSize({width:390,height:844});
    await page.reload({waitUntil:'load'});
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
    if (overflow) throw new Error('Rolagem horizontal na página de acesso em largura móvel');
    console.log('Manual em largura móvel: sem rolagem horizontal');
  } finally { await browser.close(); }
})().catch(error => { console.error(error.message.split('\n')[0]); process.exitCode = 1; });
