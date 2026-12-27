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
/* 문장을 글자 조각으로 · 번호가 작은 조각부터 붙여요 */
let ID=null;const bpe=t=>{if(!ID){ID=new Map();TK.forEach((x,i)=>x&&ID.set(x,i))}const L=[];for(const w of String(t).replace(/[^가-힣 ]/g,"").split(" ").filter(Boolean)){const p=["▁",...w];for(;;){let b=-1,k=1e9;for(let i=0;i<p.length-1;i++){const z=ID.get(p[i]+p[i+1]);if(z!==undefined&&z<k){k=z;b=i}}if(b<0)break;p.splice(b,2,p[b]+p[b+1])}L.push(...p)}return L};
const lse=(q,o,n)=>{let m=-1e9,s=0;for(let k=0;k<n;k++)if(q[o+k]>m)m=q[o+k];for(let k=0;k<n;k++){const v=q[o+k]-m;if(v>-14)s+=Math.exp(v)}return m+Math.log(s)};
/* 보여 준 문장을 정말 그대로 말했는지 · 글자마다 [그 글자일 확률, 가장 비슷한 다른 글자와의 차이, 시각] */
async function fit(t,eo,n,dim,B0,G,GL,lite){const L=bpe(t),I_=L.map(x=>ID.get(x)??2),U=L.length;if(!U||U>90)return null;const H=[0,0,...I_],D_=[];for(let u=0;u<=U;u++)D_.push((await dr([H[u],H[u+1]])).data);
 const V=[new Float32Array(U+1).fill(-1e9)];V[0][0]=0;const bk=[],lp=[],mg=[],bl=[];const few=G.reduce((a,z)=>a+(z[0].match(/[가-힣]/g)||[]).length,0)<L.join("").replace(/▁/g,"").length*.7,g0=few?0:G[0][2]/40,g1=few?n-7:G[G.length-1][2]/40,w=Math.max(10,Math.ceil(U*(few?0.8:0.65)));
 const NR=new Uint8Array(n);for(const z of G)for(let k=Math.max(0,z[2]/40-99);k<=Math.min(n-1,z[2]/40+99);k++)NR[k]=1;
 for(let i=0;i<n;i++){const pv=V[i],nx=new Float32Array(U+1).fill(-1e9),b=new Uint8Array(U+1),l_=new Float32Array(U).fill(-30),m_=new Float32Array(U).fill(-30),c_=new Float32Array(U+1).fill(-1e9);
  if(B0[i]>.985&&!NR[i]){for(let u=0;u<=U;u++){nx[u]=pv[u]+Math.log(B0[i]);c_[u]=Math.log(B0[i])}}
  else{const c=(i-g0)/Math.max(1,g1-g0)*U,a=Math.max(0,Math.min(U,Math.floor(c-w))),z=Math.max(a,Math.min(U,Math.ceil(c+w))),K=z-a+1,x=new Float32Array(K*dim),y=new Float32Array(K*dim);for(let k=0;k<K;k++){x.set(eo.subarray(i*dim,(i+1)*dim),k*dim);y.set(D_[a+k],k*dim)}
   const q=(await J.run({encoder_out:new ort.Tensor("float32",x,[K,dim]),decoder_out:new ort.Tensor("float32",y,[K,dim])})).logit.data,vn=q.length/K;
   for(let k=0;k<K;k++){const u=a+k,o=k*vn,Z=lse(q,o,vn),st=pv[u]+q[o]-Z;c_[u]=q[o]-Z;if(st>nx[u]){nx[u]=st;b[u]=0}if(u<U){const e=q[o+I_[u]]-Z;let m=-1e9;for(let r=1;r<vn;r++)if(q[o+r]>m)m=q[o+r];l_[u]=e;m_[u]=q[o+I_[u]]-m;const v=pv[u]+e;if(v>nx[u+1]){nx[u+1]=v;b[u+1]=1}}}}
  V.push(nx);bk.push(b);lp.push(l_);mg.push(m_);bl.push(c_)}
 let u=U;const P=[];for(let i=n;i>0;i--)if(bk[i-1][u]){u--;P[u]=[Math.exp(lp[i-1][u]),mg[i-1][u],(i-1)*40]}
 const O=[];L.forEach((x,k)=>{for(const c of x)if(/[가-힣]/.test(c))O.push((P[k]||[0,-30,0]).map(v=>Math.round(v*100)/100))});return {o:O,s:Math.round(V[n][U]*10)/10,w:lite?null:await words(t,eo,n,dim,I_,V,bk,lp,bl,P,GL)}}
/* 낱말마다 · 그 낱말이 없었다고 볼 때가 얼마나 더 그럴듯한지, 그 자리에서 다른 소리가 얼마나 더 또렷했는지 */
async function words(t,eo,n,dim,I_,V,bk,lp,bl,P,GL){const U=I_.length,WL_=String(t).replace(/[^가-힣 ]/g,"").split(" ").filter(Boolean).map(w=>bpe(w).length);if(WL_.reduce((a,b)=>a+b,0)!==U||P.length!==U||!(V[n][U]>-1e6))return null;
 const Bk=[];Bk[n]=new Float32Array(U+3).fill(-1e9);Bk[n][U]=0;for(let i=n-1;i>=0;i--){const x=new Float32Array(U+3).fill(-1e9);for(let u=0;u<=U;u++){let v=bl[i][u]+Bk[i+1][u];if(u<U)v=Math.max(v,lp[i][u]+Bk[i+1][u+1]);x[u]=Math.max(v,-1e9)}Bk[i]=x}
 const D_=new Float64Array(n+1);{let u=0;for(let i=0;i<n;i++){const e=u<U&&P[u]&&P[u][2]===i*40;D_[i+1]=D_[i]+GL[i]-(e?lp[i][u]:bl[i][u]);if(e)u++}}
 const at=u=>P[u][2]/40,fs=V[n][U],H=[0,0,...I_],R=[];let a=0;for(const k of WL_){const b=a+k;let ok=1;for(let u=a;u<b;u++)if(P[u][1]<-.3||P[u][0]<.3)ok=0;if(ok){R.push([-9,0]);a=b;continue}
  let d=-1e9;if(b>=U)d=V[n][a];else{const c=await dr([H[a+1],I_[b]]),lo=Math.max(0,(a?at(a-1):0)-2),hi=b+1<U?Math.min(n,at(b+1)+12):n,q_=[];for(let i=lo;i<hi;i++)q_.push(i);const K=q_.length,x=new Float32Array(K*dim),y=new Float32Array(K*dim);q_.forEach((i,z)=>{x.set(eo.subarray(i*dim,(i+1)*dim),z*dim);y.set(c.data,z*dim)});
   const q=(await J.run({encoder_out:new ort.Tensor("float32",x,[K,dim]),decoder_out:new ort.Tensor("float32",y,[K,dim])})).logit.data,vn=q.length/K;let S=-1e9;q_.forEach((i,z)=>{const o=z*vn,Z=lse(q,o,vn);if(b+1<U)d=Math.max(d,S+q[o+I_[b+1]]-Z+Bk[i+1][b+2]);S=Math.max(S+q[o]-Z,V[i][a]+lp[i][b])});if(b+1>=U)d=S}
  const t0=at(a),t1=b<U?at(b):n,e0=Math.max(0,t0-2),e1=Math.min(n,at(b-1)+3);R.push([Math.round(Math.max(-60,Math.min(60,d-fs))*10)/10,Math.round(Math.min(D_[t1]-D_[t0],D_[e1]-D_[e0]+4)*10)/10]);a=b}
 return R}
async function hear(x,t,alt){const p=new Float32Array(x.length+4800);p.set(x);const [F,T]=fbank(p),eo=(await E.run({x:new ort.Tensor("float32",F,[1,T,80]),x_lens:I([T],[1])})).encoder_out,[,n,dim]=eo.dims,out=[],B0=[],GL=[];let h=[0,0],d=await dr(h),tot=0;
 for(let i=0;i<n;i++){const q=(await J.run({encoder_out:new ort.Tensor("float32",eo.data.slice(i*dim,(i+1)*dim),[1,dim]),decoder_out:d})).logit.data;let m=0;for(let k=1;k<q.length;k++)if(q[k]>q[m])m=k;const Z=lse(q,0,q.length);B0.push(Math.exp(q[0]-Z));tot+=q[m]-Z;GL.push(q[m]-Z);if(m>2){out.push([TK[m],Math.round(Math.exp(q[m]-Z)*100)/100,i*40]);h=[h[1],m];d=await dr(h)}}
 if(t){try{out.fit=await fit(t,eo.data,n,dim,B0,out,GL);if(out.fit){out.fit.g=Math.round(tot*10)/10;if(alt){out.fit.alt=[];for(const a of alt){const f=await fit(a,eo.data,n,dim,B0,out,GL,1);out.fit.alt.push(f?f.s:-1e9)}}}}catch(e){console.warn("fit",e)}}
 if(Object.keys(DC).length>400)DC={};return out}
/* 높낮이를 바꿔 다시 듣기 · r이 1보다 작으면 낮고 느리게 */
function rate(x,r){if(!r||r===1)return x;const n=Math.floor(x.length/r),y=new Float32Array(n),c=Math.min(1,1/r)*.95,H=10;for(let i=0;i<n;i++){const p=i*r,k=Math.floor(p);let s=0,w=0;for(let j=k-H+1;j<=k+H;j++){const d=p-j,v=Math.abs(d)<1e-7?c:Math.sin(Math.PI*d*c)/(Math.PI*d),h=v*(.5+.5*Math.cos(Math.PI*d/(H+1)));w+=h;s+=h*(j<0||j>=x.length?0:x[j])}y[i]=s/w}return y}
/* 높낮이는 그대로 두고 길게 늘려 듣기 · 아주 빠른 말 (f가 .65면 1.5배쯤 길어져요) */
function slow(x,f){const W=480,H=240,D=160,n=Math.max(1,Math.floor((x.length/f-W)/H)),y=new Float32Array(n*H+W),w=new Float32Array(W).map((_,i)=>.5-.5*Math.cos(2*Math.PI*i/W));let p=0;for(let k=0;k<n;k++){let q=Math.round(k*H*f);if(k){const t=p+H;let b=-1e9,o=0;for(let d=-D;d<=D;d+=4){const s=q+d;if(s<0||s+W>x.length)continue;let c=0,e=1e-6;for(let i=0;i<W;i+=3){const a=t+i<x.length?x[t+i]:0;c+=a*x[s+i];e+=x[s+i]*x[s+i]}c/=Math.sqrt(e);if(c>b){b=c;o=d}}q+=o}q=Math.max(0,Math.min(q,Math.max(0,x.length-W)));for(let i=0;i<W;i++)y[k*H+i]+=(q+i<x.length?x[q+i]:0)*w[i];p=q}return y}
let Q=Promise.resolve();
onmessage=e=>{const m=e.data;if(m.load)load().catch(x=>postMessage({bad:String(x&&x.message||x).slice(0,200)}));else if(m.x)Q=Q.then(async()=>{const a=performance.now();try{const o=await hear(m.r<0?slow(m.x,-m.r):rate(m.x,m.r),m.q,m.alt),r=Math.abs(m.r||1);if(r!==1){o.forEach(z=>z[2]=Math.round(z[2]*r));if(o.fit)o.fit.o.forEach(z=>z[2]=Math.round(z[2]*r))}postMessage({id:m.id,o,f:o.fit||null,ms:Math.round(performance.now()-a)})}catch(x){postMessage({id:m.id,o:null,bad:String(x).slice(0,200)})}})};
