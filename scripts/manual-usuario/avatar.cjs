const path=require('node:path');
module.exports=async page=>{
  await page.getByRole('button',{name:'Avatar',exact:true}).click();
  await page.getByRole('button',{name:'Editar aparência do avatar'}).click();
  const main=page.locator('main').first();
  await page.getByRole('button',{name:/salvar/i}).first().waitFor({state:'visible',timeout:20000});
  await page.waitForFunction(() => [...document.querySelectorAll('main img')].every(image => image.complete && image.naturalWidth > 0),null,{timeout:20000}).catch(()=>{});
  await main.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas','student-avatar-editar.png'),animations:'disabled'});
  console.log('AVATAR LABELS',JSON.stringify(await main.locator('button').evaluateAll(bs=>bs.map(b=>b.getAttribute('aria-label')).filter(Boolean))));
  console.log('AVATAR BOTOES',JSON.stringify(await main.getByRole('button').allTextContents()));
  console.log('AVATAR TEXTO',JSON.stringify((await main.innerText()).slice(0,2200)));
  if(process.env.SALVAR_AVATAR === '1') {
    await main.getByRole('button',{name:'Azul',exact:true}).click();
    await main.getByRole('button',{name:/Salvar alterações/i}).click();
    await main.getByRole('button',{name:/Salvar alterações/i}).waitFor({state:'hidden',timeout:20000});
    await page.waitForFunction(() => [...document.querySelectorAll('main img')].every(image=>image.complete && image.naturalWidth>0),null,{timeout:20000}).catch(()=>{});
    await main.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas','student-avatar-salvo.png'),animations:'disabled'});
    console.log('AVATAR alteração salva');
  }
};
