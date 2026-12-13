/* Hingewell Doctor Visit One-Pager. Everything stays in this browser (localStorage). */
(function(){
var KEY='hw-doctor-visit-v1';
var A={};try{A=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){A={}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(A))}catch(e){}}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function they(){return A.who==='someone'}
function W(me,them){return they()?them:me}

var JOINTS=[
 ['fingers','Fingers',1],['thumbs','Thumbs',1],['wrists','Wrists',1],['elbows','Elbows',1],['shoulders','Shoulders',1],
 ['neck','Neck',0],['upperback','Upper back',0],['lowback','Lower back',0],['jaw','Jaw',0],
 ['hips','Hips',1],['knees','Knees',1],['ankles','Ankles',1],['feet','Feet and toes',1],['bigtoe','Big toe',1]
];
var ONE={fingers:'fingers',thumbs:'thumb',wrists:'wrist',elbows:'elbow',shoulders:'shoulder',hips:'hip',knees:'knee',ankles:'ankle',feet:'foot and toes',bigtoe:'big toe'};

var STEPS=[
 {id:'visit',title:function(){return 'Who is this page for?'},render:function(){
   return chips('who',[['me','Me'],['someone','Someone I care for']],1)+
   '<label class="dv-l" for="dv-name">'+W('Your name','Their name')+' <span>(optional, it goes at the top of the page)</span></label><input class="dv-in" id="dv-name" data-k="name" autocomplete="name" value="'+esc(A.name)+'">'+
   '<p class="dv-l">Who is the visit with?</p>'+chips('doc',[['family','Family doctor'],['rheum','Rheumatologist (joint specialist)'],['ortho','Bone and joint surgeon'],['pt','Physical therapist'],['other','Someone else']],1)+
   '<label class="dv-l" for="dv-date">Visit date <span>(optional)</span></label><input class="dv-in dv-short" type="date" id="dv-date" data-k="date" value="'+esc(A.date)+'">';
 }},
 {id:'joints',title:function(){return W('Where does it hurt or feel stiff?','Where does it hurt or feel stiff for them?')},render:function(){
   var h='<p class="dv-help">Tap left, right or both. Pick as many as you need.</p><div class="dv-joints">';
   JOINTS.forEach(function(j){
     var v=(A.joints||{})[j[0]]||'';
     h+='<div class="dv-jrow"><span class="dv-jn">'+j[1]+'</span><span class="dv-jbtns">';
     var opts=j[2]?[['L','Left'],['R','Right'],['B','Both']]:[['Y','Yes']];
     opts.forEach(function(o){h+='<button type="button" class="dv-jb'+(v===o[0]?' on':'')+'" aria-pressed="'+(v===o[0])+'" data-j="'+j[0]+'" data-v="'+o[0]+'" aria-label="'+j[1]+': '+o[1]+'">'+o[1]+'</button>'});
     h+='</span></div>';
   });
   h+='</div><label class="dv-l" for="dv-jother">Anywhere else?</label><input class="dv-in" id="dv-jother" data-k="jother" value="'+esc(A.jother)+'">';
   return h;
 }},
 {id:'swell',title:function(){return 'Do any of those joints swell, or feel warm?'},render:function(){
   return chips('swell',[['no','No swelling'],['some','Sometimes'],['often','Often'],['now','Swollen most days']],1)+
   '<p class="dv-l">What do you notice? <span>(pick any)</span></p>'+chips('swelltype',[['puffy','Puffy or swollen'],['warm','Warm to the touch'],['red','Red'],['squishy','Soft and squishy around the joint'],['bony','Hard, bony bumps']])+
   '<p class="dv-l">Photos of a bad day?</p>'+chips('photos',[['yes','Yes, on my phone'],['will','I\'ll take some'],['no','No']],1);
 }},
 {id:'morning',title:function(){return W('How long do your joints stay stiff after you wake up?','How long do their joints stay stiff after waking?')},render:function(){
   return '<p class="dv-help">Doctors ask this one a lot. It helps them tell kinds of arthritis apart. Your best guess is fine.</p>'+
   chips('stiff',[['0','Not stiff in the morning'],['15','Under 15 minutes'],['30','15 to 30 minutes'],['60','30 minutes to an hour'],['120','1 to 2 hours'],['121','More than 2 hours'],['all','Most of the day']],1)+
   '<p class="dv-l">Stiff at other times too? <span>(pick any)</span></p>'+chips('stifftimes',[['sit','After sitting a while'],['use','After using the joint a lot'],['evening','Worse by evening'],['cold','In cold or damp weather']]);
 }},
 {id:'pain',title:function(){return 'How much does it hurt?'},render:function(){
   return scale('painusual',W('On a usual day','On a usual day for them'))+scale('painworst','On the worst days')+
   '<p class="dv-l">Does it wake '+W('you','them')+' at night?</p>'+chips('night',[['no','No'],['some','Some nights'],['most','Most nights']],1)+
   '<p class="dv-l">What helps or hurts? <span>(pick any)</span></p>'+chips('pattern',[['movebetter','Better once moving'],['moveworse','Worse with activity'],['restbetter','Better with rest'],['restworse','Worse after rest'],['comesgoes','Comes and goes in flares'],['steady','Steady, every day']]);
 }},
 {id:'when',title:function(){return 'When did it start, and how is it changing?'},render:function(){
   return chips('since',[['weeks','A few weeks ago'],['months','A few months ago'],['1y','About a year ago'],['years','Years ago']],1)+
   '<label class="dv-l" for="dv-start">How did it start? <span>(optional: after an injury, an illness, slowly, suddenly)</span></label><input class="dv-in" id="dv-start" data-k="start" value="'+esc(A.start)+'">'+
   '<p class="dv-l">Lately it\'s</p>'+chips('trend',[['better','Getting better'],['same','About the same'],['worse','Getting worse'],['fast','Getting worse fast']],1);
 }},
 {id:'life',title:function(){return W('What does it stop you doing?','What does it stop them doing?')},render:function(){
   return '<p class="dv-help">This tells the doctor more than a pain number does.</p>'+chips('stops',[['stairs','Stairs'],['walk','Walking far'],['chair','Getting up from a chair'],['jars','Opening jars or bottles'],['buttons','Buttons, zips or writing'],['grip','Holding a cup or phone'],['sleep','Sleeping through the night'],['work','My work'],['drive','Driving'],['care','Caring for family'],['dress','Dressing or bathing'],['hobby','A hobby or sport']])+
   '<label class="dv-l" for="dv-want">The one thing '+W('you most want','they most want')+' back <span>(optional)</span></label><input class="dv-in" id="dv-want" data-k="want" placeholder="Picking up my grandson, a full day at work, gardening" value="'+esc(A.want)+'">';
 }},
 {id:'tried',title:function(){return W('What have you tried?','What have they tried?')},render:function(){
   var T=[['heat','Heat'],['ice','Ice'],['otc','Pain pills from the store'],['cream','Rubs or creams'],['supp','Supplements'],['brace','Braces or sleeves'],['pt','Physical therapy'],['exer','Exercise or stretching'],['food','Changing what I eat'],['weight','Losing weight'],['shot','Injections'],['rx','Prescription medicine']];
   var t=A.tried||{},h='<p class="dv-help">Tap once if it helped, twice if it helped a little, three times if it didn\'t help.</p><div class="dv-chips">';
   T.forEach(function(o){var v=t[o[0]]||'';var lab={'y':' · helped','s':' · a little','n':' · didn\'t help'}[v]||'';h+='<button type="button" class="dv-chip dv-tri'+(v?' on t-'+v:'')+'" data-t="'+o[0]+'" aria-label="'+o[1]+(lab?lab.replace(' · ',': '):'')+'">'+o[1]+'<em>'+lab+'</em></button>'});
   h+='</div><label class="dv-l" for="dv-meds">Medicines and supplements '+W('you take','they take')+' now <span>(optional, or just bring the bottles)</span></label><textarea class="dv-in" id="dv-meds" data-k="meds" rows="3">'+esc(A.meds)+'</textarea>';
   return h;
 }},
 {id:'other',title:function(){return 'Anything else going on?'},render:function(){
   return '<p class="dv-help">These can seem unrelated, but they help the doctor see the whole picture.</p>'+chips('other',[['tired','Very tired a lot'],['fever','Fevers'],['weight','Losing weight without trying'],['skin','Skin rash or psoriasis'],['nails','Pitted or changed nails'],['eyes','Red or sore eyes'],['dry','Dry eyes or dry mouth'],['numb','Numbness or tingling'],['backnight','Back pain at night that eases when moving'],['bowel','Bowel problems']])+
   '<p class="dv-l">In the family? <span>(pick any)</span></p>'+chips('family',[['ra','Rheumatoid arthritis'],['oa','Osteoarthritis'],['pso','Psoriasis'],['gout','Gout'],['lupus','Lupus'],['auto','Another immune condition'],['notsure','Not sure']]);
 }},
 {id:'qs',title:function(){return W('Your top questions','Their top questions')},render:function(){
   var Q=[['what','What do you think is causing this?'],['tests','Do I need any tests, and what will they show?'],['type','Could this be a kind of arthritis that needs early treatment?'],['meds','What are my treatment options, and what are the side effects?'],['move','What movement is safe for me, and what should I avoid?'],['work','What can I do at home and at work to make days easier?'],['watch','What should make me call you before my next visit?'],['refer','Should I see a specialist, and how do I get seen sooner?'],['next','When should I come back?']];
   var s=A.qs||[],h='<p class="dv-help">Pick up to three. The ones that matter most go first, so they get asked even if time runs short.</p><div class="dv-chips">';
   Q.forEach(function(o){var on=s.indexOf(o[0])>=0;h+='<button type="button" class="dv-chip dv-q'+(on?' on':'')+'" aria-pressed="'+on+'" data-q="'+o[0]+'">'+o[1]+'</button>'});
   return h+'</div><label class="dv-l" for="dv-myq">'+W('Your own question','Their own question')+' <span>(optional)</span></label><input class="dv-in" id="dv-myq" data-k="myq" value="'+esc(A.myq)+'">';
 }}
];
var QTEXT={what:'What do you think is causing this?',tests:'Do I need any tests, and what will they show?',type:'Could this be a kind of arthritis that needs early treatment?',meds:'What are my treatment options, and what are the side effects?',move:'What movement is safe for me, and what should I avoid?',work:'What can I do at home and at work to make days easier?',watch:'What should make me call you before my next visit?',refer:'Should I see a specialist, and how do I get seen sooner?',next:'When should I come back?'};

function chips(k,opts,single){
  var h='<div class="dv-chips" role="group">';var cur=A[k];
  opts.forEach(function(o){var on=single?cur===o[0]:(cur||[]).indexOf(o[0])>=0;h+='<button type="button" class="dv-chip'+(on?' on':'')+'" aria-pressed="'+on+'" data-k="'+k+'" data-v="'+o[0]+'" data-s="'+(single?1:0)+'">'+o[1]+'</button>'});
  return h+'</div>';
}
function scale(k,label){
  var h='<p class="dv-l">'+label+' <span>(0 is none, 10 is the worst you can imagine)</span></p><div class="dv-scale" role="group" aria-label="'+label+'">';
  for(var n=0;n<=10;n++){var on=A[k]===String(n);h+='<button type="button" class="dv-sc'+(on?' on':'')+'" aria-pressed="'+on+'" data-k="'+k+'" data-v="'+n+'" data-s="1">'+n+'</button>'}
  return h+'</div>';
}

var i=0,area=document.getElementById('dv-area'),bar=document.getElementById('dv-bar'),count=document.getElementById('dv-count'),
    back=document.getElementById('dv-back'),next=document.getElementById('dv-next'),skip=document.getElementById('dv-skip'),
    card=document.getElementById('dv-card'),res=document.getElementById('dv-result');

function render(focus){
  var s=STEPS[i];
  bar.style.width=(i/STEPS.length*100)+'%';
  count.textContent='Step '+(i+1)+' of '+STEPS.length;
  back.style.visibility=i?'visible':'hidden';
  next.textContent=i===STEPS.length-1?'Make my page':'Next';
  area.innerHTML='<h2 class="dv-q" tabindex="-1">'+s.title()+'</h2>'+s.render();
  if(focus){var t=area.querySelector('.dv-q');if(t)t.focus({preventScroll:true});card.scrollIntoView({block:'start'})}
}
area.addEventListener('click',function(e){
  var b=e.target.closest('button');if(!b)return;
  if(b.dataset.j){A.joints=A.joints||{};var cur=A.joints[b.dataset.j];A.joints[b.dataset.j]=cur===b.dataset.v?'':b.dataset.v;if(!A.joints[b.dataset.j])delete A.joints[b.dataset.j];save();
    b.parentNode.querySelectorAll('.dv-jb').forEach(function(x){var on=A.joints[x.dataset.j]===x.dataset.v;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});return}
  if(b.dataset.t){A.tried=A.tried||{};var order=['','y','s','n'],v=A.tried[b.dataset.t]||'',nv=order[(order.indexOf(v)+1)%4];if(nv)A.tried[b.dataset.t]=nv;else delete A.tried[b.dataset.t];save();render(false);var f=area.querySelector('[data-t="'+b.dataset.t+'"]');if(f)f.focus();return}
  if(b.dataset.q){A.qs=A.qs||[];var p=A.qs.indexOf(b.dataset.q);if(p>=0)A.qs.splice(p,1);else{if(A.qs.length>=3){A.qs.shift()}A.qs.push(b.dataset.q)}save();render(false);var g=area.querySelector('[data-q="'+b.dataset.q+'"]');if(g)g.focus();return}
  var k=b.dataset.k;if(!k)return;
  if(b.dataset.s==='1'){A[k]=A[k]===b.dataset.v?'':b.dataset.v}
  else{A[k]=A[k]||[];var ix=A[k].indexOf(b.dataset.v);if(ix>=0)A[k].splice(ix,1);else A[k].push(b.dataset.v)}
  save();
  render(false);
  var h=area.querySelector('[data-k="'+k+'"][data-v="'+b.dataset.v+'"]');if(h)h.focus();
});
area.addEventListener('input',function(e){var k=e.target.dataset.k;if(k){A[k]=e.target.value;save()}});
next.addEventListener('click',function(){if(i<STEPS.length-1){i++;render(true)}else finish()});
skip.addEventListener('click',function(){if(i<STEPS.length-1){i++;render(true)}else finish()});
back.addEventListener('click',function(){if(i>0){i--;render(true)}});

/* ---------- the page ---------- */
var DOC={family:'family doctor',rheum:'rheumatologist',ortho:'bone and joint surgeon',pt:'physical therapist',other:''};
var STIFF={'0':'not stiff in the morning','15':'under 15 minutes','30':'15 to 30 minutes','60':'30 minutes to an hour','120':'1 to 2 hours','121':'more than 2 hours','all':'most of the day'};
var SINCE={weeks:'a few weeks',months:'a few months','1y':'about a year',years:'years'};
var TREND={better:'getting better',same:'about the same',worse:'getting worse',fast:'getting worse fast'};
var SWELL={no:'No swelling',some:'Swelling sometimes',often:'Swelling often',now:'Swollen most days'};
var SWT={puffy:'puffy',warm:'warm',red:'red',squishy:'soft and squishy',bony:'hard, bony bumps'};
var ST2={sit:'after sitting a while',use:'after heavy use',evening:'worse by evening',cold:'in cold or damp weather'};
var PAT={movebetter:'better once moving',moveworse:'worse with activity',restbetter:'better with rest',restworse:'worse after rest',comesgoes:'comes and goes in flares',steady:'steady, every day'};
var STOPS={stairs:'stairs',walk:'walking far',chair:'getting up from a chair',jars:'opening jars',buttons:'buttons, zips, writing',grip:'holding a cup or phone',sleep:'sleeping through the night',work:'work',drive:'driving',care:'caring for family',dress:'dressing or bathing',hobby:'a hobby or sport'};
var TRIED={heat:'Heat',ice:'Ice',otc:'Store pain pills',cream:'Rubs or creams',supp:'Supplements',brace:'Braces or sleeves',pt:'Physical therapy',exer:'Exercise or stretching',food:'Changing food',weight:'Losing weight',shot:'Injections',rx:'Prescription medicine'};
var OTHER={tired:'very tired a lot',fever:'fevers',weight:'weight loss without trying',skin:'skin rash or psoriasis',nails:'changed nails',eyes:'red or sore eyes',dry:'dry eyes or mouth',numb:'numbness or tingling',backnight:'night back pain that eases with moving',bowel:'bowel problems'};
var FAM={ra:'rheumatoid arthritis',oa:'osteoarthritis',pso:'psoriasis',gout:'gout',lupus:'lupus',auto:'another immune condition',notsure:'not sure'};
var NIGHT={no:'no',some:'some nights',most:'most nights'};

function jointList(poss){var j=A.joints||{},o=[],pre=poss?poss+' ':'';JOINTS.forEach(function(x){var v=j[x[0]];if(!v)return;var low=x[1].toLowerCase();
 if(v==='B')o.push(x[0]==='fingers'||x[0]==='thumbs'?pre+low+' on both hands':'both '+low);else o.push(pre+(v==='Y'?low:(v==='L'?'left ':'right ')+(ONE[x[0]]||low)))});if(A.jother)o.push(A.jother);return o}
function list(arr,map){return (arr||[]).map(function(k){return map[k]}).filter(Boolean)}
function join(a){if(a.length<2)return a.join('');return a.slice(0,-1).join(', ')+' and '+a[a.length-1]}
function summary(){
  var j=jointList(they()?'their':'my'),s=[],subj=they()?'They\'ve had':'I\'ve had',lead='';
  if(j.length)lead=subj+' pain or stiffness in '+join(j);else if(A.since)lead=subj+' joint pain';
  if(lead&&A.since)lead+=' for '+SINCE[A.since];
  if(lead)s.push(lead+'.');
  if(A.stiff)s.push('Morning stiffness: '+STIFF[A.stiff]+'.');
  if(A.swell&&A.swell!=='no')s.push(SWELL[A.swell]+'.');
  var st=list(A.stops,STOPS);if(st.length)s.push('It gets in the way of '+join(st.slice(0,4))+'.');
  if(A.trend)s.push('Lately it\'s '+TREND[A.trend]+'.');
  return s.join(' ');
}
function bodySvg(){
  var j=A.joints||{};
  /* front view: viewer's left is the person's right */
  var P={shoulders:[[56,62],[104,62]],elbows:[[46,96],[114,96]],wrists:[[40,126],[120,126]],thumbs:[[30,134],[130,134]],fingers:[[38,144],[122,144]],hips:[[66,128],[94,128]],knees:[[66,178],[94,178]],ankles:[[66,222],[94,222]],feet:[[62,236],[98,236]],bigtoe:[[56,240],[104,240]]};
  var C={neck:[80,48],upperback:[80,74],lowback:[80,112],jaw:[80,34]};
  var d='';
  Object.keys(P).forEach(function(k){var v=j[k];if(!v)return;if(v==='R'||v==='B')d+=dot(P[k][0]);if(v==='L'||v==='B')d+=dot(P[k][1])});
  Object.keys(C).forEach(function(k){if(j[k])d+=dot(C[k])});
  function dot(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="6" fill="#B4432F" stroke="#fff" stroke-width="1.5"/>'}
  return '<svg viewBox="0 0 160 252" class="dv-body" role="img" aria-label="Body outline with sore joints marked"><g fill="none" stroke="#9AA39C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+
   '<circle cx="80" cy="24" r="14"/><path d="M73 38v8h14v-8"/><path d="M56 60q24-12 48 0l10 36 6 30"/><path d="M56 60l-10 36-6 30"/><path d="M60 64l4 64h32l4-64"/><path d="M66 128l-2 50 2 44"/><path d="M94 128l2 50-2 44"/><path d="M66 222l-8 14M94 222l8 14"/><path d="M80 128v14"/></g>'+d+
   '<text x="8" y="250" font-size="9" fill="#6A6F67">Right</text><text x="130" y="250" font-size="9" fill="#6A6F67">Left</text></svg>';
}
function cap(t){return t?t.charAt(0).toUpperCase()+t.slice(1):t}
function row(label,val){return val?'<div class="dv-row"><b>'+label+'</b><span>'+cap(val)+'</span></div>':''}
function sheet(){
  var name=A.name?esc(A.name):'';var doc=DOC[A.doc]||'';
  var date=A.date?new Date(A.date+'T12:00:00').toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'}):'';
  var h='<header class="dv-sh"><div><p class="dv-sk">Visit summary'+(doc?' for my '+doc:'')+'</p><h2>'+(name||'My joints')+'</h2>'+(date?'<p class="dv-sd">'+date+'</p>':'')+'</div><img src="/brand/hinge-care-logo-teal.svg" alt="" class="dv-logo"></header>';
  var sm=summary();if(sm)h+='<p class="dv-sum"><b>In short:</b> '+esc(sm)+'</p>';
  h+='<div class="dv-cols"><div class="dv-c1">';
  var j=jointList();if(j.length)h+=row('Where',esc(join(j)));
  if(A.stiff){var t=STIFF[A.stiff];var t2=list(A.stifftimes,ST2);h+=row('Morning stiffness',esc(t)+(t2.length?'. Also stiff '+esc(join(t2)):''))}
  if(A.swell){var sw=list(A.swelltype,SWT);h+=row('Swelling',esc(SWELL[A.swell])+(sw.length?': '+esc(join(sw)):'')+(A.photos==='yes'?'. Photos on '+W('my','their')+' phone':''))}
  if(A.painusual||A.painworst)h+=row('Pain (0 to 10)',(A.painusual?'Usual '+A.painusual:'')+(A.painusual&&A.painworst?', ':'')+(A.painworst?'worst '+A.painworst:''));
  if(A.night)h+=row('Wakes '+W('me','them')+' at night',esc(NIGHT[A.night]));
  var pt=list(A.pattern,PAT);if(pt.length)h+=row('Pattern',esc(join(pt)));
  if(A.since||A.start||A.trend)h+=row('Started',[A.since?SINCE[A.since]+' ago':'',A.start?esc(A.start):'',A.trend?'now '+TREND[A.trend]:''].filter(Boolean).join('; '));
  h+='</div><div class="dv-c2">'+bodySvg()+'</div></div>';
  var st=list(A.stops,STOPS);if(st.length||A.want)h+='<div class="dv-blk"><h3>What it stops '+W('me','them')+' doing</h3>'+(st.length?'<p>'+cap(esc(join(st)))+'</p>':'')+(A.want?'<p><b>'+W('What I most want back','What they most want back')+':</b> '+esc(A.want)+'</p>':'')+'</div>';
  var tr=A.tried||{},th={y:[],s:[],n:[]};Object.keys(tr).forEach(function(k){if(th[tr[k]])th[tr[k]].push(TRIED[k])});
  if(th.y.length||th.s.length||th.n.length||A.meds){h+='<div class="dv-blk"><h3>Already tried</h3>'+(th.y.length?'<p><b>Helped:</b> '+esc(join(th.y))+'</p>':'')+(th.s.length?'<p><b>Helped a little:</b> '+esc(join(th.s))+'</p>':'')+(th.n.length?'<p><b>Didn\'t help:</b> '+esc(join(th.n))+'</p>':'')+(A.meds?'<p><b>Taking now:</b> '+esc(A.meds)+'</p>':'')+'</div>'}
  var ot=list(A.other,OTHER),fa=list(A.family,FAM);
  if(ot.length||fa.length)h+='<div class="dv-blk"><h3>Also</h3>'+(ot.length?'<p>'+cap(esc(join(ot)))+'</p>':'')+(fa.length?'<p><b>Family history:</b> '+esc(join(fa))+'</p>':'')+'</div>';
  var qs=(A.qs||[]).map(function(k){return QTEXT[k]});if(A.myq)qs.push(A.myq);
  if(qs.length)h+='<div class="dv-blk dv-qs"><h3>'+W('My questions','Our questions')+'</h3><ol>'+qs.map(function(q){return '<li>'+esc(q)+'</li>'}).join('')+'</ol></div>';
  h+='<div class="dv-notes"><h3>Notes from the visit</h3><div class="dv-lines"></div></div>';
  h+='<p class="dv-foot">Made with the free visit page at hingewellco.com/doctor-visit.html</p>';
  return h;
}
function plain(){
  var tmp=document.createElement('div');tmp.innerHTML=sheet();
  tmp.querySelectorAll('svg,img,.dv-notes,.dv-foot').forEach(function(x){x.remove()});
  var out=[];tmp.querySelectorAll('h2,.dv-sk,.dv-sd,.dv-sum,.dv-row,h3,p,li').forEach(function(n){
    if(n.closest('.dv-row')&&!n.classList.contains('dv-row'))return;
    var t=n.classList.contains('dv-row')?n.querySelector('b').textContent+': '+n.querySelector('span').textContent:n.textContent;
    if(n.tagName==='H3')out.push('');if(n.tagName==='LI')t='- '+t;out.push(t)});
  return out.join('\n').replace(/\n{3,}/g,'\n\n').trim();
}
function finish(){
  bar.style.width='100%';
  document.getElementById('dv-sheet').innerHTML=sheet();
  card.hidden=true;res.hidden=false;res.scrollIntoView({block:'start'});
  var h=res.querySelector('.dv-rh');h.setAttribute('tabindex','-1');h.focus({preventScroll:true});
  try{if(window.gtag)gtag('event','doctor_page_made',{joints:jointList().length,questions:(A.qs||[]).length})}catch(e){}
}
document.getElementById('dv-print').addEventListener('click',function(){try{if(window.gtag)gtag('event','doctor_page_print')}catch(e){}window.print()});
document.getElementById('dv-copy').addEventListener('click',function(){
  var t=plain(),msg=document.getElementById('dv-copied');
  function ok(){msg.textContent='Copied. You can paste it into your patient portal message or a note.'}
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,fallback);else fallback();
  function fallback(){var ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok()}catch(e){msg.textContent='Copy didn\'t work here. Try Print instead.'}ta.remove()}
});
document.getElementById('dv-edit').addEventListener('click',function(){res.hidden=true;card.hidden=false;i=0;render(true)});
document.getElementById('dv-clear').addEventListener('click',function(){A={};try{localStorage.removeItem(KEY)}catch(e){}res.hidden=true;card.hidden=false;i=0;render(true)});
document.getElementById('dv-start').addEventListener('click',function(e){e.preventDefault();card.scrollIntoView({block:'start'});var t=area.querySelector('.dv-q');if(t)t.focus({preventScroll:true})});
render(false);
})();
