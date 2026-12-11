const path=require('node:path');
module.exports=async page=>{
  const main=page.locator('main').first();
  await page.getByRole('button',{name:'Ranking',exact:true}).click();
  await main.getByRole('button',{name:'Por turma'}).waitFor({state:'visible'});
  for(const tab of ['Por turma','Por lista']) {
    await main.getByRole('button',{name:tab,exact:true}).click();
    await main.locator('select').first().waitFor({state:'visible',timeout:20000}).catch(()=>{});
    await page.waitForFunction(()=>document.querySelector('main select')?.options.length>1,null,{timeout:45000});
    await main.locator('select').first().selectOption({label:'Neuroanatomia Avançada (NEURO-201)'});
    if(tab==='Por lista') await page.waitForFunction(()=>{const s=document.querySelectorAll('main select')[1];return s&&!s.disabled&&s.options.length>1},null,{timeout:45000}).catch(()=>console.log('PROFESSOR listas indisponíveis'));
    if(tab==='Por lista' && await main.locator('select').nth(1).isEnabled()) await main.locator('select').nth(1).selectOption({index:1});
    const box=await main.boundingBox();
    await page.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas',`professor-${tab.replace(' ','-')}-filtros.png`),clip:{x:box.x,y:box.y,width:box.width,height:335},animations:'disabled'});
    const t=await main.innerText();
    console.log('PROFESSOR',tab,'INDICADORES',JSON.stringify(['acertos','erros','pontuação','XP','taxa','desempenho','gráfico','sem alunos','erro ao'].filter(x=>t.toLowerCase().includes(x.toLowerCase()))));
    await main.locator('.animate-pulse').first().waitFor({state:'hidden',timeout:30000}).catch(()=>{});
    const loaded=(await main.innerText()).toLowerCase();
    console.log('PROFESSOR',tab,'APOS CARGA',JSON.stringify(['acertos','erros','pontuação','xp','taxa','gráfico','nenhum aluno','erro ao'].filter(x=>loaded.includes(x))));
    const selects=await main.locator('select').evaluateAll(ss=>ss.map(s=>({disabled:s.disabled,options:[...s.options].map(o=>o.textContent)})));
    console.log('PROFESSOR',tab,'FILTROS',JSON.stringify(selects));
  }
};
