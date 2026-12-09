/* Reader quotes. Shows nothing until quotes.json holds real, approved quotes.
   Each entry: {"text":"...","name":"First name","age":67,"place":"Ohio","about":"book|guide|program|club","stars":5}
   Only add quotes from people who ticked "OK to share" on review.html. */
(function(){
  var box=document.getElementById('reader-quotes'); if(!box) return;
  var want=box.getAttribute('data-about');
  fetch('/quotes.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():[]}).then(function(q){
    q=(q||[]).filter(function(x){return x&&x.text&&x.name&&(!want||x.about===want)});
    if(!q.length) return;
    var st=document.createElement('style');
    st.textContent='.rq{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin-top:22px}.rq figure{margin:0;background:#fff;border:1px solid #DCE5E2;border-radius:16px;padding:22px}.rq .st{color:#C8961E;font-size:18px;letter-spacing:2px}.rq blockquote{margin:10px 0 14px;font-size:18px;line-height:1.55}.rq figcaption{font-weight:700;color:#1D4B52}';
    document.head.appendChild(st);
    var g=document.createElement('div'); g.className='rq';
    q.slice(0,6).forEach(function(x){
      var f=document.createElement('figure');
      var s=document.createElement('div'); s.className='st'; var n=Math.max(1,Math.min(5,x.stars||5)); s.textContent='★'.repeat(n); s.setAttribute('aria-label',n+' out of 5 stars');
      var b=document.createElement('blockquote'); b.textContent='“'+x.text+'”';
      var c=document.createElement('figcaption'); c.textContent=x.name+(x.age?', '+x.age:'')+(x.place?', '+x.place:'');
      f.appendChild(s); f.appendChild(b); f.appendChild(c); g.appendChild(f);
    });
    box.querySelector('.w').appendChild(g); box.hidden=false;
  }).catch(function(){});
})();
