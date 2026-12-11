// Contextos independentes; operações que alteram dados exigem opção explícita.
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '../../../2026-2-AnatoQuizUp-Web/node_modules/playwright');
const base = process.env.BASE_URL || 'https://anatoquizup-homolog-2026-2.netlify.app';
const roles = (process.env.ONLY_ROLE || 'STUDENT,TEACHER,ADMIN').split(',');
(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
  for (const role of roles) {
    const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
    const page = await context.newPage();
    try {
      await page.goto(base, { waitUntil: 'domcontentloaded', timeout: 30000 });
      console.log(role, 'página inicial', new URL(page.url()).pathname);
      const email = process.env[role + '_EMAIL'];
      const password = process.env[role + '_PASSWORD'];
      if (!email || !password) { console.log(role, 'credenciais ausentes'); continue; }
      if (!page.url().includes('/login')) {
        const login = page.getByRole('link', {name: /entrar|login/i}).first();
        if (await login.isVisible()) await login.click();
        else await page.goto(base + '/login', { waitUntil: 'domcontentloaded' });
      }
      console.log(role, 'tela de acesso', new URL(page.url()).pathname);
      await page.locator('input[type=email]').fill(email);
      await page.locator('input[type=password]').fill(password);
      await page.getByRole('button', {name: /continuar|entrar/i}).first().click();
      await Promise.race([page.waitForURL(/\/(aluno|professor|admin)\//, {timeout: 20000}), page.getByText(/erro ao entrar|inválid|invalid|falha/i).first().waitFor({timeout:20000})]).catch(() => {});
      console.log(role, 'resultado', new URL(page.url()).pathname);
      if (role === 'TEACHER' && process.env.MODO_CRIACAO === '1') { await require('./criacao-professor.cjs')(page); continue; }
      if (role === 'STUDENT' && process.env.MODO_AVATAR === '1') { await require('./avatar.cjs')(page); continue; }
      if (role === 'STUDENT' && process.env.MODO_INVENTARIO === '1') { await require('./inventario.cjs')(page); continue; }
      if (role === 'STUDENT' && process.env.MODO_LOJA === '1') { await require('./loja.cjs')(page); continue; }
      if (process.env.EXPLORAR_JORNADAS !== '0') { await require('./jornadas.cjs')(page, role); continue; }
      const menus = role === 'STUDENT' ? ['Questões','Simulação OSCE','Dashboard','Minhas Turmas','Amigos','Ranking','Missões','Conquistas','Loja','Histórico','Avatar'] : role === 'TEACHER' ? ['Questões','Casos OSCE','Listas','Turmas','Ranking'] : ['Gerenciar Usuários'];
      const expected = {STUDENT: ['Escolha','Simulação OSCE','progresso','Minhas Turmas','Minha Rede','Ranking','Missões','Conquistas','Loja Virtual','Histórico de Prática','Avatar'], TEACHER: ['Questões','Casos','Listas','Turmas','Ranking'], ADMIN: ['Usuários']};
      for (const [index, name] of menus.entries()) {
        try {
          const item = page.getByRole('button', {name, exact:true}).first();
          if (!(await item.isVisible())) { console.log(role, name, 'menu não encontrado'); continue; }
          await item.click();
          await page.locator('main').getByText(new RegExp(expected[role][index], 'i')).first().waitFor({state:'visible',timeout:10000}).catch(() => {});
          await page.getByText(/carregando/i).first().waitFor({state:'hidden',timeout:12000}).catch(() => {});
          console.log(role, name, new URL(page.url()).pathname);
        } catch (error) { console.log(role, name, 'falha', error.message.split('\n')[0]); }
      }
    } catch (error) { console.log(role, 'falha', error.message.split('\n')[0]); }
    finally { await context.close(); }
  }
  await browser.close();
})().catch(error => { console.error(error.message); process.exitCode = 1; });
