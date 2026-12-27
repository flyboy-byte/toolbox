/* Demo state deliberately stays in memory; no server, tracking, or external dependencies. */
(() => {
  const app = document.querySelector('.ar-app');
  const theme = document.querySelector('#theme');
  const list = app.querySelector('.ar-list');
  const dialog = app.querySelector('dialog');
  const form = dialog.querySelector('form');
  let entries = [
    {id:1,date:'Today, Dec 27',title:'Workshop inventory',note:'Check spare parts and tools',star:true,done:false},
    {id:2,date:'Today, Dec 27',title:'Garden observations',note:'Winter beds and seed plans',star:false,done:false},
    {id:3,date:'Dec 24',title:'December records',note:'Monthly review completed',star:true,done:true},
    {id:4,date:'Dec 24',title:'Reading notes',note:'Highlights and references',star:false,done:true}
  ];
  let filter='all', editing=null;
  const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e;};
  function setFilter(value) {
    filter=value;
    app.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===value)));
    draw();
  }
  function draw() {
    list.replaceChildren();
    const filtered=entries.filter(x=>filter==='all'||(filter==='starred'?x.star:x.done));
    const days=[...new Set(filtered.map(x=>x.date))];
    days.forEach(day=>{
      const group=el('section','ar-group');group.append(el('div','ar-date',day));
      filtered.filter(x=>x.date===day).forEach(x=>{
        const row=el('div','ar-entry'),open=el('button','ar-open');open.type='button';
        open.setAttribute('aria-label','Open '+x.title+(x.done?', done':''));
        open.addEventListener('click',()=>edit(x));
        open.append(el('span','ar-index',String(x.id).padStart(2,'0')));
        const words=el('span','ar-text');words.append(el('span','ar-title',x.title),el('span','ar-note',x.note));
        open.append(words,el('span','ar-mark',x.done?'✓':'›'));row.append(open);
        const star=el('button','ar-star',x.star?'★':'☆');star.type='button';
        star.setAttribute('aria-label','Save '+x.title);star.setAttribute('aria-pressed',String(x.star));
        star.dataset.id=String(x.id);
        star.addEventListener('click',()=>{x.star=!x.star;draw();list.querySelector('[data-id="'+x.id+'"]')?.focus();});
        row.append(star);group.append(row);
      });list.append(group);
    });
    if(!filtered.length)list.append(el('p','ar-note','No entries in this view.'));
    app.querySelector('.ar-footer span').textContent=filtered.length+' '+(filtered.length===1?'entry':'entries');
  }
  function edit(x) {
    editing=x;
    dialog.querySelector('h2').textContent=x?'Edit entry':'New entry';
    form.elements.title.value=x?.title||'';
    form.elements.note.value=x?.note||'';
    form.elements.done.checked=!!x?.done;
    dialog.showModal();
  }
  form.addEventListener('submit',e=>{
    e.preventDefault();
    const values={title:form.elements.title.value,note:form.elements.note.value,done:form.elements.done.checked};
    if(editing)Object.assign(editing,values);
    else entries.unshift({id:Math.max(0,...entries.map(x=>x.id))+1,date:'Today, Dec 27',star:false,...values});
    dialog.close();setFilter('all');
  });
  theme.addEventListener('change',()=>{app.dataset.theme=theme.value;});
  app.querySelectorAll('[data-filter]').forEach(b=>b.addEventListener('click',()=>setFilter(b.dataset.filter)));
  app.querySelectorAll('[data-action=new]').forEach(b=>b.addEventListener('click',()=>edit(null)));
  app.querySelector('[data-action=cancel]').addEventListener('click',()=>dialog.close());
  draw();
})();
