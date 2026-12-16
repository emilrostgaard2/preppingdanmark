(()=>{'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const lager={hent(k,d){try{return JSON.parse(localStorage.getItem('pd_'+k))??d}catch{return d}},gem(k,v){try{localStorage.setItem('pd_'+k,JSON.stringify(v))}catch{}}};
const kr=x=>Math.round(x).toLocaleString('da-DK')+'\u00a0kr.',tal=x=>x.toLocaleString('da-DK',{maximumFractionDigits:1});
const ren=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* menu */
const punkter=$$('.nav>li:not(.mob)'),burger=$('.burger'),nav=$('#nav'),bred=matchMedia('(min-width:981px)');
const luk=x=>punkter.forEach(l=>{if(l!==x){l.classList.remove('åben');$('button',l).setAttribute('aria-expanded','false')}});
punkter.forEach(l=>{const b=$('button',l);let t;
 const sæt=v=>{if(v)luk(l);l.classList.toggle('åben',v);b.setAttribute('aria-expanded',v)};
 b.addEventListener('click',e=>{if(bred.matches&&e.detail&&l.dataset.hover){delete l.dataset.hover;return}sæt(!l.classList.contains('åben'))});
 l.addEventListener('pointerenter',e=>{if(bred.matches&&e.pointerType==='mouse'){clearTimeout(t);t=setTimeout(()=>{l.dataset.hover=1;sæt(true);setTimeout(()=>delete l.dataset.hover,350)},90)}});
 l.addEventListener('pointerleave',e=>{if(bred.matches&&e.pointerType==='mouse'){clearTimeout(t);t=setTimeout(()=>sæt(false),220)}})});
burger?.addEventListener('click',()=>{const v=!nav.classList.contains('åben');nav.classList.toggle('åben',v);burger.setAttribute('aria-expanded',v);document.body.style.overflow=v?'hidden':''});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){luk();if(nav.classList.contains('åben')){burger.click();burger.focus()}}});
document.addEventListener('click',e=>{if(bred.matches&&!e.target.closest('.nav'))luk()});
bred.addEventListener('change',()=>{nav.classList.remove('åben');burger.setAttribute('aria-expanded','false');document.body.style.overflow='';luk()});
/* min liste */
const N=12;let liste=lager.hent('liste',[]);
const visListe=()=>{$$('[data-min]').forEach(x=>x.textContent=liste.length+'/'+N);$$('input[data-punkt]').forEach(i=>i.checked=liste.includes(i.dataset.punkt));
 const b=$('#bar');if(b){b.style.width=liste.length/N*100+'%';$('#bartekst').textContent=liste.length===N?'Alt er på plads. Godt gået!':liste.length+' af '+N+' på plads';$('#faerdig').hidden=liste.length<N}};
document.addEventListener('change',e=>{const p=e.target.dataset?.punkt;if(!p)return;liste=liste.filter(x=>x!==p);if(e.target.checked)liste.push(p);lager.gem('liste',liste);visListe()});
$$('summary .kryds').forEach(k=>k.addEventListener('click',e=>e.stopPropagation()));visListe();
$('#nulstil')?.addEventListener('click',()=>{liste=[];lager.gem('liste',liste);visListe()});
/* kalenderfil */
$$('[data-ics]').forEach(b=>b.addEventListener('click',()=>{const d=new Date();d.setMonth(d.getMonth()+6);const f=x=>x.toISOString().slice(0,10).replace(/-/g,''),n=new Date(d);n.setDate(n.getDate()+1);
 const t=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Prepping Danmark//DA','BEGIN:VEVENT','UID:'+Date.now()+'@preppingdanmark.dk','DTSTAMP:'+f(new Date())+'T080000Z','DTSTART;VALUE=DATE:'+f(d),'DTEND;VALUE=DATE:'+f(n),'RRULE:FREQ=MONTHLY;INTERVAL=6','SUMMARY:Tjek hjemmeberedskabet','DESCRIPTION:Skift vandet\\, tjek datoer på mad og medicin\\, lad powerbanks op\\, prøv radioen.','END:VEVENT','END:VCALENDAR'].join('\r\n');
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/calendar'}));a.download='tjek-beredskabet.ics';a.click()}));
$$('[data-print]').forEach(b=>b.addEventListener('click',()=>print()));
/* indholdsfortegnelse */
const toc=$('.toc');if(toc){if(!bred.matches)toc.open=false;const l=$$('a',toc),m=new Map(l.map(a=>[document.getElementById(a.hash.slice(1)),a]));
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){l.forEach(a=>a.classList.remove('nu'));m.get(e.target).classList.add('nu')}}),{rootMargin:'-90px 0px -65% 0px'});m.forEach((a,h)=>h&&io.observe(h));
 l.forEach(a=>a.addEventListener('click',()=>{if(!bred.matches)toc.open=false}))}
/* forside: 72 timer */
const tid=$('#tid');if(tid){const T=[
 [0,'Strømmen går',['Alt bliver sort. Hvem så sidst lommelygten?','Wifi dør. Mobilnettet virker måske lidt endnu.','Køleskabet er koldt. Lad døren være lukket.'],['Lygten hænger i entréen. Den virker.','Wifi dør, men powerbanken er ladet op.','Køleskabet er koldt. Lad døren være lukket.']],
 [2,'To timer senere',['Mobilens lygte æder batteriet.','Flere mobilmaster kan være løbet tør for batteri.','Komfuret er dødt. Aftensmaden bliver knækbrød.'],['Lanternen lyser stuen op.','Radioen kører på P4 og siger, hvad der sker.','I spiser det fra køleskabet, der ikke kan holde sig.']],
 [6,'Seks timer',['Stearinlys i flasker. Pas på gardinerne.','12 % strøm tilbage. Ingen ved noget.','Kød og mælk har stået lunt for længe.'],['Lygterne har friske batterier.','Nyheder hver time, uden internet.','Brænderen står på terrassen. Der er varm suppe.']],
 [24,'Et døgn',['I går i seng, når det bliver mørkt.','Telefonen er flad. Det er naboens også.','Fryseren begynder at tø. Vandtrykket kan svigte.'],['To lygter og batterier nok til ugen.','Telefonen er ladet op en gang til.','Ni liter vand pr. person står i skabet.']],
 [48,'To døgn',['Koldt og mørkt i alle rum.','I kører efter nyheder i bilradioen.','Butikkerne tager måske kun kontanter. Har I nogen?'],['Alle sover i stuen. Der er varmest.','Radioen har fået tre minutters håndsving.','I åbner dåserne og har kontanter i skuffen.']],
 [72,'Tre døgn',['Det gik. Men det var hårdt.','I aftaler at købe en radio.','I aftaler at købe vand.'],['Det her var målet: tre døgn på egen hånd.','I har også kunnet hjælpe naboen.','Skabet skal fyldes op igen. Det er alt.']]];
 const i=$('input',tid),hero=$('.hero');let klar=false;
 const vis=()=>{const t=T[+i.value];$('#urnavn').textContent=t[1];$('#urtime').textContent=t[0]===1?'1 time':t[0]+' timer';i.setAttribute('aria-valuetext',t[0]+' timer: '+t[1]);
  (klar?t[3]:t[2]).forEach((x,n)=>$('#st'+n).textContent=x);hero.style.setProperty('--sluk',+i.value===0&&!tid.dataset.rørt?0:klar?.82:1);hero.style.setProperty('--stear',klar?1:0)};
 i.addEventListener('input',()=>{tid.dataset.rørt=1;vis()});$$('.valg button',tid).forEach((b,n)=>b.addEventListener('click',()=>{tid.dataset.rørt=1;klar=n===1;$$('.valg button',tid).forEach((x,m)=>x.setAttribute('aria-pressed',m===n));vis()}));vis()}
/* husstand: tællere delt mellem forside og beregner */
const H=Object.assign({voksne:2,boern:0,baby:0,hund:0,kat:0},lager.hent('hus',{}));
const tæl=$$('[data-tael]');if(tæl.length){const D=+($('#dage')?.value||3);let dage=D,bolig='hus';const V=JSON.parse($('#varedata')?.textContent||'{}');
 const regn=()=>{const p=H.voksne+H.boern+H.baby,L=p*3*dage,hl=H.hund*1.5*dage,kl=H.kat*.25*dage,al=L+hl+kl;
  return{p,L,hl,kl,al,kcal:H.voksne*2000*dage+H.boern*1500*dage,penge:p*250,ruller:Math.max(1,Math.ceil(p*dage/4))}};
 const tegn=()=>{tæl.forEach(t=>{const k=t.dataset.tael;$('output',t).textContent=H[k];$('button:first-of-type',t).disabled=H[k]<=(k==='voksne'?1:0)});lager.gem('hus',H);const r=regn(),q=$('#kvit');if(!q)return;
  const fuld=q.dataset.fuld!==undefined,m=x=>Math.ceil(x),K=H.voksne+H.boern,s=dage/3;const R=[];
  const dyr=(H.hund||H.kat)?', heraf '+tal(r.hl+r.kl)+' til dyrene':'';
  R.push(['Drikkevand','3 liter pr. person i døgnet'+dyr,tal(r.al)+' liter']);
  if(fuld&&K){R.push(['Knækbrød eller kiks','cirka 500 g pr. person',tal(K*.5*s)+' kg']);R.push(['Havregryn eller müsli','',tal(K*.5*s)+' kg']);R.push(['Grøntsager på dåse','også flåede tomater',tal(K*1.5*s)+' kg']);R.push(['Bønner og linser på dåse','',tal(K*.3*s)+' kg']);R.push(['Fisk på dåse','makrel, tun, sardiner',tal(K*.3*s)+' kg']);R.push(['Pasta eller couscous','couscous kræver mindst varme',tal(K*.5*s)+' kg']);R.push(['Nødder','',Math.round(K*100*s)+' g'])}
  else if(K)R.push(['Mad, der kan stå i skabet','cirka '+r.kcal.toLocaleString('da-DK')+' kcal i alt',K*dage+' dagsrationer']);
  if(H.baby)R.push(['Til den mindste','modermælkserstatning, grød og bleer efter jeres vaner',dage+' døgn']);
  if(H.hund)R.push(['Hundefoder','samme mængde som normalt',H.hund*dage+' dagsrationer']);if(H.kat)R.push(['Kattefoder','husk bakke og grus',H.kat*dage+' dagsrationer']);
  R.push(['Kontanter','mønter og små sedler',kr(r.penge)]);if(fuld){R.push(['Toiletpapir','vores skøn',r.ruller+(r.ruller===1?' rulle':' ruller')]);R.push(['FM-radio','med batteri, håndsving eller solcelle','1 stk.']);R.push(['Lygter','en til hver, der kan gå selv',K+' stk.'])}
  $('#kvittabel').innerHTML=R.map(x=>'<tr><td>'+x[0]+(x[1]?'<small>'+x[1]+'</small>':'')+'</td><td>'+x[2]+'</td></tr>').join('');
  $('#kvittitel').textContent='Til '+r.p+(r.p===1?' person':' personer')+' i '+dage+' døgn';
  const f=$('#forslag');if(f&&V.dunk20){const dunke=m(r.al/20),mad=K*(dage<=3?1:m(dage/3));const X=[['dunk20',dunke],['radio10',1],['lygte',Math.min(K,3)],['mad3',mad],['aa40',1]];let sum=0;
   f.innerHTML=X.map(([k,n])=>{const v=V[k];sum+=v.p*n;return'<li><a href="'+ren(v.u)+'" target="_blank" rel="sponsored nofollow noopener">'+n+' x '+ren(v.n)+'</a><span>'+kr(v.p*n)+'</span></li>'}).join('');$('#forslagsum').textContent=kr(sum);$('#udenmad').textContent=kr(sum-V.mad3.p*mad)}
  $('#flytvand')&&($('#flytvand').textContent=r.al>=20?'Vandet vejer '+Math.round(r.al)+' kg. Fordel det på flere dunke og flere steder i boligen.':'Det svarer til '+m(r.al/1.5)+' flasker à 1,5 liter.')};
 tæl.forEach(t=>{const k=t.dataset.tael,[a,b]=$$('button',t);a.addEventListener('click',()=>{H[k]--;tegn()});b.addEventListener('click',()=>{if(H[k]<12)H[k]++;tegn()})});
 $('#dage')?.addEventListener('change',e=>{dage=+e.target.value;tegn()});tegn()}
/* sirener: mønster og bløde prøvetoner */
let ctx,stopTone;$$('.sirene button').forEach(b=>b.addEventListener('click',()=>{const i=b.getAttribute('aria-pressed')==='true';$$('.sirene button').forEach(x=>{x.setAttribute('aria-pressed','false');$('path',x).classList.remove('spil')});stopTone?.();if(i)return;
 b.setAttribute('aria-pressed','true');const p=$('path',b);void p.getBoundingClientRect();p.classList.add('spil');
 try{ctx=ctx||new(window.AudioContext||window.webkitAudioContext)();ctx.resume();const o=ctx.createOscillator(),g=ctx.createGain(),t=ctx.currentTime;o.type='sine';g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.07,t+.1);g.gain.setValueAtTime(.07,t+4.8);g.gain.linearRampToValueAtTime(0,t+5);
  const s=b.dataset.sig;if(s==='stig'){for(let n=0;n<2;n++){o.frequency.setValueAtTime(260,t+n*2.5);o.frequency.linearRampToValueAtTime(520,t+n*2.5+.5);o.frequency.linearRampToValueAtTime(260,t+n*2.5+2.45)}}else if(s==='fald'){for(let n=0;n<5;n++){o.frequency.setValueAtTime(560,t+n);o.frequency.linearRampToValueAtTime(240,t+n+.92)}}else o.frequency.setValueAtTime(400,t);
  o.connect(g).connect(ctx.destination);o.start();o.stop(t+5);let slut=false;stopTone=()=>{if(!slut){slut=true;try{o.stop()}catch{}}};o.onended=()=>{slut=true;b.setAttribute('aria-pressed','false')}}catch{}}));
/* P4 */
const p4=$('#p4by');if(p4){const vis=()=>{const o=p4.selectedOptions[0];if(!o.value)return;$('#p4svar').hidden=false;$('#p4mhz').textContent=o.value.replace('.',',')+' MHz';$('#p4reg').textContent=o.dataset.r+', sender: '+o.dataset.s;lager.gem('p4',p4.selectedIndex)};p4.addEventListener('change',vis);const g=lager.hent('p4',0);if(g){p4.selectedIndex=g;vis()}}
/* køleskabsur */
const ku=$('#kur');if(ku){const f=$('input',ku),d=new Date();d.setMinutes(d.getMinutes()-d.getTimezoneOffset());f.value=d.toISOString().slice(0,16);
 const vis=()=>{const t=new Date(f.value);if(isNaN(t))return;const s=h=>new Date(+t+h*36e5).toLocaleString('da-DK',{weekday:'long',hour:'2-digit',minute:'2-digit'});$('#kur4').textContent=s(4);$('#kur24').textContent=s(24);$('#kur48').textContent=s(48)};f.addEventListener('input',vis);vis()}
/* powerbank */
const pb=$('#pbmah');if(pb){const u=()=>{const n=+pb.value*3.7/1000*.7/+$('#pbtlf').value;$('#pbsvar').textContent=tal(Math.round(n*10)/10);$('#pbwh').textContent=tal(+pb.value*3.7/1000)};pb.addEventListener('change',u);$('#pbtlf').addEventListener('change',u);u()}
/* test */
const te=$('#test');if(te){const Q=JSON.parse($('#testdata').textContent);let n=0,sv=[];const boks=$('#testboks');
 const vis=()=>{if(n>=Q.length)return slut();const q=Q[n];boks.innerHTML='<div class="bar" style="margin-bottom:1.3rem"><i style="width:'+n/Q.length*100+'%"></i></div><fieldset class="spm"><legend tabindex="-1">'+q.q+'</legend><div class="sv">'+q.s.map((s,i)=>'<button type="button" data-i="'+i+'">'+s[0]+'</button>').join('')+'</div></fieldset><p class="note" style="margin-top:1rem">Spørgsmål '+(n+1)+' af '+Q.length+(n?' <button type="button" id="tilb" style="background:none;border:0;text-decoration:underline;padding:.6em">Tilbage</button>':'')+'</p>';if(n)$('legend',boks).focus({preventScroll:true});
  $$('.sv button',boks).forEach(b=>b.addEventListener('click',()=>{sv[n]=+b.dataset.i;n++;vis()}));$('#tilb')?.addEventListener('click',()=>{n--;vis()})};
 const slut=()=>{const p=sv.reduce((a,i,k)=>a+Q[k].s[i][1],0),max=Q.reduce((a,q)=>a+Math.max(...q.s.map(s=>s[1])),0);let t=Math.round(p/max*72/6)*6;const v=Q[0].s[sv[0]][1],m=Q[1].s[sv[1]][1];if(v===0)t=Math.min(t,24);if(m===0)t=Math.min(t,36);const mg=Q.map((q,k)=>[q,q.s[sv[k]][1]/Math.max(...q.s.map(s=>s[1]))]).filter(x=>x[1]<1).sort((a,b)=>a[1]-b[1]).slice(0,3);
  boks.innerHTML='<p class="note">Vores bud på, hvor længe I klarer jer nogenlunde uden hjælp</p><span class="stort">'+(t>=72?'72 timer':'Cirka '+t+' timer')+'</span><div class="bar" style="margin:1rem 0 1.4rem"><i style="width:'+Math.min(100,t/72*100)+'%"></i></div>'+(mg.length?'<h3>Det her rykker mest</h3><ol>'+mg.map(x=>'<li>'+x[0].r+'</li>').join('')+'</ol>':'<p>I har styr på det. Aftal en halvårlig dag, hvor I skifter vand og tjekker datoer.</p>')+'<div class="knapper"><a class="knap" href="/tjekliste/">Gå til tjeklisten</a><button type="button" class="knap tom" id="igen">Tag testen igen</button></div>';$('#igen').addEventListener('click',()=>{n=0;sv=[];vis()})};vis()}
/* kriseplan */
const kp=$('#kpform');if(kp){const g=lager.hent('plan',{});$$('[name]',kp).forEach(i=>{if(g[i.name])i.value=g[i.name]});
 const vis=()=>{const o={};$$('[name]',kp).forEach(i=>o[i.name]=i.value.trim());lager.gem('plan',o);$('#kpud').innerHTML=$$('[name]',kp).filter(i=>i.value.trim()).map(i=>'<dt>'+ren(i.dataset.n)+'</dt><dd>'+ren(i.value.trim())+'</dd>').join('')||'<dt>Planen er tom</dt><dd>Begynd at skrive ovenfor, så dukker den op her.</dd>'};kp.addEventListener('input',vis);kp.addEventListener('submit',e=>e.preventDefault());$('#kpslet').addEventListener('click',()=>{kp.reset();$$('[name]',kp).forEach(i=>i.value='');vis()});vis()}
/* klikmåling, hvis et statistikværktøj findes */
document.addEventListener('click',e=>{const a=e.target.closest('a[data-vare]');if(a&&window.gtag)gtag('event','klik_vare',{vare:a.dataset.vare})});
})();
