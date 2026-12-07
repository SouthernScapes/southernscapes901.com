/* Southern Scapes — The Project Studio */
(function(){
  var d=document,w=window,f=d.getElementById('studio');if(!f)return;
  var CFG=JSON.parse(d.getElementById('studio-data').textContent);
  var CF=CFG.cf,EST=CFG.est,TELN=CFG.sms;
  function $(s,r){return (r||d).querySelector(s)}
  function $$(s,r){return [].slice.call((r||d).querySelectorAll(s))}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function img(s){return s?(s.indexOf('img/')===0?s:CF+s):''}
  function track(e,o){(w.ssTrack||function(){})(e,o||{})}
  var PRICING=null;
  fetch('data/pricing.json',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(p){PRICING=p;update()}).catch(function(){});

  var TYPES=CFG.types;
  function T(){var r=$('input[name=type]:checked',f);return r?r.value:''}
  function val(n){var r=$('input[name='+n+']:checked',f);return r?r.value:''}
  function vals(n){return $$('input[name='+n+']:checked',f).map(function(x){return x.value})}
  function label(n,v){var x=$('input[name='+n+'][value="'+v+'"]',f);return x?x.dataset.label:v}
  function num(n){var x=$('[name='+n+']',f);return x?+x.value:0}

  /* --- render type-dependent steps --- */
  function opt(name,o,type){
    var im=o.img?'<span class="im"><img src="'+esc(img(o.img))+'" alt="" loading="lazy"></span>':'';
    return '<label class="opt"><input type="'+(type||'radio')+'" name="'+name+'" value="'+o.id+'" data-label="'+esc(o.label)+'">'+im+'<span class="t">'+esc(o.label)+(o.note?'<small>'+esc(o.note)+'</small>':'')+'</span></label>';
  }
  function chip(name,o,type){return '<label class="chip-opt"><input type="'+(type||'checkbox')+'" name="'+name+'" value="'+o.id+'" data-label="'+esc(o.label)+'"><span>'+esc(o.label)+'</span></label>'}
  function slider(name,lab,min,max,step,v,unit){
    return '<div class="dim"><label for="d-'+name+'">'+lab+' <output id="o-'+name+'">'+v+' '+unit+'</output></label><div class="row"><input type="range" id="d-'+name+'" name="'+name+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+v+'" data-unit="'+unit+'"><input type="number" aria-label="'+lab+'" data-for="'+name+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+v+'"></div></div>';
  }
  function renderType(keep){
    var t=TYPES[T()];
    var mo=$('#mat-opts'),dm=$('#dims');
    if(!t){mo.innerHTML='<p class="hint">Choose a project type first.</p>';dm.innerHTML='<p class="hint">Choose a project type first.</p>';return}
    $('#mat-title').textContent=t.matTitle;
    mo.innerHTML='<div class="cards">'+t.mats.map(function(o){return opt('mat',o)}).join('')+'</div>';
    var h='<div class="dims">';
    t.dims.forEach(function(x){
      if(x.kind==='range')h+=slider(x.name,x.label,x.min,x.max,x.step,x.value,x.unit);
      else h+='<div><p style="font-weight:600;margin:0 0 10px">'+esc(x.label)+'</p><div class="chips">'+x.opts.map(function(o){return chip(x.name,o,x.multi?'checkbox':'radio')}).join('')+'</div></div>';
    });
    dm.innerHTML=h+'</div>';
    $$('input[type=range]',dm).forEach(function(r){var n=$('input[data-for='+r.name+']',dm);
      r.addEventListener('input',function(){n.value=r.value;update()});
      n.addEventListener('input',function(){var v=Math.max(+r.min,Math.min(+r.max,+n.value||0));r.value=v;update()});n.addEventListener('change',function(){n.value=r.value})});
    if(keep)applyParams(keep,true);
  }

  /* --- summary / brief --- */
  function scope(){
    var t=T();if(!t)return null;
    if(t==='walls'){var L=num('len'),H=num('ht');return {qty:L*H,text:L+' ft long × '+H+' ft tall',big:Math.round(L*H)+' sq ft',small:'of wall face'}}
    if(t==='patio'){var A=num('area');return {qty:A,text:A+' sq ft',big:A+' sq ft',small:'of patio'}}
    if(t==='drainage'){var D=num('len');return {qty:D,text:'about '+D+' linear ft',big:D+' ft',small:'of drainage run'}}
    if(t==='excavation'){var E=num('area');return {qty:E,text:E.toLocaleString()+' sq ft',big:E.toLocaleString()+' sq ft',small:'of area'}}
    if(t==='landscape'){var B=num('area');return {qty:B,text:B+' sq ft',big:B+' sq ft',small:'of beds or lawn'}}
    return null;
  }
  function price(sc){
    var t=T();if(!PRICING||!PRICING.enabled||!sc)return null;
    var p=PRICING[t];if(!p||p.low==null||p.high==null)return null;
    var m=1,keys={walls:[['material','mat'],['access','acc']],patio:[['material','mat'],['prep','prep']],drainage:[['system','mat']]}[t]||[];
    for(var i=0;i<keys.length;i++){var tab=p[keys[i][0]],v=val(keys[i][1]);if(!v)continue;if(!tab||tab[v]==null)return null;m*=tab[v]}
    var lo=sc.qty*p.low*m,hi=sc.qty*p.high*m;if(p.minimum){lo=Math.max(lo,p.minimum);hi=Math.max(hi,p.minimum)}
    function r(x){return '$'+(Math.round(x/100)*100).toLocaleString()}
    return r(lo)+' – '+r(hi);
  }
  function rows(){
    var t=T(),tt=TYPES[t],sc=scope(),r=[];
    r.push(['Project',tt?tt.label:'']);
    r.push([tt?tt.matShort:'Material',val('mat')?label('mat',val('mat')):'']);
    r.push(['Size',sc?sc.text:'']);
    if(tt)tt.dims.forEach(function(x){if(x.kind!=='range'){var v=x.multi?vals(x.name).map(function(v){return label(x.name,v)}).join(', '):(val(x.name)?label(x.name,val(x.name)):'');r.push([x.short||x.label,v])}});
    r.push(['Conditions',vals('cond').map(function(v){return label('cond',v)}).join(', ')]);
    r.push(['Style',vals('style').map(function(v){return label('style',v)}).join(', ')]);
    r.push(['Budget',val('budget')?label('budget',val('budget')):'']);
    r.push(['Timeframe',val('time')?label('time',val('time')):'']);
    return r;
  }
  function update(){
    $$('#dims input[type=range]').forEach(function(rg){var o=$('#o-'+rg.name);if(o)o.textContent=(+rg.value).toLocaleString()+' '+rg.dataset.unit});
    var dl=$('.brief dl');
    dl.innerHTML=rows().map(function(x){return '<div><dt>'+esc(x[0])+'</dt><dd class="'+(x[1]?'':'empty')+'">'+esc(x[1]||'—')+'</dd></div>'}).join('');
    var c=(w.ssCollection?w.ssCollection():{photos:[],materials:[]});
    if(c.photos.length||c.materials.length)dl.innerHTML+='<div><dt>Saved</dt><dd>'+c.photos.length+' photo'+(c.photos.length===1?'':'s')+(c.materials.length?', '+c.materials.length+' material'+(c.materials.length===1?'':'s'):'')+'</dd></div>';
    var sc=scope(),pr=price(sc),box=$('.scope');
    if(sc){box.hidden=false;box.innerHTML='<b>'+esc(sc.big)+'</b><span>'+esc(sc.small)+'</span>'+(pr?'<div style="margin-top:14px"><span>Preliminary investment range</span><b class="rng">'+pr+'</b></div>':'')}else box.hidden=true;
    $('.brief .fine').textContent=pr?(PRICING.disclaimer||'Preliminary range only, not a quote. Final pricing requires an on-site evaluation.'):'Pricing ranges will show here once Southern Scapes publishes them. Every project starts with an on-site consultation.';
    // progress
    var done=[!!T(),!!val('mat'),!!sc,vals('cond').length>0,vals('style').length>0,!!val('budget'),!!val('time'),photos.length>0,!!($('[name=name]',f).value&&$('[name=phone]',f).value)];
    $$('.st-prog a').forEach(function(a,i){a.classList.toggle('done',done[i])});
    history.replaceState(null,'',location.pathname+'?'+params().toString()+location.hash);
  }
  function params(){
    var p=new URLSearchParams();var t=T();if(t)p.set('type',t);
    ['mat','acc','prep','budget','time'].forEach(function(n){var v=val(n);if(v)p.set(n,v)});
    ['opts','cond','style','dcond'].forEach(function(n){var v=vals(n);if(v.length)p.set(n,v.join(','))});
    $$('#dims input[type=range]').forEach(function(r){p.set(r.name,r.value)});
    return p;
  }
  function applyParams(p,dimsOnly){
    function setR(n,v){var x=$('input[name='+n+'][value="'+v+'"]',f);if(x)x.checked=true}
    if(!dimsOnly){if(p.get('type'))setR('type',p.get('type'));renderType();}
    ['mat','acc','prep','budget','time'].forEach(function(n){if(p.get(n))setR(n,p.get(n))});
    ['opts','cond','style','dcond'].forEach(function(n){(p.get(n)||'').split(',').forEach(function(v){if(v)setR(n,v)})});
    $$('#dims input[type=range]').forEach(function(r){if(p.get(r.name)){r.value=p.get(r.name);var n=$('input[data-for='+r.name+']');if(n)n.value=r.value}});
  }

  /* --- photos (kept on this device only) --- */
  var photos=[];
  $('#photos').addEventListener('change',function(){
    photos=[].slice.call(this.files||[]).slice(0,8);
    $('.thumbs').innerHTML=photos.map(function(fl){return '<img src="'+URL.createObjectURL(fl)+'" alt="">'}).join('');
    update();track('studio_photos_added',{count:photos.length});
  });

  /* --- brief text + send --- */
  function briefText(){
    var t=['SOUTHERN SCAPES PROJECT BRIEF',''];
    rows().forEach(function(x){if(x[1])t.push(x[0]+': '+x[1])});
    var notes=$('[name=notes]',f).value.trim();if(notes)t.push('Notes: '+notes);
    var c=w.ssCollection?w.ssCollection():null;
    if(c&&c.materials.length)t.push('Saved materials: '+c.materials.map(function(m){return m.replace(/-/g,' ')}).join(', '));
    if(c&&c.photos.length)t.push('Saved inspiration photos: '+c.photos.length);
    if(c&&c.notes)t.push('Collection notes: '+c.notes);
    if(photos.length)t.push('Property photos: '+photos.length+' (attaching separately)');
    var nm=$('[name=name]',f).value.trim(),ph=$('[name=phone]',f).value.trim(),ct=$('[name=city]',f).value.trim();
    t.push('');if(nm)t.push('Name: '+nm);if(ph)t.push('Phone: '+ph);if(ct)t.push('City: '+ct);
    t.push('Plan link: '+location.origin+location.pathname+'?'+params().toString());
    return t.join('\n');
  }
  function status(msg){var s=$('.status');s.hidden=false;s.textContent=msg}
  function ready(){if(!T()){status('Pick a project type first (step 1).');location.hash='#s1';return false}return true}
  $('[data-send=sms]').addEventListener('click',function(e){
    if(!ready()){e.preventDefault();return}
    this.href='sms:'+TELN+'?&body='+encodeURIComponent(briefText());
    track('studio_send_intent',{method:'sms',type:T()});
    status('Your messaging app should open with the brief filled in'+(photos.length?'. Attach your photos there':'')+'. It is only sent when you press send in that app. On a computer? Use “Copy brief & open consultation form” instead.');
  });
  $('[data-send=form]').addEventListener('click',function(){
    if(!ready())return;
    var txt=briefText(),win=w.open(EST,'_blank','noopener');
    function done(ok){status(ok?'Brief copied. Paste it into the project details box on the consultation form'+(win?' that just opened':' (open it with the Request a Consultation button)')+'. It is only sent when you submit that form.':'Your browser blocked copying. Use “Download brief” and paste it into the consultation form.')}
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(function(){done(true)},function(){done(false)});else done(false);
    track('studio_send_intent',{method:'estimate_form',type:T()});
  });
  $('[data-send=download]').addEventListener('click',function(){
    if(!ready())return;
    var b=new Blob([briefText()],{type:'text/plain'}),a=d.createElement('a');a.href=URL.createObjectURL(b);a.download='Southern Scapes project brief.txt';d.body.appendChild(a);a.click();a.remove();
    status('Brief downloaded. Nothing has been sent yet.');track('studio_download',{type:T()});
  });
  $('[data-share]').addEventListener('click',function(){
    var u=location.origin+location.pathname+'?'+params().toString(),b=this;
    function ok(){b.textContent='Link copied';setTimeout(function(){b.textContent='Copy share link'},2000)}
    if(navigator.share&&w.matchMedia('(pointer:coarse)').matches)navigator.share({title:'My Southern Scapes project',url:u}).catch(function(){});
    else if(navigator.clipboard)navigator.clipboard.writeText(u).then(ok);
    track('studio_share',{type:T()});
  });

  /* --- events --- */
  var touched={};
  f.addEventListener('change',function(e){
    if(e.target.name==='type'){renderType();track('studio_type',{type:T()})}
    var st=e.target.closest('.st-step');if(st&&!touched[st.id]){touched[st.id]=1;track('studio_step',{step:st.id})}
    update();
  });
  f.addEventListener('input',update);
  f.addEventListener('submit',function(e){e.preventDefault()});
  w.addEventListener('ss-collection',update);
  // current step highlight
  if('IntersectionObserver' in w){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){$$('.st-prog a').forEach(function(a){a.classList.toggle('cur',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-40% 0px -55% 0px'});$$('.st-step').forEach(function(s){io.observe(s)})}

  var q=new URLSearchParams(location.search);
  if(q.get('type')){applyParams(q)}else{var it=null;try{it=JSON.parse(localStorage.getItem('ss-interest')||'null')}catch(e){}if(it&&it.studio){var x=$('input[name=type][value="'+it.studio+'"]',f);if(x)x.checked=true}renderType()}
  update();
})();
