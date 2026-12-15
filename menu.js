/* Dec 14 (renamed Dec 15 to I'm new here): every menu carries Start here (first) and Things that help (after The Club) */
(function(){
  [].forEach.call(document.querySelectorAll('details.mnav>div'),function(d){
    var hs=[].map.call(d.querySelectorAll('a'),function(a){return a.getAttribute('href')||''}).join(' ');
    if(!/start\.html/.test(hs)){var s=document.createElement('a');s.href='/start.html';s.textContent="I'm new here";d.insertBefore(s,d.firstChild);}
    if(!/things-that-help/.test(hs)){var t=document.createElement('a');t.href='/things-that-help.html';t.textContent='The Hingewell Shop';
      var club=[].filter.call(d.querySelectorAll('a'),function(a){return /club\.html/.test(a.getAttribute('href')||'')})[0];
      if(club&&club.nextSibling)d.insertBefore(t,club.nextSibling);else d.appendChild(t);}
  });
})();
/* Hingewell: the menu drops down smoothly from the top, and closes the same way. */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function setup(d){
    if(d.dataset.smooth) return; d.dataset.smooth='1';
    var s=d.querySelector('summary'), p=d.querySelector(':scope>div'), busy=false;
    if(!p.id) p.id='site-menu'; s.setAttribute('aria-controls',p.id); s.setAttribute('aria-expanded','false'); s.setAttribute('aria-label','Menu'); p.setAttribute('aria-label','Site menu');
    function sync(){ s.setAttribute('aria-expanded', d.classList.contains('is-open')?'true':'false'); }
    new MutationObserver(sync).observe(d,{attributes:true,attributeFilter:['class']});
    function open(){ d.setAttribute('open',''); void p.offsetHeight; d.classList.add('is-open'); }
    function close(){
      if(!d.hasAttribute('open')) return;
      d.classList.remove('is-open');
      if(reduce){ d.removeAttribute('open'); return; }
      busy=true;
      var done=function(){ if(!d.classList.contains('is-open')) d.removeAttribute('open'); busy=false; p.removeEventListener('transitionend',onEnd); };
      var onEnd=function(e){ if(e.target===p) done(); };
      p.addEventListener('transitionend',onEnd); setTimeout(done,800);
    }
    var hoverOpenedAt=0;
    s.addEventListener('click',function(e){ e.preventDefault(); e.stopImmediatePropagation(); if(busy) return;
      if(d.classList.contains('is-open')){ if(Date.now()-hoverOpenedAt<700) return; close(); } else open(); });
    d.addEventListener('click',function(e){
      if(e.target===d){ e.stopImmediatePropagation(); close(); }
      else if(e.target.closest('a')){ e.stopImmediatePropagation(); d.classList.remove('is-open'); }
    },true);
    document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&d.classList.contains('is-open')){ close(); s.focus(); } });
    /* On a computer: once the mouse has been inside the menu, moving it out closes the menu */
    if(window.matchMedia&&matchMedia('(hover: hover) and (pointer: fine)').matches){
      var inside=false,t=null;
      p.addEventListener('mouseenter',function(){inside=true;clearTimeout(t);});
      p.addEventListener('mouseleave',function(e){
        if(!inside||!d.classList.contains('is-open')) return;
        if(e.relatedTarget&&s.contains(e.relatedTarget)) return;
        t=setTimeout(function(){inside=false;close();},250);
      });
      s.addEventListener('mouseenter',function(){clearTimeout(t); if(!d.classList.contains('is-open')&&!busy){ open(); hoverOpenedAt=Date.now(); }});
      s.addEventListener('mouseleave',function(e){
        if(e.relatedTarget&&p.contains(e.relatedTarget)) return;
        clearTimeout(t); t=setTimeout(function(){ if(!inside) close(); },350);
      });
    }
  }
  function init(){ [].forEach.call(document.querySelectorAll('details.mnav'),setup); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();

/* Big menu: links on the left, a picture and one line on the right that change as you point at each link */
(function(){
  var M={
    'guide':['/images/cover-habits-rust.jpg','7 Bad Habits for Arthritis, free in your inbox.'],
    'book':['/images/cover-joint-reset.jpg','The Joint Reset: what to try, and how to start.'],
    'course-info':['https://images.pexels.com/photos/8436937/pexels-photo-8436937.jpeg?auto=compress&cs=tinysrgb&w=900','The Program: one small step a day, at your own pace.'],
    'club':['https://images.pexels.com/photos/3760554/pexels-photo-3760554.jpeg?auto=compress&cs=tinysrgb&w=900','The Club: one focus a month, from $9 a month.'],
    'shop':['https://images.pexels.com/photos/5386480/pexels-photo-5386480.jpeg?auto=compress&cs=tinysrgb&w=900','Every price in one place. Sales tax, where it applies, is shown before you pay.'],
    '#shop':['https://images.pexels.com/photos/5386480/pexels-photo-5386480.jpeg?auto=compress&cs=tinysrgb&w=900','Every price in one place. Sales tax, where it applies, is shown before you pay.'],
    'about-hingewell':['https://images.pexels.com/photos/1417249/pexels-photo-1417249.jpeg?auto=compress&cs=tinysrgb&w=900','We read the studies, then explain them in plain words.'],
    'start':['https://images.pexels.com/photos/9895729/pexels-photo-9895729.jpeg?auto=compress&cs=tinysrgb&w=900',"I'm new here: tell us what is hardest, get three steps for today."],
    'things-that-help':['https://images.pexels.com/photos/6868622/pexels-photo-6868622.jpeg?auto=compress&cs=tinysrgb&w=900','The Hingewell Shop: products we picked to make home life with arthritis easier.'],
    'contact':['https://images.pexels.com/photos/5257554/pexels-photo-5257554.jpeg?auto=compress&cs=tinysrgb&w=900','Write to us. A real person writes back.'],
    'circle':['https://images.pexels.com/photos/8172782/pexels-photo-8172782.jpeg?auto=compress&cs=tinysrgb&w=900','The Circle: a small group, opening in January 2027.']
  };
  function key(h){h=h||'';if(h.indexOf('#shop')>-1)return '#shop';var m=h.replace(/^.*\//,'').replace(/\.html.*$/,'').replace(/#.*$/,'');return m;}
  function build(d){
    var p=d.querySelector(':scope>div'); if(!p||p.querySelector('.mlinks')) return;
    var links=[].slice.call(p.querySelectorAll(':scope>a')); if(!links.length) return;
    var L=document.createElement('div'); L.className='mlinks'; links.forEach(function(a){L.appendChild(a);});
    [].slice.call(p.childNodes).forEach(function(n){ if(n.nodeType===3) p.removeChild(n); });
    var R=document.createElement('div'); R.className='mprev'; R.setAttribute('aria-hidden','true');
    var im=document.createElement('img'); im.alt=''; im.loading='eager'; im.decoding='async'; var cap=document.createElement('p');
    R.appendChild(im); R.appendChild(cap); p.appendChild(L); p.appendChild(R);
    function show(a){var k=M[key(a.getAttribute('href'))]||M['guide'];
      if(im.getAttribute('src')!==k[0]){R.classList.add('swap');setTimeout(function(){im.src=k[0];cap.textContent=k[1];R.classList.remove('swap');},140);}else{cap.textContent=k[1];}
      links.forEach(function(x){x.classList.toggle('on',x===a);});}
    links.forEach(function(a){a.addEventListener('mouseenter',function(){show(a)});a.addEventListener('focus',function(){show(a)});});
    show(links.filter(function(x){return x.hasAttribute('aria-current');})[0]||links[0]);
  }
  function init(){[].forEach.call(document.querySelectorAll('details.mnav'),build);}
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();

/* Dec 14: outside the menu, the top row only shows Start here and Things that help. Everything else stays in the menu. */
(function(){
  function trim(){[].forEach.call(document.querySelectorAll('.hd .nav'),function(n){
    var here=location.pathname.replace(/^\//,'');
    n.innerHTML='';
    [['/start.html',"I'm new here"],['/things-that-help.html','The Hingewell Shop']].forEach(function(x){
      var a=document.createElement('a');a.href=x[0];a.textContent=x[1];
      if(here===x[0].slice(1))a.setAttribute('aria-current','page');n.appendChild(a);});
  });}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',trim);else trim();
})();

/* Dec 14: phones and tablets have no hover, so the menu picture gently changes on its own while the menu is open */
(function(){
  if(!(window.matchMedia&&matchMedia('(hover: none)').matches))return;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var timer=0,i=0;
  function tick(d){var ls=d.querySelectorAll('.mlinks a');if(!ls.length)return;i=(i+1)%ls.length;
    [].forEach.call(ls,function(x){x.classList.remove('on')});ls[i].classList.add('on');ls[i].dispatchEvent(new Event('mouseenter'));}
  function watch(d){new MutationObserver(function(){var open=d.hasAttribute('open')||d.classList.contains('is-open');
    clearInterval(timer);if(open){i=-1;tick(d);timer=setInterval(function(){tick(d)},2600);}}).observe(d,{attributes:true,attributeFilter:['open','class']});}
  function init(){[].forEach.call(document.querySelectorAll('details.mnav'),watch);}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
