const path=require('node:path');
module.exports=async page=>{
 const main=page.locator('main').first();
 const snapshot=async id=>{
   await page.waitForFunction(()=>[...document.querySelectorAll('main img')].every(i=>i.complete&&i.naturalWidth>0),null,{timeout:10000}).catch(()=>{});
   const modal=main.locator('[role=dialog]').first();
   const target=id.startsWith('questao') ? modal : main;
   if(id==='osce-item') {
     const box=await main.boundingBox();
     await page.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas',`professor-criacao-${id}.png`),clip:{x:box.x+298,y:box.y+205,width:590,height:415},animations:'disabled'});
   } else await target.screenshot({path:path.join('/private/tmp/anatoquizup-jornadas',`professor-criacao-${id}.png`),animations:'disabled',maskColor:'#ffffff',mask:id.startsWith('questao')?[modal.getByText(/Prof\. Bezerra/)]:[]});
   console.log('CRIACAO',id,'TEXTO',JSON.stringify((await main.innerText()).slice(-4200)));
   console.log('CRIACAO',id,'CAMPOS',JSON.stringify(await main.locator('input,textarea,select').evaluateAll(xs=>xs.map(x=>({tag:x.tagName,placeholder:x.getAttribute('placeholder'),required:x.required,aria:x.getAttribute('aria-label'),type:x.type})))));
 };
 try {
   await page.getByRole('button',{name:'Questões',exact:true}).click();
   await main.getByRole('button',{name:'Nova Questão'}).click();
   await page.getByText('Nova questão',{exact:true}).waitFor({state:'visible'});
   const modal=main.locator('[role=dialog]').first();
   const inputs=modal.locator('input');
   console.log('CRIACAO INPUTS',JSON.stringify(await inputs.evaluateAll(xs=>xs.map(x=>({placeholder:x.placeholder,required:x.required})))));
   await modal.getByPlaceholder(/aorta/i).fill('tórax, costelas');
   await modal.getByPlaceholder(/tórax/i).fill('Tórax');
   const choices=modal.locator('select');
   for(const [i,label] of ['Tórax','Múltipla escolha','Médio','Elaborada por professor','Lembrar'].entries()) await choices.nth(i).selectOption({label});
   await snapshot('questao-01');
   await modal.getByRole('button',{name:'Próximo'}).click();
   await modal.locator('textarea').first().fill('Qual estrutura óssea protege os pulmões?');
   await modal.getByPlaceholder(/explique a resposta/i).fill('As costelas compõem a caixa torácica e ajudam a proteger os pulmões.');
   await snapshot('questao-02');
   await modal.getByRole('button',{name:'Próximo'}).click();
   for(const [letter,value] of Object.entries({A:'Costelas',B:'Fêmur',C:'Úmero',D:'Tíbia',E:'Rádio'})) await modal.getByRole('textbox',{name:`Texto da alternativa ${letter}`}).fill(value);
   await modal.getByRole('radio',{name:'Marcar alternativa A como correta'}).check();
   await snapshot('questao-03');
   await modal.locator('button').first().click();
 } catch(e){console.log('CRIACAO QUESTAO FALHA',e.message.split('\n')[0]);await page.keyboard.press('Escape').catch(()=>{});}
 try {
   await page.getByRole('button',{name:'Casos OSCE',exact:true}).click({timeout:5000});
   await main.getByText('Seus casos').waitFor({state:'visible',timeout:20000});
   const draft=main.getByRole('row').filter({hasText:'Caso didático - dor torácica'}).first();
   await draft.waitFor({state:'visible',timeout:45000});
   await draft.getByRole('button',{name:'Continuar'}).click();
   await main.locator('input, textarea').first().waitFor({state:'visible',timeout:45000});
   await main.getByPlaceholder(/dor torácica no pronto-socorro/i).fill('Caso didático - dor torácica');
   await main.getByPlaceholder(/Cardiologia/i).fill('Cardiologia');
   await main.locator('select').first().selectOption({label:'Médio'});
   await main.getByPlaceholder(/infarto agudo/i).fill('Dor torácica de origem cardíaca');
   await snapshot('osce-01');
   await main.getByRole('button',{name:'Próximo',exact:true}).click();
   await main.getByText('Contextualização',{exact:true}).waitFor({state:'visible'});
   await main.getByPlaceholder(/Pronto-socorro de um hospital geral/i).fill('Pronto-socorro de um hospital geral');
   await main.getByPlaceholder(/responsável pelo primeiro atendimento/i).fill('Médico responsável pelo primeiro atendimento');
   await main.locator('input[type=number]').fill('58');
   await main.getByPlaceholder(/Feminino/i).fill('Masculino');
   await main.getByPlaceholder(/Dor no peito/i).fill('Dor no peito há duas horas');
   await main.getByText(/Salvo automaticamente como rascunho/i).waitFor({state:'visible',timeout:20000});
   await snapshot('osce-02');
   await main.getByRole('button',{name:'Próximo',exact:true}).click();
   await main.locator('textarea').first().waitFor({state:'visible',timeout:20000});
   await main.locator('textarea').nth(0).fill('Paciente fictício, 58 anos, fala de forma calma e responde às perguntas do estudante.');
   await main.locator('textarea').nth(1).fill('Dor torácica iniciada há duas horas, acompanhada de sudorese.');
   await main.locator('textarea').nth(2).fill('Paciente consciente, com sudorese e desconforto torácico.');
   await main.getByText(/Salvo automaticamente como rascunho/i).waitFor({state:'visible',timeout:20000});
   await snapshot('osce-03');
   await main.getByRole('button',{name:'Próximo',exact:true}).click();
   await main.getByText('Passo 4 de 4',{exact:false}).waitFor({state:'visible',timeout:12000}).catch(()=>{});
   await main.getByText(/Salvo automaticamente como rascunho/i).waitFor({state:'visible',timeout:20000});
   await snapshot('osce-04');
   await main.getByRole('button',{name:'Adicionar item'}).click();
   const itemFields=main.locator('input:not([type]), input[type=text]');
   for(const [i,value] of ['Anamnese','Investigar dor','Caracteriza início e duração da dor','Pergunta sobre apenas uma característica','Explore início e duração da dor.'].entries()) await itemFields.nth(i).fill(value);
   await snapshot('osce-item');
   if(process.env.SALVAR_CRITERIO === '1') {
     await main.getByRole('button',{name:'Salvar item'}).click();
     await main.getByRole('button',{name:'Usar padrão'}).click();
     await main.getByText(/Salvo automaticamente como rascunho/i).waitFor({state:'visible',timeout:20000});
     await snapshot('osce-04-preenchida');
   }
 } catch(e){console.log('CRIACAO OSCE FALHA',e.message.split('\n')[0]);await snapshot('osce-estado').catch(()=>{});}
};
