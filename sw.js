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
