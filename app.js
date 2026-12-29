/* Local, conservative suggestions. Repeated lines are recoverable exactly. */
window.suggest = text => {
 if($('mode').value==='chat')return TokenSaverChat.concise(text);
 if($('mode').value==='manual'||text.length>50000)return text;
 const lines=text.match(/[^\r\n]*(?:\r\n|\r|\n)|[^\r\n]+$/g)||[];
 const runs=[];
 for(const line of lines){const last=runs[runs.length-1];if(last&&last[0]===line)last[1]++;else runs.push([line,1])}
 const result=JSON.stringify({format:'TokenSaver runs v1',runs});
 return result.length+80<text.length?result:text;
};
const readStats=()=>{try{return JSON.parse(localStorage.getItem('ts-stats-v1')||'[]')}catch{return []}};
const writeStats=data=>{try{localStorage.setItem('ts-stats-v1',JSON.stringify(data));return true}catch{return false}};
let recorded=null,installEvent;
const drawStats=()=>{$('total').textContent=readStats().filter(r=>r.t>=Date.now()-Number($('period').value)*86400000).reduce((sum,r)=>sum+r.n,0).toLocaleString()};
$('period').onchange=drawStats;
$('save').onclick=()=>{
 const v=window.latestCounts;
 if(!v||v.a!==a.value||v.b!==b.value||!a.value.trim()||!b.value.trim()){ $('activity').textContent='انتظر العدّ وأدخل نصّين';return}
 if(v===recorded){$('activity').textContent='تم تسجيل هذه المقارنة';return}
 if(writeStats([...readStats().filter(r=>r.t>=Date.now()-30*86400000),{t:Date.now(),n:v.x-v.y}])){recorded=v;drawStats();$('activity').textContent='تم التسجيل محليًا'}else $('activity').textContent='التخزين غير متاح';
};
$('reset').onclick=()=>{if(confirm('مسح إحصائيات هذا الجهاز؟')){writeStats([]);recorded=null;drawStats()}};
$('share').onclick=async()=>{
 if(!b.value.trim())return;
 try{if(navigator.share){await navigator.share({text:b.value});return}await navigator.clipboard.writeText(b.value);$('activity').textContent='تم النسخ'}catch(e){if(e.name!=='AbortError'){$('activity').textContent='اختر النص وانسخه يدويًا';b.focus();b.select()}}
};
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();installEvent=e});
$('install').onclick=async()=>{
 if(installEvent){await installEvent.prompt();installEvent=null;return}
 $('installHelp').hidden=false;$('installHelp').textContent='من قائمة المتصفح اختر تثبيت التطبيق أو إضافة إلى الشاشة الرئيسية. المشاركة المباشرة مدعومة على بعض أجهزة Android؛ في iOS استخدم زر المشاركة في المتصفح.';
};
if(matchMedia('(display-mode: standalone)').matches)$('install').hidden=true;
$('theme').onclick=()=>document.body.classList.toggle('dark');
const dictionary={
 en:['Choose your assistant','Copy and open','Install on phone','Compare texts','Share result','Record savings','Recorded savings','Download skill','Open assistant','Copy instructions again','Review the result before sending. Edit either text.'],
 fr:['Choisissez votre assistant','Copier et ouvrir','Installer sur mobile','Comparer les textes','Partager le résultat','Enregistrer l’économie','Économies enregistrées','Télécharger la compétence','Ouvrir l’assistant','Recopier les instructions','Vérifiez le texte avant de l’envoyer.']
};
const elements=[document.querySelector('h1'),$('gpt').querySelector('span'),$('install'),document.querySelector('section h2'),$('share'),$('save'),$('statsTitle'),$('skillDownload'),$('openSetup'),$('fallback'),$('review')];
const originals=elements.map(el=>el.innerHTML),claudeOriginal=$('claude').querySelector('span').innerHTML;
$('lang').onchange=()=>{
 const l=$('lang').value,d=dictionary[l];document.documentElement.lang=l;document.documentElement.dir=l==='ar'?'rtl':'ltr';
 elements.forEach((el,i)=>{if(d)el.textContent=d[i]+(i===1?' ChatGPT':'');else el.innerHTML=originals[i]});
 if(d)$('claude').querySelector('span').textContent=d[1]+' Claude';else $('claude').querySelector('span').innerHTML=claudeOriginal;
};
$('mode').onchange=()=>{auto=$('mode').value!=='manual';custom();if(auto)b.value=window.suggest(a.value);count()};
$('handoff').onclick=async()=>{try{await navigator.clipboard.writeText(TokenSaverChat.handoff);$('handoffStatus').textContent='تم النسخ. أرسله في المحادثة الطويلة.'}catch{$('handoffStatus').textContent=TokenSaverChat.handoff}};
const shared=$('sharedInput');if(shared){a.value=shared.value;shared.remove();custom();b.value=window.suggest(a.value);count()}
drawStats();
if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(()=>{});
