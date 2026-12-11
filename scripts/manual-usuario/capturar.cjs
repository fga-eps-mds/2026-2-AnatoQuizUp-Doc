// Capturas públicas: não salva cookies, sessões ou entradas do formulário.
const path = require('node:path');
const fs = require('node:fs');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '../../../2026-2-AnatoQuizUp-Web/node_modules/playwright');
const base = process.env.BASE_URL || 'https://anatoquizup-homolog-2026-2.netlify.app';
const output = path.resolve(__dirname, '../../docs/assets/images/manual-usuario');
(async () => {
  fs.mkdirSync(output, { recursive: true });
  const browser = await chromium.launch({ headless: true, executablePath: process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, colorScheme: 'light' });
  try {
    const page = await context.newPage();
    await page.goto(base, { waitUntil: 'domcontentloaded', timeout: 30000 });
    await page.getByText('Domine a anatomia humana', { exact: false }).waitFor({ state: 'visible' });
    await page.screenshot({ path: path.join(output, 'acesso-01-pagina-inicial.png'), animations: 'disabled' });
    await page.screenshot({ path: path.join(output, 'acesso-01-detalhe-entrada.png'), clip: { x: 400, y: 225, width: 640, height: 430 }, animations: 'disabled' });
    await page.getByRole('button', { name: /entrar agora/i }).click();
    await page.locator('input[type=email]').waitFor({ state: 'visible' });
    await page.waitForFunction(() => [...document.images].every(image => image.complete && image.naturalWidth > 0), null, { timeout: 15000 });
    await page.screenshot({ path: path.join(output, 'acesso-02-autenticacao.png'), animations: 'disabled' });
    await page.screenshot({ path: path.join(output, 'acesso-02-detalhe-formulario.png'), clip: { x: 870, y: 250, width: 410, height: 415 }, animations: 'disabled' });
  } finally { await context.close(); await browser.close(); }
})().catch(error => { console.error(error.message.split('\n')[0]); process.exitCode = 1; });
