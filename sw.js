/* 배우다스피치 매일 알림 — 앱이 꺼져 있어도 휴대폰이 하루 한 번 깨워 줘요 (서버 없음, 기록은 이 기기에만) */
const CFG="baeuda-cfg";
self.addEventListener("install",()=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(self.clients.claim()));
async function cfg(){try{const r=await (await caches.open(CFG)).match("cfg");return r?await r.json():null}catch(e){return null}}
async function save(o){try{await (await caches.open(CFG)).put("cfg",new Response(JSON.stringify(o)))}catch(e){}}
function ymd(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")}
const LINES=["오늘의 말하기, 기다리고 있어요.","한 문장만 말해도 오늘은 성공이에요.","목소리 깨울 시간이에요. 한 문장부터 해요.","어제의 나보다 한 걸음, 지금 시작해요."];
async function check(){const o=await cfg();if(!o||!o.on)return;const n=new Date(),t=ymd(n);
  if(o.done===t||o.noted===t)return;if(n.getHours()*60+n.getMinutes()<(o.min||0))return;
  await self.registration.showNotification("배우다스피치",{body:LINES[n.getDate()%LINES.length],icon:"icons/icon-192.png",badge:"icons/icon-192.png",tag:"baeuda-daily",data:{url:"./"}});
  o.noted=t;await save(o)}
self.addEventListener("periodicsync",e=>{if(e.tag==="baeuda-daily")e.waitUntil(check())});
self.addEventListener("notificationclick",e=>{e.notification.close();e.waitUntil(self.clients.matchAll({type:"window",includeUncontrolled:true}).then(ws=>{for(const w of ws){if("focus" in w)return w.focus()}return self.clients.openWindow("./")}))});

/* 연결이 끊겨도 열려요 · 새 버전이 먼저고, 3초 안에 답이 없거나 끊기면 폰에 담아 둔 것으로 열어요 */
const APP="baeuda-app",BASE=new URL("./",self.location).pathname;
self.addEventListener("fetch",e=>{const q=e.request,u=new URL(q.url);if(q.method!=="GET"||u.origin!==self.location.origin||q.headers.has("range"))return;const p=u.pathname.slice(BASE.length);
  if(q.mode==="navigate"){if(!/^(index\.html|new\.html)?$/.test(p))return;const k=BASE+(p==="new.html"?p:"");e.respondWith((async()=>{const c=await caches.open(APP),net=fetch(q).then(r=>{if(r.ok&&r.type==="basic")e.waitUntil(c.put(k,r.clone()));return r});const old=await c.match(k);if(!old)return net;return Promise.race([net.catch(()=>old),new Promise(z=>setTimeout(()=>z(old),3000))])})());return}
  if(/^(p3|icons|shots|voice|photo)\/|^vad\.bin$|^manifest/.test(p))e.respondWith((async()=>{const c=await caches.open(APP),old=await c.match(q,{ignoreSearch:true}),net=fetch(q).then(r=>{if(r.ok&&r.status===200)c.put(q,r.clone());return r});if(old){e.waitUntil(net.catch(()=>0));return old}return net})())});
