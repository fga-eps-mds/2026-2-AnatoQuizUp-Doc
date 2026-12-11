// Jornada opcional: altera apenas o saldo e o inventário da conta de demonstração.
const path = require('node:path');
module.exports = async page => {
  const tmp='/private/tmp/anatoquizup-jornadas';
  const main=page.locator('main').first();
  const shot=async name=>{await main.screenshot({path:path.join(tmp,`student-loja-${name}.png`),animations:'disabled'});console.log('LOJA',name,JSON.stringify((await main.innerText()).slice(0,1800)));};
  await page.getByRole('button',{name:'Loja',exact:true}).click();
  await main.getByText('Loja Virtual').waitFor({state:'visible'});
  await main.getByRole('button',{name:/^Fundos/}).click();
  await main.getByText('Azul Noturno',{exact:true}).waitFor({state:'visible',timeout:20000});
  await shot('fundos');
  const card=main.getByText('Azul Noturno',{exact:true}).locator('xpath=ancestor::div[.//button[normalize-space()="Comprar"]][1]');
  if(await card.count()===0){console.log('LOJA item já adquirido ou indisponível');return;}
  await card.getByRole('button',{name:'Comprar'}).first().click();
  await page.getByRole('dialog').waitFor({state:'visible',timeout:10000});
  if (!(await page.getByRole('dialog').getByText('Azul Noturno',{exact:true}).isVisible())) throw new Error('Item selecionado difere do solicitado; compra cancelada.');
  await shot('confirmacao');
  console.log('LOJA BOTOES',JSON.stringify(await page.getByRole('button').allTextContents()));
  const dialog=page.getByRole('dialog');
  if (process.env.CONFIRMAR_COMPRA === '1') {
    console.log('LOJA confirmando');
    await dialog.getByRole('button',{name:'Comprar',exact:true}).click({timeout:12000});
    await dialog.waitFor({state:'hidden',timeout:20000});
    console.log('LOJA diálogo fechado');
    await main.getByRole('button',{name:/^Meu Inventário/}).click();
    await main.getByText('Azul Noturno',{exact:true}).waitFor({state:'visible',timeout:20000});
    await shot('inventario');
  }
};
