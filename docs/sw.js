/* Offline support. Tries the site first, so updates arrive, and falls back to the saved copy. */
const C="budget-9fe7922efca3",F=["./", "OFL-fredoka.txt", "OFL-nunito-sans.txt", "fredoka-ext.woff2", "fredoka.woff2", "icon-180.png", "icon-192.png", "icon-512.png", "manifest.webmanifest", "nunito-sans-ext.woff2", "nunito-sans.woff2"];
addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{cache:"reload"})))).then(()=>skipWaiting())));
addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith("budget-")&&n!==C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||new URL(r.url).origin!==location.origin)return;
 const saved=()=>caches.open(C).then(c=>c.match(r.mode==="navigate"?"./":r,{ignoreSearch:true}));
 if(r.mode!=="navigate"){e.respondWith(saved().then(x=>x||fetch(r)));return}
 const slow=new Promise(ok=>setTimeout(ok,3000)).then(saved);
 e.respondWith(Promise.race([fetch(r).then(x=>x.ok?x:saved().then(y=>y||x)),slow.then(x=>x||fetch(r))]).catch(()=>saved().then(x=>x||Response.error())))});
