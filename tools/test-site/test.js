/* Hingewell TEST SITE switches. Each idea can be turned off to compare with the live look. Saved in this browser only. */
(function(){
  var KEYS=[
    ['poster','Poster hero (halftone cut-out, magazine corners)','Charles Liu style, six-word headline',0],
    ['carousel','"Five minutes, one chair" carousel','Slide 2 stands alone, recap slide, numbers, site mark',0],
    ['screen','Inside the Program (honest built screen)','Simplified picture built in code from real Program words',0],
    ['art','Kit art: stripes, dawn glow, night glow','Wordless pictures from the poster kit',0],
    ['fonts','New fonts (Gloock and Work Sans)','From the free canvas-design font set',0],
    ['thin','Thin italic accents (Instrument Serif)','Thin type is harder to read for 50+ readers',1],
    ['floor','Nothing smaller than 17px','Raises captions, fine print and labels',0],
    ['keyword','"Comment MORNINGS" band','Someone must answer every comment by hand',1],
    ['hero3d','3D look on the hero photo (word behind him, he lifts forward)','Charles Liu hero-effects ladder; he is cut out with a mask',0,1],
    ['polish','Page polish (new design rules, Dec 14)','Body lines at 1.5, headings closer to their text, layered shadows, a bigger main button, balanced headings',0,1]
  ];
  var root=document.documentElement, store={};
  try{store=JSON.parse(localStorage.getItem('hw-test2')||'{}')}catch(e){}
  var DEF={};KEYS.forEach(function(k){DEF[k[0]]=!!k[4]});
  function on(k){return k in store?store[k]!==false:DEF[k]}
  function pal(){return store.pal||'brand'}
  function apply(){
    KEYS.forEach(function(k){root.classList.toggle('t-'+k[0],on(k[0]))});
    root.classList.remove('t-pal-winter','t-pal-golden');
    if(pal()!=='brand')root.classList.add('t-pal-'+pal());
  }
  function save(){try{localStorage.setItem('hw-test2',JSON.stringify(store))}catch(e){}}
  apply();
  document.addEventListener('DOMContentLoaded',function(){
    var live=location.pathname.replace(/^\/test-site\//,'/');
    var p=document.createElement('div');p.className='tpanel';
    var h='<button type="button" aria-expanded="false">Test site: switches</button><div class="tp" role="dialog" aria-label="Test switches"><span class="live">Test site. Nothing here is live. <a href="'+live+'">See this page on the live site</a></span><h3>Turn ideas on or off</h3><p>The page starts identical to the live site, with only the new page polish on. Tick an idea to try it, or untick page polish to compare.</p>';
    KEYS.forEach(function(k){h+='<label><input type="checkbox" data-k="'+k[0]+'"'+(on(k[0])?' checked':'')+'><span>'+k[1]+(k[3]?'<span class="clash">clashes</span>':'')+'<small>'+k[2]+'</small></span></label>'});
    h+='<label style="display:block"><span>Colors<small>Theme Factory palettes</small></span><select data-pal><option value="brand">Our brand teal and gold</option><option value="winter">Winter (Arctic Frost)</option><option value="golden">Golden hour</option></select></label></div>';
    p.innerHTML=h;document.body.appendChild(p);
    var btn=p.querySelector('button');
    btn.onclick=function(){var o=p.classList.toggle('open');btn.setAttribute('aria-expanded',o)};
    p.querySelectorAll('input[data-k]').forEach(function(c){c.onchange=function(){store[c.dataset.k]=c.checked;save();apply()}});
    var s=p.querySelector('select');s.value=pal();s.onchange=function(){store.pal=s.value;save();apply()};
    var cv=document.querySelector('.cv');
    document.querySelectorAll('.cv-nav button').forEach(function(b){b.onclick=function(){
      var w=cv.querySelector('.sl').getBoundingClientRect().width+16;cv.scrollBy({left:(b.dataset.d==='1'?w:-w),behavior:'smooth'})}});
  });
})();
