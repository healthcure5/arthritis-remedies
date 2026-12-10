/* Hingewell: language picker next to the menu. Uses Google's free page translator. */
(function(){
  var LANGS=[
    ['en','English','English'],['es','Español','Spanish'],['fr','Français','French'],['pt','Português','Portuguese'],
    ['de','Deutsch','German'],['it','Italiano','Italian'],['ht','Kreyòl ayisyen','Haitian Creole'],['tl','Tagalog','Filipino'],
    ['vi','Tiếng Việt','Vietnamese'],['zh-CN','中文 (简体)','Chinese, simplified'],['zh-TW','中文 (繁體)','Chinese, traditional'],['ja','日本語','Japanese'],
    ['ko','한국어','Korean'],['hi','हिन्दी','Hindi'],['ar','العربية','Arabic'],['ru','Русский','Russian'],
    ['pl','Polski','Polish'],['tr','Türkçe','Turkish'],['nl','Nederlands','Dutch'],['uk','Українська','Ukrainian']
  ];
  function cur(){var m=document.cookie.match(/(?:^|;\s*)googtrans=\/[^\/]+\/([^;]+)/);return m?decodeURIComponent(m[1]):'en'}
  function setLang(code){
    var alt=document.querySelector('link[rel=alternate][hreflang="'+code+'"]'); if(alt&&alt.href.split('#')[0]!==location.href.split('#')[0]){ try{localStorage.setItem('hcLang',code)}catch(e){} location.href=alt.href; return; }
    var host=location.hostname, base=host.replace(/^www\./,''), past='expires=Thu, 01 Jan 1970 00:00:00 GMT';
    ['', ';domain='+host, ';domain=.'+base].forEach(function(d){document.cookie='googtrans=;path=/;'+past+d});
    if(code!=='en'){var v='/en/'+code;document.cookie='googtrans='+v+';path=/';document.cookie='googtrans='+v+';path=/;domain=.'+base}
    try{localStorage.setItem('hcLang',code)}catch(e){}
    location.reload();
  }
  var css=document.createElement('style');
  css.textContent=
    '.hl-wrap{position:relative;display:inline-flex;align-items:center;margin-left:auto;margin-right:10px;flex:0 0 auto}'+
    '.hl-btn{display:inline-flex;align-items:center;gap:7px;min-height:44px;padding:0 13px;border-radius:999px;border:1.5px solid rgba(128,128,128,.5);border-color:color-mix(in srgb,currentColor 35%,transparent);background:transparent;color:inherit;font:700 15px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent}'+
    '.hl-btn:hover{border-color:currentColor}.hl-btn:focus-visible{outline:3px solid #2E7D80;outline-offset:2px}'+
    '.hl-btn svg{width:19px;height:19px;flex:0 0 auto}'+
    '.hl-pop{position:absolute;right:0;top:calc(100% + 10px);z-index:1000;width:min(440px,calc(100vw - 24px));max-height:min(70vh,560px);max-height:min(70dvh,560px);overflow:auto;-webkit-overflow-scrolling:touch;background:#fff;color:#14282B;border:1px solid #E3DED4;border-radius:18px;box-shadow:0 24px 60px rgba(6,40,48,.22);padding:14px;opacity:0;transform:translateY(-6px);pointer-events:none;transition:opacity .2s,transform .2s}'+
    '.hl-wrap.open .hl-pop{opacity:1;transform:none;pointer-events:auto}'+
    '.hl-pop p{margin:2px 6px 10px;font:700 14px/1.3 "Plus Jakarta Sans",Inter,system-ui,sans-serif;color:#4A5B5E}'+
    '.hl-grid{display:grid;grid-template-columns:1fr 1fr;gap:4px}'+
    '.hl-grid button{display:flex;flex-direction:column;align-items:flex-start;gap:2px;min-height:52px;padding:8px 12px;border:0;border-radius:12px;background:transparent;color:#14282B;text-align:left;cursor:pointer;font:700 16px/1.2 "Plus Jakarta Sans",Inter,system-ui,sans-serif}'+
    '.hl-grid button span{font-size:12.5px;font-weight:600;color:#5C6B6E}'+
    '.hl-grid button:hover,.hl-grid button:focus-visible{background:#EEF6F6;outline:none}'+
    '.hl-grid button[aria-current="true"]{background:#2E7D80;color:#fff}.hl-grid button[aria-current="true"] span{color:#DDF1F1}'+
    '.hl-note{margin:10px 6px 2px;font:500 12.5px/1.45 Inter,system-ui,sans-serif;color:#6A777A}'+
    '.hl-float{position:fixed;left:max(14px,env(safe-area-inset-left));bottom:max(14px,env(safe-area-inset-bottom));z-index:900;margin:0}.hl-float .hl-btn{background:#fff;color:#14282B;border-color:#D9D3C7;box-shadow:0 6px 20px rgba(0,0,0,.15)}.hl-float .hl-pop{top:auto!important;bottom:calc(100% + 10px);left:0;right:auto}'+
    '@media (max-width:640px){.hl-btn{padding:0 11px;font-size:14px}.hl-btn b{display:none}.hl-wrap:not(.hl-float) .hl-pop{position:fixed;left:12px;right:12px;top:72px;width:auto}.hl-float .hl-pop{width:calc(100vw - 28px)}}'+
    '@media (prefers-reduced-motion:reduce){.hl-pop{transition:none}}'+
    /* hide Google's own bar and pop-ups */
    'iframe.skiptranslate,.goog-te-banner-frame,#goog-gt-tt,.goog-te-balloon-frame,.goog-tooltip,.VIpgJd-ZVi9od-ORHb-OEVmcd,.VIpgJd-ZVi9od-aZ2wEe-wOHMyf,.VIpgJd-yAWNEb-L7lbkb{display:none!important}'+
    'body{top:0!important}.goog-text-highlight{background:none!important;box-shadow:none!important}#google_translate_element{display:none}';
  document.head.appendChild(css);


  /* labels checked by hand (lang/<code>.json), so short words never come out wrong */
  function lockLabels(map,code){
    var all=document.body.querySelectorAll('a,button,summary,label,th,td,h1,h2,h3,h4,h5,li,span,b,strong,small,em,i,p,div,dt,dd,option,text,tspan');
    for(var x=0;x<all.length;x++){var el=all[x];if(el.children.length||el.closest('.hl-wrap,.notranslate,script,style'))continue;
      var t=el.textContent.replace(/\s+/g,' ').trim();if(!t||!map[t])continue;
      var p=el.parentElement&&el.parentElement.closest('p,li,td,h1,h2,h3');if(p&&p!==el&&p.textContent.replace(/\s+/g,' ').trim()!==t)continue;
      el.textContent=map[t];el.classList.add('notranslate');el.setAttribute('translate','no');el.setAttribute('lang',code)}
    var hs=document.body.querySelectorAll('h1,h2,h3');var squash={};for(var key in map)squash[key.replace(/\s+/g,'')]=map[key];
    for(var y=0;y<hs.length;y++){var h=hs[y];if(!h.children.length||h.closest('.notranslate'))continue;var q=h.textContent.replace(/\s+/g,'');if(squash[q]){h.textContent=squash[q];h.classList.add('notranslate');h.setAttribute('translate','no');h.setAttribute('lang',code)}}
  }
  function build(){
    if(document.querySelector('.hl-wrap'))return;
    var hd=null;[].some.call(document.querySelectorAll('header'),function(h){if(h.querySelector('nav,.brand,.logo,.hc-brand,a[href="/"],a[href="index.html"],a[href="../index.html"]')){hd=h;return true}});
    var app=/\/(program|my-plan|club-members)/.test(location.pathname);var floating=!hd||app;if(floating)hd=document.body;
    var code=cur(), now=LANGS.filter(function(l){return l[0]===code})[0]||LANGS[0];
    var w=document.createElement('div');w.className='hl-wrap notranslate';w.setAttribute('translate','no');
    w.innerHTML='<button type="button" class="hl-btn" aria-haspopup="true" aria-expanded="false" aria-label="Language: '+now[2]+'. Change language">'+
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9.2"/><path d="M2.8 12h18.4M12 2.8c2.6 2.6 3.9 5.6 3.9 9.2s-1.3 6.6-3.9 9.2M12 2.8C9.4 5.4 8.1 8.4 8.1 12s1.3 6.6 3.9 9.2"/></svg>'+
      '<b>'+(code==='en'?'Language':now[1])+'</b></button>'+
      '<div class="hl-pop" role="dialog" aria-label="Choose a language"><p>Read this site in your language</p><div class="hl-grid"></div>'+
      '<p class="hl-note">Translated automatically by Google, so some wording may be off.</p></div>';
    var g=w.querySelector('.hl-grid');
    LANGS.forEach(function(l){var b=document.createElement('button');b.type='button';b.setAttribute('lang',l[0]);if(l[0]===code)b.setAttribute('aria-current','true');
      b.innerHTML=l[1]+(l[1]!==l[2]?'<span>'+l[2]+'</span>':'');b.addEventListener('click',function(){if(l[0]===cur()){close();return}setLang(l[0])});g.appendChild(b)});
    var btn=w.querySelector('.hl-btn');
    function open(){if(innerWidth<=640&&!floating){var hb=hd.getBoundingClientRect().bottom;w.querySelector('.hl-pop').style.top=Math.max(8,Math.min(hb,innerHeight*.4))+8+'px'}else w.querySelector('.hl-pop').style.top='';w.classList.add('open');btn.setAttribute('aria-expanded','true');var pp=w.querySelector('.hl-pop'),pr=pp.getBoundingClientRect();pp.style.maxHeight=Math.max(240,(floating?pr.bottom:innerHeight-pr.top)-12)+'px';var c=g.querySelector('[aria-current]');if(c)c.focus({preventScroll:true})}
    function close(){w.classList.remove('open');btn.setAttribute('aria-expanded','false')}
    btn.addEventListener('click',function(e){e.stopPropagation();w.classList.contains('open')?close():open()});
    document.addEventListener('click',function(e){if(!w.contains(e.target))close()});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&w.classList.contains('open')){close();btn.focus()}});
    /* place it just before the menu button, or at the end of the header row */
    if(floating){w.classList.add('hl-float');document.body.appendChild(w)}
    else{var menu=hd.querySelector('details.mnav, details, .menu-btn, button[aria-label*="enu"]'),brand=hd.querySelector('.brand,.logo,.hc-brand,a[href="/"],a[href="index.html"],a[href="../index.html"]');
      if(menu&&menu.parentNode){menu.parentNode.insertBefore(w,menu)}
      else if(brand&&brand.parentNode){brand.parentNode.insertBefore(w,brand.nextSibling);w.style.marginRight='0'}
      else{var row=hd.firstElementChild&&hd.children.length===1?hd.firstElementChild:hd;row.appendChild(w)}}
    function fit(){if(floating)return;var p=w.previousElementSibling,vis=p&&p!==hd.querySelector('a')&&p.previousElementSibling&&getComputedStyle(p).display!=='none';w.style.marginLeft=vis?'0':'auto'}
    fit();var lw=innerWidth;addEventListener('resize',function(){if(innerWidth!==lw){lw=innerWidth;fit()}});
    /* keep the brand name in English */
    document.querySelectorAll('.brand,.logo,[class*="brand"]').forEach(function(el){el.classList.add('notranslate');el.setAttribute('translate','no')});
  }
  function translate(){
    if(cur()==='en')return;
    var code=cur(),done=false;
    function startGoogle(){if(done)return;done=true;
    /* keep the name "Hingewell" in English everywhere on the page */
    var KRE=/Hingewell Co|Hingewell|The Joint Reset|Hingewell App|7 Bad Habits for Arthritis/;var tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return KRE.test(n.nodeValue)&&!(n.parentNode.closest&&n.parentNode.closest('script,style,.notranslate'))?1:3}}),list=[],n;
    while(n=tw.nextNode())list.push(n);
    list.forEach(function(t){var parts=t.nodeValue.split(/(Hingewell Co|Hingewell|The Joint Reset|Hingewell App|7 Bad Habits for Arthritis)/),f=document.createDocumentFragment();for(var i=0;i<parts.length;i++){var p=parts[i];if(i%2){var sp=document.createElement('span');sp.className='notranslate';sp.setAttribute('translate','no');var nx=parts[i+1]||'',tail=/^\s/.test(nx)?' ':'',lead=(i>0&&/\s$/.test(parts[i-1]))?' ':'';sp.textContent=lead+p+tail;if(tail)parts[i+1]=nx.replace(/^\s/,'');f.appendChild(sp)}else{if(i+1<parts.length&&/\s$/.test(p))p=p.replace(/\s$/,'');if(p)f.appendChild(document.createTextNode(p))}}t.parentNode.replaceChild(f,t)});
    var d=document.createElement('div');d.id='google_translate_element';document.body.appendChild(d);
    window.hcGT=function(){try{new google.translate.TranslateElement({pageLanguage:'en',autoDisplay:false},'google_translate_element')}catch(e){}};
    var s=document.createElement('script');s.src='https://translate.google.com/translate_a/element.js?cb=hcGT';s.async=true;document.body.appendChild(s);
    if(cur()==='ar')document.documentElement.setAttribute('lang','ar');
    }
    fetch('/lang/'+encodeURIComponent(code)+'.json?v=5').then(function(r){return r.ok?r.json():null}).then(function(m){if(m)lockLabels(m,code);startGoogle()}).catch(startGoogle);
    setTimeout(startGoogle,2500);
  }
  /* first visit: show the site in the visitor's own language if we offer it (they can switch back with the picker) */
  function auto(){
    try{ var st=localStorage.getItem('hcLang'); if(st){ if(st!=='en'){ var a2=document.querySelector('link[rel=alternate][hreflang="'+st+'"]'); if(a2){ location.replace(a2.href); return true; } } return false; } }catch(e){ return false; }
    if(cur()!=='en') return false;
    var codes=LANGS.map(function(l){return l[0]}), prefs=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'en']);
    for(var i=0;i<prefs.length;i++){
      var p=String(prefs[i]||'').toLowerCase(), pick=null;
      if(p.indexOf('en')===0){ try{localStorage.setItem('hcLang','en')}catch(e){} return false; }
      if(p.indexOf('zh')===0) pick=(/tw|hk|mo|hant/.test(p))?'zh-TW':'zh-CN';
      else { var b=p.split('-')[0]; if(b==='fil') b='tl'; if(codes.indexOf(b)>-1) pick=b; }
      if(pick){ var alt=document.querySelector('link[rel=alternate][hreflang="'+pick+'"]'); if(alt){ try{localStorage.setItem('hcLang',pick)}catch(e){} location.replace(alt.href); return true; } setLang(pick); return true; }
    }
    try{localStorage.setItem('hcLang','en')}catch(e){}
    return false;
  }
  function go(){ if(auto()) return; build();translate()}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
