const path = require('node:path');
module.exports = async page => {
  const main=page.locator('main').first();
  await page.getByRole('button',{name:'Loja',exact:true}).click();
  await main.getByText('Loja Virtual').waitFor({state:'visible'});
  await main.getByText(/carregando a loja/i).waitFor({state:'hidden',timeout:20000});
  const button=main.getByRole('button',{name:/Meu Inventário/i});
  await button.focus(); await button.press('Enter');
  await page.waitForURL(/inventario|loja/, {timeout:10000});
  await main.getByText(/carregando/i).first().waitFor({state:'hidden',timeout:20000}).catch(()=>{});
  await main.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas','student-inventario.png'),animations:'disabled'});
  const box=await main.boundingBox();
  await page.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas','student-inventario-detalhe.png'),clip:{x:box.x+24,y:box.y+235,width:560,height:255},animations:'disabled'});
  console.log('INVENTARIO TEXTO',JSON.stringify((await main.innerText()).slice(0,2400)));
};
