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
    if(window.ssTrack){window.ssTrack(a.dataset.track,prm);return}
    if(typeof window.gtag==='function')window.gtag('event',a.dataset.track,prm);else window.dataLayer.push(Object.assign({event:a.dataset.track},prm));
  });

  // mark the current page in the menus
  var here=location.pathname.replace(/\/index\.html$/,'/').replace(/\/$/,'/index.html');
  d.querySelectorAll('.menu a[href],.mnav a[href],.sub a[href]').forEach(function(a){try{var u=new URL(a.getAttribute('href'),location.href);if(!u.hash&&u.pathname.replace(/\/$/,'/index.html')===here)a.setAttribute('aria-current','page')}catch(e){}});
  var y=d.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();
