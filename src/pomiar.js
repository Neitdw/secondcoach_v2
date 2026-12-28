/* Zgoda na cookies, GA4 (Consent Mode v2), Pixel OpenAI, zdarzenia i formularz */
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'});
(function(){
  var cfg = window.SC_CONFIG || {};
  var gaOk = /^G-[A-Z0-9]{6,}$/.test(cfg.GA_ID||'') && cfg.GA_ID !== 'G-XXXXXXXXXX';
  var loaded = false;
  function loadGA(){
    if(loaded || !gaOk) return; loaded = true;
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+cfg.GA_ID; document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', cfg.GA_ID, {anonymize_ip:true});
  }
  // Pixel OpenAI pobieramy dopiero po zgodzie
  function loadPixel(){
    if(window.oaiq) return;
    var q=function(){ q.q.push(arguments); }; q.q=[]; window.oaiq=q;
    var js=document.createElement('script'); js.async=true; js.src='https://bzrcdn.openai.com/sdk/oaiq.min.js'; document.head.appendChild(js);
    oaiq('consent', true); oaiq('init', {pixelId:'PcYpmUYDuT5C6HxdXgT1P2'});
  }
  var sbOk = !!(cfg.SUPABASE_URL && cfg.SUPABASE_KEY);
  function sbInsert(table, row){
    if(!sbOk) return Promise.reject(new Error('no-supabase'));
    return fetch(cfg.SUPABASE_URL+'/rest/v1/'+table,{method:'POST',keepalive:true,headers:{'Content-Type':'application/json','apikey':cfg.SUPABASE_KEY,'Authorization':'Bearer '+cfg.SUPABASE_KEY,'Prefer':'return=minimal'},body:JSON.stringify(row)})
      .then(function(r){ if(!r.ok) throw new Error('sb-'+r.status); });
  }
  var sid = null; try{ sid = sessionStorage.getItem('sc_sid'); if(!sid){ sid = (window.crypto&&crypto.randomUUID)?crypto.randomUUID():String(Date.now())+Math.random().toString(16).slice(2); sessionStorage.setItem('sc_sid', sid); } }catch(e){ sid = String(Date.now())+Math.random().toString(16).slice(2); }
  var qs0 = new URLSearchParams(location.search);
  function hasConsent(){ try{ return localStorage.getItem('sc_consent')==='granted'; }catch(e){ return false; } }
  function track(name, params){
    if(gaOk && loaded){ gtag('event', name, params||{}); }
    else if(window.console && location.hostname.match(/localhost|127\.0\.0\.1/)){ console.log('[track]', name, params); }
    // Własne zdarzenia (Supabase) tylko po zgodzie na cookies analityczne; lead zapisuje się osobno.
    if(sbOk && hasConsent() && name!=='form_mailto_fallback'){
      sbInsert('events',{session_id:sid,event_name:name,params:params||{},page_path:location.pathname,utm_source:(qs0.get('utm_source')||'').slice(0,200)||null,utm_medium:(qs0.get('utm_medium')||'').slice(0,200)||null,utm_campaign:(qs0.get('utm_campaign')||'').slice(0,200)||null}).catch(function(){});
    }
  }
  window.scTrack = track;

  var banner = document.getElementById('cookie-banner');
  var stored = null; try{ stored = localStorage.getItem('sc_consent'); }catch(e){}
  if(stored === 'granted'){ gtag('consent','update',{analytics_storage:'granted'}); loadGA(); loadPixel(); }
  else if(stored !== 'denied'){ banner.classList.remove('hidden'); }
  function setConsent(v){
    try{ localStorage.setItem('sc_consent', v); }catch(e){}
    gtag('consent','update',{analytics_storage: v});
    if(window.oaiq) oaiq('consent', v === 'granted');
    banner.classList.add('hidden');
    if(v==='granted'){ loadGA(); loadPixel(); }
  }
  document.getElementById('cookie-accept').addEventListener('click', function(){ setConsent('granted'); });
  document.getElementById('cookie-reject').addEventListener('click', function(){ setConsent('denied'); });

  // --- UTM -> ukryte pola formularza
  var qs = new URLSearchParams(location.search), form = document.getElementById('second-coach-lead-form');
  ['utm_source','utm_medium','utm_campaign','utm_content'].forEach(function(k){ var el=form.querySelector('[name='+k+']'); if(el) el.value = qs.get(k)||''; });
  form.querySelector('[name=page_url]').value = location.href;
  function restoreHidden(){ ['utm_source','utm_medium','utm_campaign','utm_content'].forEach(function(k){ var el=form.querySelector('[name='+k+']'); if(el) el.value = qs.get(k)||''; }); form.querySelector('[name=page_url]').value = location.href; }

  // --- Ustawienia cookies (zmiana zgody)
  var cs = document.getElementById('cookie-settings');
  if(cs) cs.addEventListener('click', function(){ banner.classList.remove('hidden'); document.getElementById('cookie-reject').focus(); });
  // --- Wybór planu -> preselekcja pola „Interesuje mnie plan” w formularzu
  document.addEventListener('click', function(e){
    var a = e.target.closest('a[data-plan]'); if(!a) return;
    var sel = form.querySelector('[name=plan]'); if(sel) sel.value = a.getAttribute('data-plan');
    track('plan_select',{plan:a.getAttribute('data-plan')});
  });
  // --- Kliknięcia CTA
  document.addEventListener('click', function(e){
    var a = e.target.closest('a[data-cta]'); if(!a) return;
    var sec = a.closest('section'); 
    track('cta_click', {cta_text: (a.textContent||'').trim().slice(0,60), cta_section: sec ? (sec.id||'hero') : (a.closest('header')?'header':'other')});
  });
  // --- Widoczność sekcji
  if('IntersectionObserver' in window){
    var seen = {}, io = new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting && !seen[x.target.id] && (x.intersectionRatio>=0.35 || x.intersectionRect.height>=window.innerHeight*0.45)){ seen[x.target.id]=1; track('section_view',{section_id:x.target.id}); } }); },{threshold:[0.1,0.2,0.35,0.5,0.75,1]});
    document.querySelectorAll('section[id]').forEach(function(sec){ io.observe(sec); });
  }
  // --- Głębokość przewijania
  var marks = [25,50,75,90], hit = {};
  window.addEventListener('scroll', function(){
    var h = document.documentElement, p = (h.scrollTop + window.innerHeight) / h.scrollHeight * 100;
    marks.forEach(function(m){ if(p>=m && !hit[m]){ hit[m]=1; track('scroll_depth',{percent:m}); } });
  }, {passive:true});
  // --- Kalkulator i symulator (interakcje)
  var calcDone = false;
  ['sessions','mins'].forEach(function(id){ document.getElementById(id).addEventListener('input', function(){ if(!calcDone){ calcDone=true; track('calculator_use'); } }); });
  document.querySelectorAll('#tablica button').forEach(function(b){ b.addEventListener('click', function(){ track('simulator_use',{phase:b.id||(b.textContent||'').trim().slice(0,40)}); }); });
  // --- Formularz
  var started = false;
  form.addEventListener('focusin', function(){ if(!started){ started=true; track('form_start'); } });
  var err = document.getElementById('form-error'), ok = document.getElementById('form-feedback');
  form.addEventListener('submit', function(ev){
    ev.preventDefault(); err.classList.add('hidden'); ok.classList.add('hidden');
    if(form.website.value){ return; } // honeypot
    if(!form.checkValidity()){ form.reportValidity(); return; }
    var data = {}; new FormData(form).forEach(function(v,k){ if(k!=='website') data[k]=v; });
    var btn = form.querySelector('button[type=submit]'); btn.disabled = true;
    function success(){ document.dispatchEvent(new Event('sc:sent')); ok.classList.remove('hidden'); form.reset(); restoreHidden(); btn.disabled=false; track('generate_lead',{role:data.role, plan:data.plan||'', value:1, currency:'PLN'}); if(window.oaiq) oaiq("measure","lead_created",{type:"customer_action"}); }
    function fail(msg){ err.textContent = msg; err.classList.remove('hidden'); btn.disabled=false; track('form_error'); }
    function lead(){
      var n=function(k){ return (data[k]||'').toString().trim()||null; };
      return {name:n('name'),email:n('email'),message:n('message'),plan:n('plan')||n('role'),consent:!!data.consent,utm_source:n('utm_source'),utm_medium:n('utm_medium'),utm_campaign:n('utm_campaign'),utm_content:n('utm_content'),referrer:(document.referrer||'').slice(0,500)||null,page_url:(n('page_url')||'').slice(0,500)||null};
    }
    function notify(){
      // Kopia na e-mail (contact.php). Błąd nie blokuje zgłoszenia zapisanego w bazie.
      return fetch('contact.php',{method:'POST',keepalive:true,headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
        .then(function(r){ return r.ok; }).catch(function(){ return false; });
    }
    if(sbOk){
      var saved = sbInsert('leads', lead()).then(function(){ return true; }).catch(function(){ return false; });
      Promise.all([saved, notify()]).then(function(res){
        if(res[0] || res[1]) success(); else fail('Nie udało się wysłać wiadomości. Spróbuj ponownie lub napisz na '+cfg.CONTACT_EMAIL+'.');
      });
    } else if(cfg.FORM_ENDPOINT){
      fetch(cfg.FORM_ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)})
        .then(function(r){ if(r.ok) success(); else fail('Nie udało się wysłać wiadomości. Spróbuj ponownie lub napisz na '+cfg.CONTACT_EMAIL+'.'); })
        .catch(function(){ fail('Brak połączenia. Spróbuj ponownie lub napisz na '+cfg.CONTACT_EMAIL+'.'); });
    } else {
      var body = 'Imię i nazwisko: '+data.name+'\nE-mail: '+data.email+'\nRola: '+data.role+'\nPlan: '+(data.plan||'nie wybrano')+'\n\n'+data.message;
      // Brak endpointu: otwieramy pocztę, ale NIE liczymy konwersji (nie wiemy, czy wiadomość została wysłana).
      location.href = 'mailto:'+cfg.CONTACT_EMAIL+'?subject='+encodeURIComponent('Konsultacja Second Coach')+'&body='+encodeURIComponent(body);
      btn.disabled=false; track('form_mailto_fallback',{role:data.role});
    }
  });
})();
