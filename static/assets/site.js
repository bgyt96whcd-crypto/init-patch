const en=document.documentElement.lang==='en';
const save=(key,value)=>{try{localStorage.setItem(key,value)}catch{}};
if(document.body.hasAttribute('data-root-entry')){try{if(localStorage.getItem('init-lang')==='en')location.replace('en/')}catch{}}
document.querySelector('.theme-switch')?.addEventListener('click',()=>{const theme=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=theme;save('init-theme',theme)});
document.querySelector('.lang-switch')?.addEventListener('click',e=>save('init-lang',e.currentTarget.dataset.language.toLowerCase()));
const search=document.querySelector('#search');search?.addEventListener('input',()=>{let found=0;const q=search.value.toLocaleLowerCase().trim();document.querySelectorAll('.lesson-card').forEach(card=>{card.hidden=!card.dataset.search.toLocaleLowerCase().includes(q);if(!card.hidden)found++});document.querySelector('#search-empty').hidden=found>0});
document.querySelectorAll('.copy-post').forEach(button=>button.addEventListener('click',async()=>{const box=button.closest('details');try{await navigator.clipboard.writeText(box.querySelector('pre').textContent);box.querySelector('.copy-status').textContent=en?'Copied.':'Скопировано.'}catch{box.querySelector('.copy-status').textContent=en?'Select and copy the text above.':'Выделите и скопируйте текст выше.'}}));
// A real link remains usable without JS. Its explanation is available on focus and hover.
let tip;
for(const link of document.querySelectorAll('[data-definition]')){
 const show=()=>{tip?.remove();tip=document.createElement('span');tip.className='glossary-tooltip';tip.role='tooltip';tip.id='term-tooltip';tip.textContent=link.dataset.definition;document.body.append(tip);link.setAttribute('aria-describedby',tip.id);const r=link.getBoundingClientRect();const w=tip.getBoundingClientRect().width;tip.style.left=Math.max(12,Math.min(innerWidth-w-12,r.left))+'px';tip.style.top=Math.max(12,Math.min(innerHeight-tip.offsetHeight-12,r.bottom+8))+'px'};
 const hide=()=>{tip?.remove();link.removeAttribute('aria-describedby')};link.addEventListener('mouseenter',show);link.addEventListener('focus',show);link.addEventListener('mouseleave',hide);link.addEventListener('blur',hide);link.addEventListener('keydown',e=>{if(e.key==='Escape')hide()});
}
// All sound sources share a stop request, including native media controls.
document.addEventListener('play',e=>{if(e.target.matches('audio,video')){document.dispatchEvent(new CustomEvent('init-audio',{detail:e.target}));document.querySelectorAll('audio,video').forEach(m=>{if(m!==e.target)m.pause()})}},true);
document.addEventListener('init-audio',e=>document.querySelectorAll('audio,video').forEach(m=>{if(m!==e.detail)m.pause()}));
const pause=()=>{document.dispatchEvent(new CustomEvent('init-audio',{detail:null}));document.querySelectorAll('audio,video').forEach(m=>m.pause())};
document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()});window.addEventListener('pagehide',pause);document.addEventListener('keydown',e=>{if(e.key==='Escape')pause()});
