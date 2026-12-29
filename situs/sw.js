// Jaringan dulu supaya versi baru langsung terpakai; simpanan dipakai saat tidak ada internet.
const N='arunika-1',F=['./','huruf/figtree.woff2','huruf/gabarito.woff2','ikon/ikon.svg','ikon/192.png','manifest.webmanifest'];
self.addEventListener('install',e=>e.waitUntil(caches.open(N).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('arunika-')&&x!=N).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET'||new URL(r.url).origin!=location.origin)return;
  e.respondWith(fetch(r).then(a=>{if(a.ok){const b=a.clone();e.waitUntil(caches.open(N).then(c=>c.put(r,b)))}return a}).catch(()=>caches.match(r).then(a=>a||(r.mode=='navigate'?caches.match('./'):Response.error()))))});
