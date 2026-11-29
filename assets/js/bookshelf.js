
(()=>{
 const root=document.getElementById('reader-shelf'), get=s=>root.querySelector(s);
 const search=get('input'),category=get('[data-cat]'),priority=get('[data-pr]'),jump=get('[data-page]'),prev=get('[data-prev]'),next=get('[data-next]'),cards=[...root.querySelectorAll('article')];
 let page=0;const size=16;
 function show(){
 const term=search.value.trim().toLocaleLowerCase();
 const found=cards.filter(c=>(!category.value||c.dataset.cat===category.value)&&(!priority.value||c.dataset.pr===priority.value)&&c.textContent.toLocaleLowerCase().includes(term));
 const pages=Math.ceil(found.length/size);page=Math.min(Math.max(0,page),Math.max(0,pages-1));
 const start=page*size,end=Math.min(found.length,start+size),visible=new Set(found.slice(start,end));
 cards.forEach(c=>c.hidden=!visible.has(c));get('[data-count]').textContent=found.length?'显示第 '+(start+1)+'–'+end+' 本，共 '+found.length+' 本':'0 本';
 get('.rs-empty').hidden=!!found.length;get('.rs-foot').hidden=pages<2;
 jump.replaceChildren(...Array.from({length:pages},(_,n)=>new Option('第 '+(n+1)+' 页',n)));
 jump.value=page;prev.disabled=page===0;next.disabled=page===pages-1;
 }
 function filter(){page=0;show()}
 function navigate(n){page=n;show();if(root.getBoundingClientRect().top<0)root.scrollIntoView({block:'start'})}
 search.addEventListener('input',filter);category.addEventListener('change',filter);priority.addEventListener('change',filter);jump.addEventListener('change',()=>navigate(Number(jump.value)));prev.addEventListener('click',()=>navigate(page-1));next.addEventListener('click',()=>navigate(page+1));show()
})();
