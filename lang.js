/* Hinge Care: language picker next to the menu. Uses Google's free page translator. */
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


  /* labels checked by hand, so they never come out wrong (order: es fr pt de it ht tl vi zh-CN zh-TW ja ko hi ar ru pl tr nl uk) */
  var ORDER=['es','fr','pt','de','it','ht','tl','vi','zh-CN','zh-TW','ja','ko','hi','ar','ru','pl','tr','nl','uk'];
  var FIX={
   'The Book':'El libro|Le livre|O livro|Das Buch|Il libro|Liv la|Ang Aklat|Cuốn sách|书籍|書籍|本|책|पुस्तक|الكتاب|Книга|Książka|Kitap|Het boek|Книга',
   'The Program':'El programa|Le programme|O programa|Das Programm|Il programma|Pwogram nan|Ang Programa|Chương trình|课程|課程|プログラム|프로그램|कार्यक्रम|البرنامج|Программа|Program|Program|Het programma|Програма',
   'The Club':'El club|Le club|O clube|Der Club|Il club|Klib la|Ang Club|Câu lạc bộ|俱乐部|俱樂部|クラブ|클럽|क्लब|النادي|Клуб|Klub|Kulüp|De club|Клуб',
   'Free book':'Libro gratis|Livre gratuit|Livro grátis|Gratis-Buch|Libro gratuito|Liv gratis|Libreng aklat|Sách miễn phí|免费书|免費書|無料の本|무료 책|मुफ़्त पुस्तक|كتاب مجاني|Бесплатная книга|Darmowa książka|Ücretsiz kitap|Gratis boek|Безкоштовна книга',
   'Start free':'Empieza gratis|Commencer gratuitement|Comece grátis|Kostenlos starten|Inizia gratis|Kòmanse gratis|Magsimula nang libre|Bắt đầu miễn phí|免费开始|免費開始|無料で始める|무료로 시작|मुफ़्त शुरू करें|ابدأ مجانًا|Начать бесплатно|Zacznij za darmo|Ücretsiz başla|Gratis beginnen|Почати безкоштовно',
   'Prices':'Precios|Prix|Preços|Preise|Prezzi|Pri|Mga presyo|Giá|价格|價格|料金|가격|कीमतें|الأسعار|Цены|Ceny|Fiyatlar|Prijzen|Ціни',
   'About':'Quiénes somos|À propos|Sobre nós|Über uns|Chi siamo|Sou nou|Tungkol sa amin|Giới thiệu|关于我们|關於我們|私たちについて|소개|हमारे बारे में|من نحن|О нас|O nas|Hakkımızda|Over ons|Про нас',
   'Contact':'Contacto|Contact|Contato|Kontakt|Contatti|Kontak|Makipag-ugnayan|Liên hệ|联系我们|聯絡我們|お問い合わせ|문의|संपर्क|اتصل بنا|Контакты|Kontakt|İletişim|Contact|Контакти',
   'Get the free book':'Consigue el libro gratis|Obtenir le livre gratuit|Receba o livro grátis|Gratis-Buch holen|Ricevi il libro gratuito|Pran liv gratis la|Kunin ang libreng aklat|Nhận sách miễn phí|领取免费书|領取免費書|無料の本を受け取る|무료 책 받기|मुफ़्त पुस्तक पाएँ|احصل على الكتاب المجاني|Получить бесплатную книгу|Odbierz darmową książkę|Ücretsiz kitabı al|Ontvang het gratis boek|Отримати безкоштовну книгу',
   'See prices':'Ver precios|Voir les prix|Ver preços|Preise ansehen|Vedi i prezzi|Wè pri yo|Tingnan ang presyo|Xem giá|查看价格|查看價格|料金を見る|가격 보기|कीमतें देखें|عرض الأسعار|Посмотреть цены|Zobacz ceny|Fiyatları gör|Bekijk prijzen|Переглянути ціни'
  };
  var KEEP=['Hinge Care','The Joint Reset','Hinge App'];
  function lockLabels(code){
    var k=ORDER.indexOf(code);if(k<0)return;
    document.querySelectorAll('a,button,summary').forEach(function(el){if(el.children.length)return;var t=el.textContent.trim();if(FIX[t]){el.textContent=FIX[t].split('|')[k];el.classList.add('notranslate');el.setAttribute('translate','no');el.setAttribute('lang',code)}});
  }
  function build(){
    if(document.querySelector('.hl-wrap'))return;
    var hd=null;[].some.call(document.querySelectorAll('header'),function(h){if(h.querySelector('nav,.brand,.logo,.hc-brand,a[href="/"],a[href="index.html"],a[href="../index.html"]')){hd=h;return true}});
    var floating=!hd;if(floating)hd=document.body;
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
    fit();addEventListener('resize',fit);
    /* keep the brand name in English */
    document.querySelectorAll('.brand,.logo,[class*="brand"]').forEach(function(el){el.classList.add('notranslate');el.setAttribute('translate','no')});
  }
  function translate(){
    if(cur()==='en')return;
    /* keep the name "Hinge Care" in English everywhere on the page */
    lockLabels(cur());var KRE=/Hinge Care|The Joint Reset|Hinge App/;var tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return KRE.test(n.nodeValue)&&!(n.parentNode.closest&&n.parentNode.closest('script,style,.notranslate'))?1:3}}),list=[],n;
    while(n=tw.nextNode())list.push(n);
    list.forEach(function(t){var parts=t.nodeValue.split(/(Hinge Care|The Joint Reset|Hinge App)/),f=document.createDocumentFragment();for(var i=0;i<parts.length;i++){var p=parts[i];if(i%2){var sp=document.createElement('span');sp.className='notranslate';sp.setAttribute('translate','no');var nx=parts[i+1]||'',tail=/^\s/.test(nx)?' ':'';sp.textContent=p+tail;if(tail)parts[i+1]=nx.replace(/^\s/,'');f.appendChild(sp)}else if(p)f.appendChild(document.createTextNode(p))}t.parentNode.replaceChild(f,t)});
    var d=document.createElement('div');d.id='google_translate_element';document.body.appendChild(d);
    window.hcGT=function(){try{new google.translate.TranslateElement({pageLanguage:'en',autoDisplay:false},'google_translate_element')}catch(e){}};
    var s=document.createElement('script');s.src='https://translate.google.com/translate_a/element.js?cb=hcGT';s.async=true;document.body.appendChild(s);
    if(cur()==='ar')document.documentElement.setAttribute('lang','ar');
  }
  function go(){build();translate()}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
