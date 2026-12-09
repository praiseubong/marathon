window.setupGateRecovery = data => {
  const $ = s => document.getElementById(`${data.id}-evidence-${s}`);
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const fields=[...$('form').querySelectorAll('select')];
    if(fields.some(e=>!['0','1','2','3'].includes(e.value))) { $('feedback').textContent='Choose a valid observed level for every dimension.';return; }
    const missing=fields.filter(e=>Number(e.value)<2);
    $('next').replaceChildren();
    $('feedback').textContent=missing.length ? 'Choose targeted recovery for the dimensions below, then observe a fresh retry. An exact independent hand trace is mandatory before Block 2.' : 'Write down the assessor’s actual decision. Still to do later: a changed task after a delay, checks of your GitHub sharing and IDE use, and the beginner pilot. These selections do not decide whether you are ready.';
    for(const field of missing) {
      const a=document.createElement('a');a.href=field.dataset.revisit;
      a.className='button button-outline';a.textContent='Revisit '+field.parentElement.firstChild.textContent.trim();
      $('next').append(a,document.createElement('br'));
    }
  });
};
window.setupGateBank = (data,recordSupport) => {
  const $ = s => document.getElementById(`${data.id}-bank-${s}`);
  const bank=window.BLOCK1_REASONING;
  const topics=[...new Set(bank.items.map(i=>i.topic))];
  function option(value,label){const o=document.createElement('option');o.value=value;o.textContent=label;return o;}
  $('topic').replaceChildren(...topics.map(t=>option(t,t)));
  $('form-filter').replaceChildren(option('all','All six forms'),...bank.forms.map((f,i)=>option(String(i+1),f)));
  function render() {
    const selected=bank.items.filter(i=>i.topic===$('topic').value&&($('form-filter').value==='all'||String(i.form)===$('form-filter').value));
    $('summary').textContent=`${selected.length} ${selected.length===1?'question':'questions'} selected from 126 authored items. Record the deciding property before viewing keys.`;
    $('results').replaceChildren();
    for(const item of selected) {
      const card=document.createElement('article');card.className='plain-card';card.dataset.reasoningItem=item.id;
      const h=document.createElement('h4');h.textContent=`${item.id} / ${item.formName}`;
      const prompt=document.createElement('p');prompt.textContent=item.prompt;
      const variation=document.createElement('p');variation.textContent='Fresh variation: '+item.variation;
      const a=document.createElement('a');a.href=item.route;a.textContent='Prerequisite: '+item.prerequisite;
      const key=document.createElement('details');const summary=document.createElement('summary');summary.textContent='I have attempted it. Compare the deciding property.';
      const answer=document.createElement('p');answer.textContent=item.answer;
      key.append(summary,answer);key.addEventListener('toggle',()=>{if(key.open)recordSupport();});
      card.append(h,prompt,variation,a,key);$('results').append(card);
    }
  }
  $('form').addEventListener('submit',event=>{event.preventDefault();render();});
  render();
};
