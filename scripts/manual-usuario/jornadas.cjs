// Exploração de jornadas: screenshots provisórios ficam fora da documentação.
const fs = require('node:fs');
const path = require('node:path');
const tmp = '/private/tmp/anatoquizup-jornadas';
fs.mkdirSync(tmp, {recursive:true});
const safe = text => text.replace(/[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}/g, '[email omitido]');
module.exports = async function jornadas(page, role) {
  const canMutate = process.env.EXECUTAR_ACOES === '1';
  async function snap(id, showText=true) {
    const main = page.locator('main').first();
    await main.waitFor({state:'visible', timeout:10000});
    await page.getByText(/carregando/i).first().waitFor({state:'hidden',timeout:15000}).catch(()=>{});
    await page.evaluate(() => document.fonts.ready);
    await main.screenshot({path:path.join(tmp, `${role.toLowerCase()}-${id}.png`), animations:'disabled', timeout:15000});
    const buttons = await main.getByRole('button').allTextContents();
    console.log('TELA', role, id, new URL(page.url()).pathname, 'BOTOES', JSON.stringify(buttons.map(safe)));
    if (showText) console.log('TEXTO', role, id, JSON.stringify(safe((await main.innerText()).slice(0,2400))));
  }
  async function menu(name, expected) {
    await page.getByRole('button',{name,exact:true}).first().click();
    await page.locator('main').getByText(expected).first().waitFor({state:'visible',timeout:15000});
  }
  async function tryStep(label, fn) { try { await fn(); } catch (e) { console.log('PENDENCIA',role,label,e.message.split('\n')[0]); } }
  if (role === 'STUDENT') {
    await tryStep('quiz',async()=>{
      await menu('Questões','Escolha seu Quiz'); await snap('quiz-escolha');
      if (!canMutate) return;
      await page.getByRole('button',{name:/começar quiz/i}).focus();
      await page.getByRole('button',{name:/começar quiz/i}).press('Enter');
      await page.locator('main').getByText(/questão|pergunta/i).first().waitFor({state:'visible',timeout:20000});
      await snap('quiz-resposta');
      await page.locator('main button').filter({hasText:/^A\s*[A-ZÁÉÍÓÚ]/}).last().click();
      await page.getByRole('button',{name:'Confirmar',exact:true}).click();
      await page.locator('main').getByText(/correta|incorreta|próxima|resultado/i).first().waitFor({state:'visible',timeout:20000});
      await snap('quiz-feedback');
      for (let i=0;i<3;i++) {
        await page.getByRole('button',{name:/próxima/i}).click();
        await page.getByRole('button',{name:'Confirmar',exact:true}).waitFor({state:'visible',timeout:15000});
        await page.locator('main button').filter({hasText:/^A\s*[A-ZÁÉÍÓÚ]/}).last().click();
        await page.getByRole('button',{name:'Confirmar',exact:true}).click();
        await page.locator('main').getByText(/resposta correta|resposta incorreta/i).first().waitFor({state:'visible',timeout:15000});
      }
      console.log('QUIZ FIM BOTOES',JSON.stringify(await page.locator('main').getByRole('button').allTextContents()));
      await snap('quiz-ultima');
      const end = page.getByRole('button',{name:/resultado|finalizar|concluir/i}).last();
      if (await end.isVisible()) {await end.click(); await snap('quiz-resultado');}
    });
    await tryStep('osce',async()=>{
      await menu('Simulação OSCE','Pratique anamnese clínica'); await snap('osce-lista');
      await page.getByText('Dor no peito há 2 horas',{exact:true}).click();
      await snap('osce-inicio');
      if (!canMutate) return;
      await page.getByRole('button',{name:'Iniciar atendimento'}).click();
      await snap('osce-atendimento');
      const question = page.getByPlaceholder(/pergunte algo ao paciente/i);
      await question.fill('Onde começou a dor e há quanto tempo?');
      await question.press('Enter');
      await page.getByText('Onde começou a dor e há quanto tempo?',{exact:true}).waitFor({state:'visible',timeout:15000});
      await snap('osce-pergunta');
      await page.getByRole('button',{name:'Encerrar e receber feedback'}).click({timeout:15000});
      await page.getByRole('button',{name:'Encerrar e receber feedback'}).waitFor({state:'hidden',timeout:60000});
      await snap('osce-feedback');
    });
    for (const [name,expected,id] of [['Minhas Turmas','Visualize as turmas','turmas'],['Loja','Loja Virtual','loja'],['Avatar','Personalizar avatar','avatar'],['Missões','Missões diárias','missoes'],['Dashboard','Dashboard de Evolução','dashboard'],['Histórico','Histórico de Prática','historico']]) {
      await tryStep(id,async()=>{await menu(name,expected);await snap(id);});
    }
  } else if (role === 'TEACHER') {
    for (const [name,expected,id,action] of [['Questões','Banco de Questões','questoes','Nova Questão'],['Listas','Listas de Questões','listas','Nova lista'],['Turmas','Gerencie suas turmas','turmas','Nova Turma'],['Casos OSCE','Cadastre os casos','osce',null],['Ranking','Ranking de desempenho','ranking',null]]) {
      await tryStep(id,async()=>{
        await menu(name,expected); await snap(id);
        if(action){ await page.getByRole('button',{name:action,exact:true}).click(); await snap(id+'-form'); const cancel=page.getByRole('button',{name:/^cancelar$/i}).last(); if(await cancel.isVisible()) await cancel.click(); }
      });
    }
  } else {
    page.on('response', response => { if(response.status() >= 400) console.log('ADMIN HTTP',response.status(),new URL(response.url()).pathname); });
    await tryStep('gestao',async()=>{
      await page.getByRole('button',{name:'Gerenciar Usuários',exact:true}).click();
      await page.waitForURL(/\/admin\/dashboard/, {timeout:15000});
      await page.getByText('Painel de Administração').waitFor({state:'visible',timeout:20000});
      const loading=page.getByText(/sincronizando contas/i);
      await loading.waitFor({state:'visible',timeout:5000}).catch(()=>{});
      await loading.waitFor({state:'hidden',timeout:45000}).catch(()=>console.log('ADMIN sincronização não concluiu em 45s'));
      const main=page.locator('main').first();
      const box=await main.boundingBox();
      await page.screenshot({path:path.join(tmp,'admin-cabecalho.png'),clip:{x:box.x,y:box.y,width:box.width,height:Math.min(335,box.height)},animations:'disabled'});
      console.log('ADMIN painel aberto; estado de carregamento:', await loading.isVisible());
    });
  }
};
