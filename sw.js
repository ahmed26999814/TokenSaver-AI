const CACHE='tokensaver-v7';
const FILES=['./','./index.html','./tools.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./app.js','./chat.js','./counter.js','./token-saver-ai.zip'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('tokensaver-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 const u=new URL(e.request.url),base=new URL(self.registration.scope);
 if(u.origin!==base.origin||!u.pathname.startsWith(base.pathname))return;
 if(e.request.method==='POST'&&['index.html','tools.html'].some(f=>u.pathname===new URL(f,base).pathname)){
  e.respondWith((async()=>{
   const form=await e.request.formData(),s=[form.get('title'),form.get('text'),form.get('url')].filter(v=>typeof v==='string'&&v).join('\n');
   const cache=await caches.open(CACHE),template=await (await cache.match('./tools.html')).text();
   const escaped=s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
   return new Response(template.replace('<!-- SHARE_INPUT -->',()=>'<textarea hidden id="sharedInput">\n'+escaped+'</textarea>'),{headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'}});
  })());return;
 }
 if(e.request.method==='GET'&&FILES.some(f=>new URL(f,base).pathname===u.pathname)){
  e.respondWith(caches.open(CACHE).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)));
 }
});
