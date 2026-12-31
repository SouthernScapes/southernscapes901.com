(function(){
  var d=document,root=d.documentElement;
  // header state on scroll
  var hdr=d.querySelector('.site-header');
  var ovh=d.body.classList.contains('ovh'),heroEl=d.querySelector('.hero,.phero,.cs-hero');
  function onScroll(){if(!hdr)return;hdr.classList.toggle('scrolled',window.scrollY>12);if(ovh){var lim=heroEl?Math.max(12,heroEl.offsetTop+heroEl.offsetHeight-hdr.offsetHeight-8):12;hdr.classList.toggle('solid',window.scrollY>lim)}}
  onScroll();window.addEventListener('scroll',onScroll,{passive:true});

  // mobile menu
  var burger=d.querySelector('.burger');
  if(burger){burger.addEventListener('click',function(){
    var open=!d.body.classList.contains('menu-open');
    d.body.classList.toggle('menu-open',open);burger.setAttribute('aria-expanded',open);
  });
  d.querySelectorAll('.mnav a').forEach(function(a){a.addEventListener('click',function(){d.body.classList.remove('menu-open');burger.setAttribute('aria-expanded','false')})});}

  // reveal on scroll
  var els=d.querySelectorAll('.rv,.rv-img');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el){io.observe(el)});
  }else{els.forEach(function(el){el.classList.add('in')})}

  // diagram tabs
  d.querySelectorAll('[role=tablist]').forEach(function(tl){
    var tabs=tl.querySelectorAll('[role=tab]');
    tabs.forEach(function(t){t.addEventListener('click',function(){
      tabs.forEach(function(o){var on=o===t;o.setAttribute('aria-selected',on);d.getElementById(o.getAttribute('aria-controls')).hidden=!on});
    })});
  });

  // portfolio filters
  var grid=d.querySelector('.pgrid'),cnt=d.querySelector('.count');
  d.querySelectorAll('.filters button').forEach(function(b,_,all){b.addEventListener('click',function(){
    all.forEach(function(o){o.setAttribute('aria-pressed',o===b)});
    var f=b.dataset.f,n=0;
    grid.querySelectorAll('figure').forEach(function(fig){var show=f==='all'||fig.dataset.cat===f;fig.classList.toggle('hide',!show);if(show)n++});
    if(cnt)cnt.textContent=n+' project photo'+(n===1?'':'s');
  })});

  // lightbox
  var lb=d.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Project photo');
  lb.innerHTML='<button class="x" aria-label="Close">&times;</button><button class="prev" aria-label="Previous photo">&#8592;</button><figure><img alt=""><figcaption></figcaption></figure><button class="next" aria-label="Next photo">&#8594;</button>';
  d.body.appendChild(lb);
  var set=[],idx=0,lbImg=lb.querySelector('img'),lbCap=lb.querySelector('figcaption'),last;
  function show(i){idx=(i+set.length)%set.length;var f=set[idx],im=f.querySelector('img');var ss=(im.getAttribute('srcset')||'').split(',').pop().trim().split(' ')[0];lbImg.src=ss||im.currentSrc||im.src;lbImg.alt=im.alt;lbCap.textContent=im.alt}
  function open(fig){var g=fig.closest('[data-lightbox]');set=[].filter.call(g.querySelectorAll('figure'),function(x){return !x.classList.contains('hide')});lb.classList.toggle('single',set.length<2);lb.classList.toggle('diag',!!fig.closest('.diag-zoom'));last=d.activeElement;show(set.indexOf(fig));lb.classList.add('open');root.style.overflow='hidden';lb.querySelector('.x').focus()}
  function close(){lb.classList.remove('open');root.style.overflow='';last&&last.focus()}
  d.querySelectorAll('[data-lightbox] figure').forEach(function(f){
    f.tabIndex=0;f.setAttribute('role','button');
    f.addEventListener('click',function(){open(f)});
    f.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(f)}});
  });
  lb.querySelector('.x').onclick=close;lb.querySelector('.prev').onclick=function(){show(idx-1)};lb.querySelector('.next').onclick=function(){show(idx+1)};
  lb.addEventListener('click',function(e){if(e.target===lb)close()});
  d.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1)});

  // measurement-ready click events (no tracking service is loaded; events only queue in window.dataLayer)
  window.dataLayer=window.dataLayer||[];
  d.addEventListener('click',function(e){
    var a=e.target.closest('a[data-track]');if(!a)return;
    var prm={link_location:a.dataset.loc||'',page_path:location.pathname};
    // ChatGPT ads pixel: these are clicks, not confirmed leads
    var oa={phone_click:'phone_click',estimate_click:'consultation_click'}[a.dataset.track];
    if(oa&&typeof window.oaiq==='function')window.oaiq('measure','custom',{type:'custom'},{custom_event_name:oa});
    if(window.ssTrack){window.ssTrack(a.dataset.track,prm);return}
    if(typeof window.gtag==='function')window.gtag('event',a.dataset.track,prm);else window.dataLayer.push(Object.assign({event:a.dataset.track},prm));
  });

  // mark the current page in the menus
  var here=location.pathname.replace(/\/index\.html$/,'/').replace(/\/$/,'/index.html');
  d.querySelectorAll('.menu a[href],.mnav a[href],.sub a[href]').forEach(function(a){try{var u=new URL(a.getAttribute('href'),location.href);if(!u.hash&&u.pathname.replace(/\/$/,'/index.html')===here)a.setAttribute('aria-current','page')}catch(e){}});
  var y=d.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();

/* Southern Scapes — Phase II interactions */
(function(){
  var d=document,w=window;
  var RM=w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FINE=w.matchMedia('(hover: hover) and (pointer: fine)').matches;
  w.dataLayer=w.dataLayer||[];
  function track(ev,o){gc(ev,o);if(typeof w.gtag==='function'){w.gtag('event',ev,o||{})}else{var x={event:ev};for(var k in o)x[k]=o[k];w.dataLayer.push(x)}}
  var GC_KEEP={phone_click:'Phone tapped',estimate_click:'Estimate button',design_tool_click:'Yard designer opened',studio_send_intent:'Studio brief sent',studio_type:'Studio started',problem_select:'Not sure: problem picked',design_popup_view:'Designer popup shown',collection_save:'Saved item',map_town:'Map town tapped',client_login_click:'Client login'};
  function gc(ev,o){try{if(!GC_KEEP[ev])return;var n=ev+(o&&o.method?'-'+o.method:o&&o.problem?'-'+o.problem:o&&o.town?'-'+o.town:'');var f=function(){w.goatcounter.count({path:n,title:GC_KEEP[ev],event:true})};if(w.goatcounter&&w.goatcounter.count)f();else setTimeout(function(){w.goatcounter&&w.goatcounter.count&&f()},1500)}catch(e){}}
  w.ssTrack=track;
  function $(s,r){return (r||d).querySelector(s)}
  function $$(s,r){return [].slice.call((r||d).querySelectorAll(s))}
  function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}

  /* ---------- hero slideshow ---------- */
  var hero=$('.hero[data-slides]');
  if(hero){
    var slides=$$('.slide',hero),n=slides.length,cur=0,timer=null,auto=false,stopped=false;
    var num=$('.ctl .num b',hero),cap=$('.ctl .cap',hero),bar=$('.bar i',hero);
    var dur=(+hero.dataset.slides||8)*1000;
    hero.style.setProperty('--dur',(dur/1000)+'s');
    function load(i){var f=slides[i],im=f&&$('img',f);if(!im)return Promise.resolve();if(im.dataset.src&&!im.getAttribute('src')){if(im.dataset.srcset)im.srcset=im.dataset.srcset;im.src=im.dataset.src}return im.decode?im.decode().catch(function(){}):Promise.resolve()}
    function paint(i){
      num.textContent=('0'+(i+1)).slice(-2);
      var c=slides[i].dataset;cap.innerHTML='<small>'+c.cat+'</small>'+c.cap;
      if(bar){bar.classList.remove('run','full');void bar.offsetWidth;if(auto&&!stopped)bar.classList.add('run');else bar.classList.add('full')}
    }
    function go(i,user){
      i=(i+n)%n;if(i===cur)return;
      load(i).then(function(){
        slides[cur].classList.remove('on');slides[cur].classList.add('leaving');
        var prev=slides[cur];setTimeout(function(){prev.classList.remove('leaving')},1700);
        cur=i;slides[cur].classList.add('on');paint(cur);load((cur+1)%n);
        if(auto&&!stopped)schedule();
      });
      if(user){stop();track('hero_slide_change',{slide:i+1})}
    }
    function schedule(){clearTimeout(timer);timer=setTimeout(function(){go(cur+1)},dur)}
    function stop(){stopped=true;clearTimeout(timer);if(bar){bar.classList.remove('run');bar.classList.add('full')}}
    $('.ctl .prev',hero).addEventListener('click',function(){go(cur-1,true)});
    $('.ctl .next',hero).addEventListener('click',function(){go(cur+1,true)});
    hero.addEventListener('keydown',function(e){if(e.target.closest('.ctl')){if(e.key==='ArrowLeft')go(cur-1,true);if(e.key==='ArrowRight')go(cur+1,true)}});
    // swipe
    var sx=null,sy=null;
    hero.addEventListener('touchstart',function(e){sx=e.touches[0].clientX;sy=e.touches[0].clientY;if(auto&&!stopped){clearTimeout(timer)}},{passive:true});
    hero.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.4)go(cur+(dx<0?1:-1),true);sx=null},{passive:true});
    // autoplay only on wide screens with motion allowed; pause on hover; stop for good after interaction
    auto=!RM&&n>1;
    paint(0);
    w.addEventListener('load',function(){load(1);if(auto)schedule()});
    hero.addEventListener('mouseenter',function(){if(auto&&!stopped){clearTimeout(timer);bar&&bar.classList.remove('run')}});
    hero.addEventListener('mouseleave',function(){if(auto&&!stopped){paint(cur);schedule()}});
    d.addEventListener('visibilitychange',function(){if(d.hidden)clearTimeout(timer);else if(auto&&!stopped){paint(cur);schedule()}});
    // gentle depth
    if(FINE&&!RM){var sl=$('.slides',hero);hero.addEventListener('mousemove',function(e){var r=hero.getBoundingClientRect();sl.style.setProperty('--px',((e.clientX-r.left)/r.width-.5).toFixed(3));sl.style.setProperty('--py',((e.clientY-r.top)/r.height-.5).toFixed(3))})}
  }

  /* ---------- experiments (headline / CTA tests, off by default) ---------- */
  if(hero){
    fetch(hero.dataset.exp||'data/experiments.json',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(x){
      if(!x||!x.hero||!x.hero.active||!x.hero.variants||!x.hero.variants.length)return;
      var v=store('ss-exp-hero');var ids=x.hero.variants.map(function(a){return a.id});
      if(ids.indexOf(v)<0){v=ids[Math.floor(Math.random()*ids.length)];store('ss-exp-hero',v)}
      var vv=x.hero.variants[ids.indexOf(v)];
      var h1=$('h1',hero),cta=$('[data-loc=hero]',hero);
      if(vv.headline&&h1)h1.textContent=vv.headline;
      if(vv.cta&&cta)cta.textContent=vv.cta;
      track('experiment_view',{experiment:'hero',variant:v});
    }).catch(function(){});
  }

  /* ---------- collection ---------- */
  var KEY='ss-collection';
  function coll(){var c=store(KEY)||{};c.photos=c.photos||[];c.materials=c.materials||[];c.notes=c.notes||'';return c}
  function saveColl(c){store(KEY,c);render();w.dispatchEvent(new CustomEvent('ss-collection'))}
  w.ssCollection=coll;
  var HEART='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>';
  // add save buttons to project photos
  $$('[data-lightbox] figure').forEach(function(f){
    var im=$('img',f);if(!im||f.closest('.diag-zoom'))return;
    var b=d.createElement('button');b.type='button';b.className='save';b.innerHTML=HEART;
    b.dataset.src=im.getAttribute('src');b.dataset.alt=im.alt;
    b.setAttribute('aria-label','Save photo to My Project Collection');
    b.addEventListener('click',function(e){e.stopPropagation();var c=coll(),i=-1;c.photos.forEach(function(p,j){if(p.src===b.dataset.src)i=j});
      if(i>=0)c.photos.splice(i,1);else{c.photos.push({src:b.dataset.src,alt:b.dataset.alt});track('collection_save',{kind:'photo'})}
      saveColl(c);bump()});
    b.addEventListener('keydown',function(e){e.stopPropagation()});
    f.appendChild(b);
  });
  var drawer=$('.coll'),scrim=$('.scrim');
  function bump(){$$('.saved-btn').forEach(function(s){s.classList.remove('bump');void s.offsetWidth;s.classList.add('bump')})}
  function openColl(){if(!drawer)return;render();drawer.classList.add('open');scrim.classList.add('open');drawer.removeAttribute('inert');$('.coll-head button',drawer).focus();track('collection_open',{})}
  function closeColl(){drawer.classList.remove('open');scrim.classList.remove('open');drawer.setAttribute('inert','')}
  $$('[data-open-coll]').forEach(function(b){b.addEventListener('click',function(){d.body.classList.remove('menu-open');openColl()})});
  if(drawer){$('.coll-head button',drawer).addEventListener('click',closeColl);scrim.addEventListener('click',closeColl);d.addEventListener('keydown',function(e){if(e.key==='Escape'&&drawer.classList.contains('open'))closeColl()});
    $('textarea',drawer).addEventListener('input',function(){var c=coll();c.notes=this.value;store(KEY,c)});
    $('[data-clear]',drawer).addEventListener('click',function(){saveColl({photos:[],materials:[],notes:''})});
  }
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function render(){
    var c=coll(),total=c.photos.length+c.materials.length;
    $$('.saved-btn b').forEach(function(b){b.textContent=total});
    $$('.save').forEach(function(b){var on=c.photos.some(function(p){return p.src===b.dataset.src});b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',(on?'Remove from':'Save to')+' My Project Collection')});
    $$('[data-save-mat]').forEach(function(b){var on=c.materials.indexOf(b.dataset.saveMat)>=0;b.setAttribute('aria-pressed',on);b.textContent=on?'Saved':'Save'});
    if(!drawer)return;
    var g=$('.coll-grid',drawer),m=$('.coll-mats',drawer);
    g.innerHTML=c.photos.map(function(p,i){return '<div><img src="'+esc(p.src)+'" alt="'+esc(p.alt)+'"><button data-rm-p="'+i+'" aria-label="Remove photo">&times;</button></div>'}).join('')||'<p class="coll-empty">Tap the bookmark on any project photo to save it here.</p>';
    m.innerHTML=c.materials.map(function(id,i){var el=$('[data-mat="'+id+'"]');var name=(el&&el.dataset.name)||id.replace(/-/g,' ');return '<li>'+esc(name)+'<button data-rm-m="'+i+'" aria-label="Remove material">&times;</button></li>'}).join('')||'<li class="coll-empty" style="border:0">Save materials from the Material Library.</li>';
    $('textarea',drawer).value=c.notes;
    $$('[data-rm-p]',g).forEach(function(b){b.onclick=function(){var c=coll();c.photos.splice(+b.dataset.rmP,1);saveColl(c)}});
    $$('[data-rm-m]',m).forEach(function(b){b.onclick=function(){var c=coll();c.materials.splice(+b.dataset.rmM,1);saveColl(c)}});
  }
  $$('[data-save-mat]').forEach(function(b){b.addEventListener('click',function(){var c=coll(),i=c.materials.indexOf(b.dataset.saveMat);if(i>=0)c.materials.splice(i,1);else{c.materials.push(b.dataset.saveMat);track('collection_save',{kind:'material'})}saveColl(c);bump()})});
  render();
  w.addEventListener('storage',function(e){if(e.key===KEY)render()});

  /* ---------- not sure where to start ---------- */
  var ns=$('[data-ns]');
  if(ns){
    var P=JSON.parse($('#ns-data').textContent),res=$('.ns-res',ns),btns=$$('.ns-opts button',ns);
    function show(id,user){
      var p=null;P.problems.forEach(function(x){if(x.id===id)p=x});if(!p)return;
      btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.id===id)});
      var svcs=p.services.map(function(s){return '<a href="services/'+s+'.html">'+esc(P.names[s])+' →</a>'}).join('');
      var pics=p.photos.map(function(s){return '<img src="'+esc(P.img(s))+'" alt="" loading="lazy">'}).join('');
      res.innerHTML='<div class="txt"><span class="eyebrow">Where we\'d start</span><h3>'+esc(p.label)+'</h3><p>'+esc(p.why)+'</p><div class="svcs">'+svcs+'</div><div class="acts"><a class="btn btn-gold" href="'+P.est+'" target="_blank" rel="noopener" data-track="estimate_click" data-loc="not_sure">Request a site evaluation</a><a class="btn btn-line" href="studio.html?type='+p.studio+'#s1">Plan it in the Project Studio</a></div><small class="disc">A starting point, not an engineering assessment. We confirm what your property needs on site.</small></div><div class="pics">'+pics+'</div>';
      res.hidden=false;res.classList.remove('swap');void res.offsetWidth;res.classList.add('swap');
      if(user){track('problem_select',{problem:id});history.replaceState(null,'','#problem-'+id)}
    }
    P.img=function(s){return s.indexOf('img/')===0?s:P.cf+s};
    btns.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.id,true)})});
    var m=location.hash.match(/^#problem-(.+)$/);if(m)show(m[1]);
  }

  /* ---------- construction anatomy ---------- */
  var an=$('[data-anat]');
  if(an){
    var svg=$('svg.anat',an),info=$('.anat-info',an),PARTS=JSON.parse($('#anat-data').textContent);
    var groups=$$('[data-s]',svg),steps=$$('.anat-steps li',an),stage=0,sel=null;
    function setStage(s){
      stage=s;groups.forEach(function(g){var a=+g.dataset.s,e=+(g.dataset.e||99);g.classList.toggle('on',s>=a&&s<=e)});
      $$('.course',svg).forEach(function(c,i){c.style.transitionDelay=(s>=4?i*90:0)+'ms'});
      steps.forEach(function(li,i){li.classList.toggle('cur',i+1===s)});
      if(!sel){var st=steps[s-1];if(st)showPart(st.dataset.part,false)}
    }
    function showPart(k,user){
      var p=PARTS[k];if(!p||!info)return;
      info.innerHTML='<h3>'+esc(p.name)+'</h3><p>'+esc(p.why)+'</p><p class="risk"><b>The shortcut:</b> '+esc(p.risk)+'</p>';
      if(user){track('anatomy_part',{part:k})}
    }
    function select(k){
      if(sel===k){sel=null;svg.classList.remove('focus');$$('[data-part]',svg).forEach(function(g){g.classList.remove('sel')});$$('.parts button',an).forEach(function(b){b.setAttribute('aria-pressed','false')});return}
      sel=k;svg.classList.add('focus');
      $$('[data-part]',svg).forEach(function(g){g.classList.toggle('sel',g.dataset.part===k)});
      $$('.parts button',an).forEach(function(b){b.setAttribute('aria-pressed',b.dataset.part===k)});
      if(stage<9)setStage(9);showPart(k,true);
    }
    $$('[data-part]',svg).forEach(function(g){g.setAttribute('tabindex','0');g.setAttribute('role','button');g.setAttribute('aria-label',(PARTS[g.dataset.part]||{}).name||g.dataset.part);
      g.addEventListener('click',function(){select(g.dataset.part)});
      g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();select(g.dataset.part)}})});
    $$('.parts button',an).forEach(function(b){b.addEventListener('click',function(){select(b.dataset.part)})});
    var ex=$('[data-explode]',an);
    ex.addEventListener('click',function(){var on=!svg.classList.contains('exploded');if(on&&stage<9)setStage(9);svg.classList.toggle('exploded',on);ex.setAttribute('aria-pressed',on);track('anatomy_explode',{on:on})});
    if(RM||!('IntersectionObserver' in w)){setStage(9)}
    else{
      an.classList.add('js-anat');setStage(1);
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=steps.indexOf(e.target);if(!svg.classList.contains('exploded'))setStage(i+1)}})},{rootMargin:'-45% 0px -45% 0px'});
      steps.forEach(function(li){io.observe(li)});
    }
  }

  /* ---------- construction story ---------- */
  var st=$('[data-story]');
  if(st&&'IntersectionObserver' in w){
    var imgs=$$('.story-stage img',st),lis=$$('.story-steps li',st),sn=$('.story-n b',st);
    lis[0].classList.add('cur');
    var sio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var i=+e.target.dataset.i;
      imgs.forEach(function(m,j){m.classList.toggle('on',j===i)});lis.forEach(function(l,j){l.classList.toggle('cur',j===i)});if(sn)sn.textContent='0'+(i+1)})},{rootMargin:'-45% 0px -45% 0px'});
    lis.forEach(function(l){sio.observe(l)});
  }

  /* ---------- remember what the visitor is exploring (on-device only) ---------- */
  var svc=d.body.dataset.service;
  if(svc)store('ss-interest',{svc:svc,name:d.body.dataset.serviceName,studio:d.body.dataset.studio});
  var pr=$('[data-personal]');
  if(pr){var it=store('ss-interest');if(it&&it.name){pr.innerHTML='Planning '+(/^[aeiou]/i.test(it.name)?'an ':'a ')+esc(it.name.toLowerCase())+' project? <a href="studio.html?type='+esc(it.studio)+'#s1">Pick up in the Project Studio →</a>';pr.hidden=false}}

  /* ---------- design tool popup (homepage, once a week, never blocks the page) ---------- */
  var pop=$('.dpop');
  if(pop){
    var last=store('ss-dpop')||0,WEEK=7*864e5;
    function hide(why){pop.classList.remove('show');setTimeout(function(){pop.hidden=true},500);store('ss-dpop',Date.now());if(why)track('design_popup_'+why,{})}
    if(Date.now()-last>WEEK){
      setTimeout(function(){
        if(d.body.classList.contains('menu-open')||(drawer&&drawer.classList.contains('open')))return;
        pop.hidden=false;requestAnimationFrame(function(){pop.classList.add('show')});track('design_popup_view',{});
      },3500);
    }
    $('.dpop-x',pop).addEventListener('click',function(){hide('close')});
    $('.dpop-later',pop).addEventListener('click',function(){hide('later')});
    $('a',pop).addEventListener('click',function(){hide('')});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pop.hidden)hide('close')});
    d.addEventListener('click',function(e){if(e.target.closest('[data-track=design_tool_click]')&&!pop.contains(e.target))store('ss-dpop',Date.now())});
  }

  /* ---------- project map ---------- */
  var mp=$('[data-map]');
  if(mp){
    var MD=JSON.parse($('#map-data').textContent),panel=$('.place',mp),towns=$$('.town',mp);
    function src(x){return x.indexOf('img/')===0?MD.p+(x==='img/hero.jpg'?'img/hero-700.webp':x==='img/wall-side.jpg'?'img/wall-side-700.webp':x):MD.cf+x}
    function pick(t,user){
      var pl=null;MD.places.forEach(function(x){if(x.town===t)pl=x});if(!pl)return;
      towns.forEach(function(g){g.setAttribute('aria-pressed',g.dataset.town===t)});
      var pics=pl.photos.length?'<div class="pics">'+pl.photos.slice(0,4).map(function(x){return '<img src="'+esc(src(x))+'" alt="Southern Scapes project in '+esc(pl.town)+'" loading="lazy">'}).join('')+'</div>':'';
      var cs=pl.cases.map(function(c){return '<a class="link-arrow" href="'+MD.p+'projects/'+c+'.html">Case study: '+esc(MD.cases[c]||c)+' <span>→</span></a>'}).join('');
      panel.innerHTML='<span class="eyebrow">'+(pl.main?'Most of our projects':'Service area')+'</span><h3>'+esc(pl.town+(pl.state?', '+pl.state:''))+'</h3><p>'+esc(pl.note)+'</p>'+pics+'<div class="links">'+cs+'<a class="link-arrow" href="'+MD.p+'studio.html#s1">Plan a project in '+esc(pl.town)+' <span>→</span></a></div>';
      if(user)track('map_town',{town:t});
    }
    towns.forEach(function(g){g.addEventListener('click',function(){pick(g.dataset.town,true)});g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(g.dataset.town,true)}})});
    pick('Piperton');
  }

  /* ---------- microinteractions ---------- */
  if(FINE&&!RM){
    $$('.btn-gold,.btn-forest,.ctl button').forEach(function(b){b.classList.add('mag');
      b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.18).toFixed(1)+'px,'+((e.clientY-r.top-r.height/2)*.28).toFixed(1)+'px)'});
      b.addEventListener('mouseleave',function(){b.style.transform=''})});
  }
  if(!RM&&'IntersectionObserver' in w){
    var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;cio.unobserve(e.target);var el=e.target,to=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,t0=null;
      function f(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/1200),v=to*(1-Math.pow(1-k,3));el.textContent=v.toFixed(dec);if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.6});
    $$('[data-count]').forEach(function(el){cio.observe(el)});
  }
})();

/* phones: only the wall drawing stays pinned in the build animation; its controls sit below the steps */
(function(){var sec=document.querySelector('[data-anat]');if(!sec)return;var st=sec.querySelector('.anat-stage'),wrap=sec.querySelector('.anat-wrap');if(!st||!wrap)return;
var box=document.createElement('div');box.className='anat-below';var sels=['.anat-tools','.anat-info','.parts','.anat-note'];var mq=window.matchMedia('(max-width: 899px)');
function place(){if(mq.matches){if(!box.parentNode)wrap.parentNode.insertBefore(box,wrap.nextSibling);sels.forEach(function(s){var el=sec.querySelector(s);if(el&&el.parentNode!==box)box.appendChild(el)})}
else{sels.forEach(function(s){var el=box.querySelector(s);if(el)st.appendChild(el)});if(box.parentNode)box.parentNode.removeChild(box)}}
place();if(mq.addEventListener)mq.addEventListener('change',place);else if(mq.addListener)mq.addListener(place)})();
