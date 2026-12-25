/* 한국어 글자 알아듣기 · 이 폰 안에서만 계산해요 (모델과 실행기 정보는 LICENSE.txt) */
importScripts("ort.js");
const N=512,WL=400,HOP=160,CN="bd-asr-1",FL=["enc.bin","dec.bin","join.bin","ort.wasm.bin","tokens.txt"],SZ=[55829577,2300000,2100000,4100000,40000];
const win=new Float32Array(WL).map((_,i)=>Math.pow(.5-.5*Math.cos(2*Math.PI*i/(WL-1)),.85)),cosT=new Float32Array(N/2),sinT=new Float32Array(N/2);for(let i=0;i<N/2;i++){cosT[i]=Math.cos(2*Math.PI*i/N);sinT[i]=Math.sin(2*Math.PI*i/N)}
const mel=f=>1127*Math.log(1+f/700),BINS=(()=>{const lo=mel(20),hi=mel(7600),d=(hi-lo)/81,o=[];for(let b=0;b<80;b++){const l=lo+b*d,c=l+d,r=c+d,w=[];let s=-1;for(let k=0;k<N/2;k++){const m=mel(k*16000/N);if(m>l&&m<r){if(s<0)s=k;w.push(m<=c?(m-l)/(c-l):(r-m)/(r-c))}}o.push([s,Float32Array.from(w)])}return o})();
function fbank(x){const T=Math.floor((x.length+HOP/2)/HOP),F=new Float32Array(T*80),re=new Float32Array(N),im=new Float32Array(N),fr=new Float32Array(WL);
 for(let t=0;t<T;t++){const st=HOP*t+HOP/2-WL/2;let m=0;for(let i=0;i<WL;i++){let j=st+i;while(j<0||j>=x.length)j=j<0?-j-1:2*x.length-1-j;fr[i]=x[j];m+=x[j]}m/=WL;for(let i=0;i<WL;i++)fr[i]-=m;for(let i=WL-1;i>0;i--)fr[i]-=.97*fr[i-1];fr[0]-=.97*fr[0];
  re.fill(0);im.fill(0);for(let i=0;i<WL;i++){let r=0;for(let b=0,v=i;b<9;b++){r=r<<1|v&1;v>>=1}re[r]=fr[i]*win[i]}for(let L=2;L<=N;L<<=1){const H=L>>1,s=N/L;for(let i=0;i<N;i+=L)for(let j=0;j<H;j++){const c=cosT[j*s],d=-sinT[j*s],a=i+j,b=a+H,p=re[b]*c-im[b]*d,q=re[b]*d+im[b]*c;re[b]=re[a]-p;im[b]=im[a]-q;re[a]+=p;im[a]+=q}}
  for(let b=0;b<80;b++){const [s,w]=BINS[b];let e=0;for(let k=0;k<w.length;k++){const z=s+k;e+=w[k]*(re[z]*re[z]+im[z]*im[z])}F[t*80+b]=Math.log(Math.max(e,1.1920929e-7))}}return [F,T]}
let E,D,J,TK=[],DC={};
async function grab(f,on){const C=self.caches?await caches.open(CN).catch(()=>null):null;let r=C&&await C.match(f);if(r){on(1);return r.arrayBuffer()}r=await fetch(f);if(!r.ok)throw Error(f+" "+r.status);
 const rd=r.body.getReader(),P=[];let n=0;for(;;){const {done,value}=await rd.read();if(done)break;P.push(value);n+=value.length;on(n)}const b=new Blob(P);if(C)await C.put(f,new Response(b)).catch(()=>{});return b.arrayBuffer()}
const gun=b=>new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
async function load(){const got=SZ.map(()=>0),tot=SZ.reduce((a,b)=>a+b);let lp=-1;const up=i=>n=>{got[i]=n===1?SZ[i]:Math.min(SZ[i],n);const p=Math.floor(got.reduce((a,b)=>a+b)/tot*100);if(p!==lp)postMessage({p:lp=p})};
 const B=await Promise.all(FL.map((f,i)=>grab(f,up(i))));ort.env.wasm.numThreads=1;ort.env.wasm.wasmPaths=self.location.href.replace(/[^/]*$/,"");ort.env.wasm.wasmBinary=await gun(B[3]);
 TK=new TextDecoder().decode(B[4]).split("\n");const op={graphOptimizationLevel:"all",enableCpuMemArena:true};const mk=async i=>{const u=new Uint8Array(await gun(B[i]));B[i]=null;return ort.InferenceSession.create(u,op)};
 D=await mk(1);J=await mk(2);E=await mk(0);const a=performance.now();await hear(new Float32Array(32000));postMessage({ready:1,ms:Math.round(performance.now()-a)})}
const I=(a,d)=>new ort.Tensor("int64",BigInt64Array.from(a.map(BigInt)),d);
async function dr(h){const k=h.join();return DC[k]||(DC[k]=(await D.run({y:I(h,[1,2])})).decoder_out)}
async function hear(x){const p=new Float32Array(x.length+4800);p.set(x);const [F,T]=fbank(p),eo=(await E.run({x:new ort.Tensor("float32",F,[1,T,80]),x_lens:I([T],[1])})).encoder_out,[,n,dim]=eo.dims,out=[];let h=[0,0],d=await dr(h);
 for(let i=0;i<n;i++){const q=(await J.run({encoder_out:new ort.Tensor("float32",eo.data.slice(i*dim,(i+1)*dim),[1,dim]),decoder_out:d})).logit.data;let m=0,s=0;for(let k=1;k<q.length;k++)if(q[k]>q[m])m=k;if(m>2){for(let k=0;k<q.length;k++)s+=Math.exp(q[k]-q[m]);out.push([TK[m],Math.round(100/s)/100,i*40]);h=[h[1],m];d=await dr(h)}}
 if(Object.keys(DC).length>400)DC={};return out}
let Q=Promise.resolve();
onmessage=e=>{const m=e.data;if(m.load)load().catch(x=>postMessage({bad:String(x&&x.message||x).slice(0,200)}));else if(m.x)Q=Q.then(async()=>{const a=performance.now();try{const o=await hear(m.x);postMessage({id:m.id,o,ms:Math.round(performance.now()-a)})}catch(x){postMessage({id:m.id,o:null,bad:String(x).slice(0,200)})}})};
