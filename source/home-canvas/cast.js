/* 서원의 '이음', 풀자에서 쓰던 3D 인물 엔진을 말하기용 인물로 고쳐 씀 */

/* 풀자 3D 그림: 이음의 3D 인물을 두 사람 장면용으로 고쳐 씀 (외부 파일 없음) */
window.S3=(function(){
let still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const c3=document.createElement('canvas');let gl=null;try{gl=c3.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'low-power',preserveDrawingBuffer:true})}catch(e){}
const {sin,cos,PI,abs,min,max,hypot,floor,sqrt,atan2}=Math,lerp=(a,b,k)=>a+(b-a)*k,cl=(x,a=0,b=1)=>min(b,max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],add=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nor=a=>{const l=hypot(...a)||1;return [a[0]/l,a[1]/l,a[2]/l]};
const mul=(a,b)=>{const o=new Float32Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o};
const TR=(x,y,z)=>new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1]),SC=(x,y,z)=>new Float32Array([x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1]);
const RX=a=>new Float32Array([1,0,0,0,0,cos(a),sin(a),0,0,-sin(a),cos(a),0,0,0,0,1]),RY=a=>new Float32Array([cos(a),0,-sin(a),0,0,1,0,0,sin(a),0,cos(a),0,0,0,0,1]),RZ=a=>new Float32Array([cos(a),sin(a),0,0,-sin(a),cos(a),0,0,0,0,1,0,0,0,0,1]);
const about=(p,m)=>mul(mul(TR(...p),m),TR(-p[0],-p[1],-p[2])),at=(m,p)=>[0,1,2].map(i=>m[i]*p[0]+m[4+i]*p[1]+m[8+i]*p[2]+m[12+i]);
const wrap=a=>atan2(sin(a),cos(a)),rnd=n=>{const x=sin(n*127.1+311.7)*43758.5453;return x-floor(x)},hex=h=>{const n=parseInt(h.slice(1),16);return [n>>16,n>>8&255,n&255].map(v=>Math.pow(v/255,2.2))};
/* 뼈: 0 골반 1 가슴 2 머리 3·4 손 5·6 발 7 눈 8 벌린 입 9 다문 입 10·11 눈썹 / 색: 0 살 1 옷 2 바지 3 머리 4 신발 5 흰색 6 눈 7 입 8 상자 9 화면 */
const HIP=.62,WAIST=.74,NECK=1.1,HC=[0,1.335,0],HR=.235;
const mesh=()=>({v:[],i:[]});
function surf(M,nu,nv,f,bone,col){const b0=M.v.length/11,e=.004;for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const u=i/nu*PI*2,v=cl(j/nv,.002,.998),p=f(u,v),n=nor(cross(sub(f(u,v+e),f(u,v-e)),sub(f(u+e,v),f(u-e,v)))),b=typeof bone==='function'?bone(p):[bone,bone,0];M.v.push(...p,...n,...b,0,col)}
 for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=b0+j*(nu+1)+i;M.i.push(a,a+1,a+nu+1,a+1,a+nu+2,a+nu+1)}}
const dir=(u,v)=>[sin(u)*sin(v*PI),cos(v*PI),cos(u)*sin(v*PI)];
const egg=(M,c,r,bone,col,nu=14,nv=10,R=null)=>surf(M,nu,nv,(u,v)=>{const d=dir(u,v),q=[d[0]*r[0],d[1]*r[1],d[2]*r[2]];return add(c,R?at(R,q):q)},bone,col);
const skull=(d,k=1)=>{const lo=max(0,-d[1]),w=1-.13*lo*lo;return [HC[0]+d[0]*HR*.98*w*k,HC[1]+d[1]*HR*1.02*k,HC[2]+d[2]*HR*.96*(1-.05*lo)*k]};
const face=a=>skull(nor([sin(a[0])*cos(a[1]),sin(a[1]),cos(a[0])*cos(a[1])]));
const lathe=(M,pts,bone,col)=>surf(M,28,26,(u,v)=>{const s=v*(pts.length-1),i=min(pts.length-2,floor(s)),k=s-i,P=j=>pts[cl(j,0,pts.length-1)],h=q=>{const a=P(i-1)[q],b=P(i)[q],c=P(i+1)[q],d=P(i+2)[q];return .5*(2*b+(c-a)*k+(2*a-5*b+4*c-d)*k*k+(3*b-a-3*c+d)*k*k*k)};return [sin(u)*max(.001,h(1)),h(0),cos(u)*max(.001,h(2))+(h(3)||0)]},bone,col);
function limb(M,id,r0,r1,r2,col){const b0=M.v.length/11,nu=14,rows=[];for(let a=0;a<=4;a++){const q=a/4*PI/2;rows.push([0,r0*sin(q)+.0005,-cos(q),-r0*cos(q)])}for(let j=1;j<=18;j++){const t=j/18;rows.push([t,t<.5?lerp(r0,r1,t*2):lerp(r1,r2,t*2-1),.06,0])}for(let a=1;a<=4;a++){const q=a/4*PI/2;rows.push([1,r2*cos(q)+.0005,sin(q),r2*sin(q)])}
 rows.forEach(r=>{for(let i=0;i<=nu;i++){const u=i/nu*PI*2;M.v.push(r[0],cos(u),sin(u),r[1],r[2],r[3],id,0,0,1,col)}});for(let j=0;j<rows.length-1;j++)for(let i=0;i<nu;i++){const a=b0+j*(nu+1)+i;M.i.push(a,a+1,a+nu+1,a+1,a+nu+2,a+nu+1)}}
const sq=(x,k)=>Math.sign(x)*Math.pow(abs(x),k);
const box=(M,c,r,bone,col,R)=>surf(M,32,20,(u,v)=>{const sv=sin(v*PI),q=[sq(sin(u),.22)*sq(sv,.22)*r[0],sq(cos(v*PI),.22)*r[1],sq(cos(u),.22)*sq(sv,.22)*r[2]];return add(c,R?at(R,q):q)},bone,col);
const BROW=[-1,1].map(s=>face([s*.37,.27]));
function body(){
 const M=mesh(),spine=p=>[0,1,sm(.64,.86,p[1])];
 lathe(M,[[1.125,.001,.001,0],[1.12,.05,.048,-.004],[1.095,.088,.074,-.004],[1.055,.145,.1,-.002],[.99,.176,.118,0],[.9,.172,.124,.004],[.8,.168,.126,.006],[.7,.178,.134,.006],[.625,.184,.14,.004],[.592,.176,.133,.003],[.6,.13,.1,0],[.62,.001,.001,0]],spine,1);
 surf(M,24,8,(u,v)=>{const a=v*PI*2,R=.07+.021*cos(a);return [sin(u)*R*1.04,1.117+.021*sin(a)+cos(u)*-.008,cos(u)*R]},1,1);
 egg(M,[0,.6,0],[.152,.1,.118],0,2,20,12);egg(M,[0,1.13,0],[.056,.085,.056],1,0);surf(M,34,26,(u,v)=>skull(dir(u,v)),2,0);
 [-1,1].forEach(s=>{egg(M,[s*.229,1.315,-.012],[.026,.043,.03],2,0,12,8);const e=face([s*.36,-.03]);
  egg(M,add(e,[0,0,-.003]),[.023,.034,.013],7,6,12,10,RY(s*.36));egg(M,add(e,[-.006,.011,.0095]),[.0066,.008,.004],7,5,8,6);
  egg(M,add(BROW[s<0?0:1],[0,0,.002]),[.038,.0085,.01],s<0?10:11,3,12,6,mul(RY(s*.37),RZ(-s*.05)));
  limb(M,s<0?0:1,.053,.045,.036,1);limb(M,s<0?2:3,.074,.062,.052,2);
  const h=s<0?3:4;egg(M,[0,.052,0],[.031,.054,.042],h,0,12,10);egg(M,[s*.004,.036,.036],[.015,.033,.016],h,0,8,8,RX(.55));surf(M,14,6,(u,v)=>{const a=v*PI*2,R=.034+.01*cos(a);return [sin(u)*R,.004+.012*sin(a),cos(u)*R]},h,1);
  const f=s<0?5:6;surf(M,18,12,(u,v)=>{const d=dir(u,v);return [d[0]*.058*(1+.12*d[2]),max(-.002,.04+d[1]*(.05-.012*d[2])),.036+d[2]*.108]},f,4);surf(M,18,6,(u,v)=>{const d=dir(u,v);return [d[0]*.063*(1+.12*d[2]),cl(.012+d[1]*.03,0,.02),.036+d[2]*.114]},f,5)});
 egg(M,add(skull(nor([0,-.12,1])),[0,0,.001]),[.018,.016,.017],2,0,10,8);
 const m=skull(nor([0,-.4,1]));egg(M,add(m,[0,0,-.004]),[.036,.027,.012],8,7,14,10,RX(.38));
 surf(M,8,14,(u,v)=>{const a=(v-.5)*2,c=skull(nor([a*.25,-.42+.15*a*a,1])),r=.0088*sqrt(max(.02,1-a*a*a*a));return add(c,[sin(u)*r*.3,cos(u)*r,sin(u)*r])},9,7);
 return M}
const HAIRS=[
 {f:.44,s:.12,b:-.5,k:u=>.09+.03*cos(u-.6),w:u=>.07*sin(u*2+.6)},
 {f:.36,s:-.6,b:-.72,e:[1.12,1.5],k:(u,y)=>.075+.035*sm(1.1,1.7,abs(u))*sm(.5,-.3,y),w:u=>.05*sin(u*3+.4)},
 {f:.5,s:.1,b:-.42,k:()=>.075,w:u=>.09*sin(u+.4),x:M=>{egg(M,[0,1.49,-.215],[.052,.05,.05],2,3);surf(M,16,14,(u,v)=>{const d=dir(u,v),y=d[1];return [d[0]*.062*(1+.25*y),1.36+y*.17,-.285-.03*(1-y)+d[2]*.055]},2,3)}},
 {f:.42,s:.08,b:-.48,k:(u,y)=>.115+.016*sin(u*5)*sin(y*7),w:u=>.05*sin(u*7)}];
const hair=H=>{const M=mesh();surf(M,64,40,(u,v)=>{const d=dir(u,v),a=abs(wrap(u)),w=wrap(u),s=sm(...(H.e||[.62,1.15]),a),b=sm(1.7,2.5,a),L=lerp(lerp(H.f+H.w(w)*(1-s),H.s,s),H.b,b),k=sm(L-.07,L+.1,d[1]),top=.02*max(0,d[1]);return skull(d,lerp(.88,1+H.k(w,d[1])+top,k))},2,3);H.x&&H.x(M);return M};
const props=()=>{const a=mesh(),b=mesh(),R=RX(-.62);box(a,[0,.965,.318],[.058,.105,.011],1,6,R);box(a,add([0,.965,.318],at(R,[0,0,-.006])),[.049,.092,.009],1,9,R);
 box(b,[0,.83,.33],[.19,.14,.14],1,8);box(b,[0,.835,.33],[.035,.142,.143],1,5);return [a,b]};
/* 그리기 */
const VS=`#version 300 es
precision highp float;layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec4 b;layout(location=3)in float c;
uniform mat4 B[12],VP,LP;uniform vec3 L[16];out vec3 vN,vW,vR,vS;flat out int vC;
void main(){vec3 w,m;if(b.w>.5){int i=int(b.x)*4;vec3 S=L[i],E=L[i+1],W=L[i+2],Q=L[i+3],a=mix(S,E,.55),d=mix(E,W,.45),T;float t=p.x;
 if(t<.3){T=E-S;w=mix(S,a,t/.3);}else if(t>.7){T=W-E;w=mix(d,W,(t-.7)/.3);}else{float k=(t-.3)/.4;w=mix(mix(a,E,k),mix(E,d,k),k);T=mix(E-a,d-E,k);}
 T=normalize(T);vec3 U=normalize(Q-T*dot(Q,T)),V=cross(T,U),r=U*p.y+V*p.z;w+=r*n.x+T*n.z;m=normalize(r*sqrt(max(0.,1.-n.y*n.y))+T*n.y);vR=vec3(0);}
 else{mat4 M=B[int(b.x)]*(1.-b.z)+B[int(b.y)]*b.z;w=(M*vec4(p,1)).xyz;m=normalize(mat3(M)*n);vR=p;}
 vN=m;vW=w;vC=int(c);vec4 s=LP*vec4(w+m*.012,1);vS=s.xyz*.5+.5;gl_Position=VP*vec4(w,1);}`;
const SH=`uniform highp sampler2DShadow D;float shade(vec3 s,float r){float a=0.;for(int i=0;i<12;i++){float q=float(i)*2.4,k=sqrt((float(i)+.5)/12.)*r;a+=texture(D,vec3(s.xy+vec2(cos(q),sin(q))*k,s.z-.0016));}return a/12.;}`;
const FS=`#version 300 es
precision highp float;in vec3 vN,vW,vR,vS;flat in int vC;uniform vec3 C[10],eye;out vec4 o;const vec3 K=normalize(vec3(-.5,.95,.7));${SH}
void main(){vec3 n=normalize(vN),v=normalize(eye-vW),b=C[vC];
 if(vC==0&&vR.y>1.15){float a=length((vR-vec3(sign(vR.x)*.118,1.272,.185))*vec3(1.,1.25,1.));b=mix(b,vec3(.93,.33,.29),.42*exp(-a*a/.0016));}
 float d=dot(n,K),s=shade(vS,.0022),w=clamp((d+.28)/1.28,0.,1.),l=w*mix(.12,1.,s);
 vec3 amb=mix(vec3(.55,.48,.46),vec3(.76,.72,.72),n.y*.5+.5);float ao=smoothstep(-.1,.55,vW.y)*.25+.75;
 vec3 q=b*(amb*ao+vec3(1.02,.97,.9)*l*.72);if(vC==0)q+=b*vec3(.2,.05,.02)*(1.-abs(d))*.5;
 float f=pow(1.-max(dot(n,v),0.),3.);q+=f*vec3(.72,.6,.5)*.14;vec3 h=normalize(K+v);float sp=pow(max(dot(n,h),0.),vC==6?90.:vC==3?34.:22.);q+=sp*s*(vC==6?.7:vC==3?.06:vC==0?.045:.03);
 o=vec4(pow(q,vec3(.4545)),1);}`;
const GV=`#version 300 es
precision highp float;layout(location=0)in vec3 p;uniform mat4 VP,LP;out vec3 w,s;void main(){w=p;s=(LP*vec4(p,1)).xyz*.5+.5;gl_Position=VP*vec4(p,1);}`;
const GF=`#version 300 es
precision highp float;in vec3 w,s;uniform vec3 R[4],F[4],bg;out vec4 o;${SH}
void main(){vec3 c=bg;float m=0.,e=0.;for(int i=0;i<4;i++){if(R[i].z<=0.)continue;float d=length(w.xz-R[i].xy)-R[i].z,a=fwidth(d);m=max(m,1.-smoothstep(-a,a,d));e=max(e,1.-smoothstep(a*1.,a*3.,abs(d+.03)));}
 c=mix(c,mix(vec3(1.,.985,.965),vec3(.93,.74,.62),e),m);float k=0.;for(int i=0;i<4;i++){vec2 d=w.xz-F[i].xy;k+=F[i].z*exp(-dot(d,d)/.028);}
 float h=all(lessThan(abs(s.xy-.5),vec2(.5)))?shade(s,.0045):1.;c*=mix(vec3(.90,.84,.79),vec3(1),h);c*=1.-.24*min(1.,k);o=vec4(c,1);}`;
let pr1,prS,prG,VA=[],PV=[],shT,shF,gVA;const SM=1024,MAXW=900;let BG=[.961,.906,.851];
const prog=(v,f)=>{const p=gl.createProgram();[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]].forEach(([k,s])=>{const o=gl.createShader(k);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)&&!gl.isContextLost())throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)});gl.linkProgram(p);const u={};return {p,u:n=>n in u?u[n]:u[n]=gl.getUniformLocation(p,n)}};
const upload=M=>{const a=gl.createVertexArray();gl.bindVertexArray(a);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(M.v),gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(M.i),gl.STATIC_DRAW);[[0,3,0],[1,3,12],[2,4,24],[3,1,40]].forEach(([l,n,o])=>{gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,n,gl.FLOAT,false,44,o)});return {a,n:M.i.length}};
let meshes=null;
function setup(){
 meshes=meshes||[body(),...HAIRS.map(hair),...props()];
 pr1=prog(VS,FS);prS=prog(VS,`#version 300 es
precision mediump float;void main(){}`);prG=prog(GV,GF);
 const U=meshes.map(upload);VA=U.slice(0,5);PV=U.slice(5);gVA=gl.createVertexArray();gl.bindVertexArray(gVA);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());const G=40;gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-G,0,-G,G,0,-G,-G,0,G,G,0,G]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,3,gl.FLOAT,false,0,0);
 shT=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,shT);gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,SM,SM);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE]].forEach(a=>gl.texParameteri(gl.TEXTURE_2D,...a));
 shF=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,shF);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,shT,0);gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.enable(gl.DEPTH_TEST)}
const look=(e,c)=>{const z=nor(sub(e,c)),x=nor(cross([0,1,0],z)),y=cross(z,x);return new Float32Array([x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,e),-dot(y,e),-dot(z,e),1])};
const persp=(f,a,n,r)=>{const t=1/Math.tan(f/2);return new Float32Array([t/a,0,0,0,0,t,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0])},ortho=(s,n,f)=>new Float32Array([1/s,0,0,0,0,1/s,0,0,0,0,-2/(f-n),0,0,0,-(f+n)/(f-n),1]);
const proj=(m,p)=>{const w=m[3]*p[0]+m[7]*p[1]+m[11]*p[2]+m[15];return [(m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12])/w,(m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13])/w,w]};
/* 몸짓: 손 자리 [옆, 높이, 앞] */
const HAND={side:[.235,.63,.03],clasp:[.035,.76,.2],open:[.27,.92,.27],up:[.24,1.08,.24],mid:[.13,.9,.27],heart:[.03,.96,.16],chin:[.06,1.1,.2],give:[.2,.95,.4],wave:[.36,1.25,.2],low:[.2,.78,.2],phone:[.062,.9,.285],box:[.215,.8,.33],fold:[-.13,.92,.17],point:[.12,1.06,.42],face:[.09,1.24,.24],high:[.17,1.6,.08],wide:[.5,1.06,.05],belly:[.05,.76,.16]};
const SL=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k),CYC=.66;
function ik(S,Wt,a,b,pole){let d=sub(Wt,S),l=hypot(...d),m=(a+b)*.998;const u=nor(d);if(l>m){l=m;Wt=add(S,u,m)}l=max(l,.06);const q=(a*a-b*b+l*l)/(2*l),h=sqrt(max(0,a*a-q*q)),pp=nor(add(pole,u,-dot(pole,u)));return {E:add(add(S,u,q),pp,h),W:Wt,n:nor(cross(u,pp))}}
/* 표정: [입 모양, 눈썹 기울기, 눈썹 높이] */
const MOOD={happy:[1,.05,.006],flat:[.12,.05,0],sad:[-.9,.42,.008],angry:[-.8,-.5,-.012],worry:[-.45,.5,.012],tired:[-.25,.25,-.004],shy:[.75,.3,.008]};
function pose(p,o,t,dt){
 o=Object.assign({x:0,z:0,yaw:0,hl:'side',hr:'side',bend:.02,tw:0,hp:0,hy:0,hz:0,talk:0,eye:1,v:0,gone:0,wv:0,b:null,mood:'flat',sq:0,sh:0,puff:0,ft:0},o);
 const s=p.s,K=r=>s.on?1-Math.exp(-dt*r):1,f=(n,v,r)=>s[n]=s[n]===undefined?v:s[n]+(v-s[n])*K(r),md=MOOD[o.mood]||MOOD.flat,ph0=p.ph;
 const tk0=o.talk?abs(sin(t*8.3+ph0))*(.45+.55*abs(sin(t*3.1))):0;
 f('bend',o.bend,7);f('tw',o.tw,5);f('hp',o.hp+.02*sin(t*.9+ph0)+(o.talk?.04*sin(t*5+ph0):0),9);f('hy',o.hy+.05*sin(t*.43+ph0),6);f('hz',o.hz+.02*sin(t*.61+ph0),5);f('talk',still?o.talk*.6:tk0,24);f('mm',md[0],8);f('br',md[1],8);f('bh',md[2],8);f('x',o.x,o.v?60:5);f('z',o.z,o.v?60:5);f('sq',o.sq,5);f('sh',o.sh,9);f('puff',o.puff,6);f('ft',o.ft,5);
 s.yaw=s.yaw===undefined?o.yaw:s.yaw+wrap(o.yaw-s.yaw)*K(5);const L=(n,k)=>{const h=typeof k==='string'?HAND[k]:k;s[n]=s[n]?SL(s[n],h,K(7)):h.slice()};L('hl',o.hl);L('hr',o.hr);
 const bl=(t*.27+ph0)%1,blink=bl>.965?abs(bl-.9825)/.0175:1;f('eye',o.eye,12);s.on=1;
 const sway=(1-o.v)*sin(t*.62+ph0)*.7,ph=o.gone/CYC*2*PI,br=sin(t*1.7+ph0),A=(1-Math.pow(1-o.v,2)),root=mul(TR(s.x,0,s.z),mul(RY(s.yaw),SC(p.k,p.k,p.k)));
 const pel=mul(root,mul(TR(sway*.018,-.004-A*.02+A*.016*cos(2*ph)-s.bend*.008-s.sq*.17,-s.bend*.09-s.sq*.1),about([0,HIP,0],mul(RY(A*.12*sin(ph)),RZ(-sway*.03+A*.03*sin(ph)))))),
  che=mul(pel,about([0,WAIST,0],mul(mul(RY(s.tw-A*.2*sin(ph)),RX(s.bend+s.sq*.25+br*.008)),mul(RZ(sway*.035),SC(1+s.puff*.1,1+s.puff*.02,1+s.puff*.16))))),
  hea=mul(mul(che,TR(0,-s.sh*.045,0)),about([0,NECK,0],mul(mul(RY(s.hy+A*.08*sin(ph)),RX(s.hp-s.bend*.15)),RZ(s.hz)))),B=[pel,che,hea],Lm=[],hands=[],feet=[];
 [-1,1].forEach((sd,k)=>{const h=(k?s.hr:s.hl).slice(),sw=sin(ph)*A*sd;let q=[h[0]*sd,h[1]+br*.004,h[2]];if(o.v>0)q=add(q,[-sd*.02*A,.03*A*abs(sw),sw*.2]);if(o.wv&&k)q[0]+=.06*sin(t*9.5);
  const S=at(che,[sd*.158,1.02+br*.005+s.sh*.075,0]),up=h[1]>1.15,O=at(root,[0,0,0]),I=ik(S,at(che,q),.235*p.k,.215*p.k,sub(at(root,up?[sd*.8,-.7,.1]:[sd*.55,-.45,-.75]),O));Lm.push(S,I.E,I.W,I.n);
  const y=nor(sub(I.W,I.E)),x=I.n,z=cross(x,y),c=p.k*1.12;hands.push(new Float32Array([x[0]*c,x[1]*c,x[2]*c,0,y[0]*c,y[1]*c,y[2]*c,0,z[0]*c,z[1]*c,z[2]*c,0,...I.W,1]))});
 [-1,1].forEach((sd,k)=>{let fz=0,ly=0,tilt=0;if(o.v>0){const u=((ph/(2*PI)+(k?.5:0))%1+1)%1,a=CYC/4;if(u<.5){fz=lerp(a,-a,u*2);tilt=u>.38?(u-.38)*3:u<.08?-(.08-u)*4:0}else{const w=u*2-1;fz=lerp(-a,a,w*w*(3-2*w));ly=sin(w*PI)*.085;tilt=lerp(.42,-.32,w)}fz*=A;tilt*=A;ly*=A}
  const F=mul(root,mul(TR(sd*(.088+s.sq*.04+s.ft),ly,fz-.02),mul(RY(sd*.2*(1-A*.7)),about([0,0,tilt>0?.12:-.05],RX(tilt))))),An=at(F,[0,.075,-.012]),S=at(pel,[sd*.078,.585,0]),kn=sub(at(root,[sd*.12,0,1]),at(root,[0,0,0])),I=ik(S,An,.26*p.k,.254*p.k,kn);Lm.push(S,I.E,I.W,I.n);feet.push(F)});
 const eY=HC[1]-.007,mo=[0,HC[1]-.087,.2],tk=s.talk,hid=SC(.01,.01,.01),my=abs(s.mm)<.12?.12:s.mm;
 B.push(...hands,...feet,mul(hea,about([0,eY,0],SC(1,max(.1,min(s.eye,still?1:blink)),1))),mul(hea,about(mo,tk>.12?SC(.75+.25*tk,.25+.75*tk,1):hid)),mul(hea,about(mo,tk>.12?hid:SC(1,my,1))),
  ...[-1,1].map((sd,k)=>mul(hea,mul(TR(0,s.bh,.004),about(BROW[k],RZ(-sd*s.br))))));
 p.B=p.B||new Float32Array(192);B.forEach((m,i)=>p.B.set(m,i*16));p.L=new Float32Array(Lm.flat());p.top=at(hea,[0,1.68,0]);p.foot=at(root,[0,0,.12]);p.b=o.b;p.fx=s.x;p.fz=s.z;p.prop=o.phone?0:o.box?1:-1}
/* 사람 */
const LOOK={a:{hair:1,k:.98,c:['#ffd9ba','#d2683b','#4a4352','#4a2f22','#fff4e8']},b:{hair:0,k:1.02,c:['#f7c39c','#2f8f83','#3b4a63','#2a2529','#f2f4f7']},c:{hair:3,k:1,c:['#ffd2b0','#e0a93a','#5b6475','#5a3a28','#e9e2d6']}};
Object.assign(LOOK,{d:{hair:2,k:.97,c:['#ffd2b0','#7a68c9','#3b4a63','#6a452d','#f2f4f7']},e:{hair:0,k:1.03,c:['#f0bf98','#4e7fb8','#6a5f55','#3a302c','#efe6da']}});
/* 고객마다 인물이 바뀐다: w 직장, t 대화, k 아이, i 면접 */
const RELB={couple:{},w:{a:{hair:0,c:['#ffd9ba','#f4efe6','#3b4a63','#3a2a24','#2a2529']},b:{hair:0,k:1.05,c:['#f0bf98','#35507a','#2f3a4d','#6d6460','#23201f']}},t:{},
 k:{a:{hair:3,k:.76,c:['#ffd9ba','#e0a93a','#5b6475','#4a2f22','#fff4e8']},b:{hair:2,k:1.04,c:['#ffd2b0','#2f8f83','#4a4352','#5a3a28','#f2f4f7']},c:{hair:1,k:.75,c:['#ffd2b0','#d2683b','#4a4352','#2a2529','#fff4e8']},d:{hair:0,k:.78,c:['#f7c39c','#7a68c9','#3b4a63','#4a2f22','#f2f4f7']},e:{hair:2,k:.74,c:['#ffd2b0','#5b9a6a','#5b6475','#6a452d','#f2f4f7']}},
 i:{a:{hair:0,c:['#ffd9ba','#ffffff','#2f3a4d','#2a2529','#23201f']},b:{hair:0,k:1.03,c:['#f0bf98','#4a4352','#2f3a4d','#8d8580','#23201f']},c:{hair:2,k:1,c:['#ffd2b0','#8f3f1e','#3b4a63','#4a2f22','#23201f']}}};
let relN='couple';
let AV3={},avSig='';const person=(k,x)=>{const L=Object.assign({},LOOK[k],(RELB[relN]||{})[k]||{}),v=x;if(v){L.hair=v.hair;L.c=L.c.slice();L.c[3]=v.hc;L.c[1]=v.shirt}return {s:{},ph:{a:.4,b:2.1,c:4.2,d:5.6,e:1.2}[k],k:L.k,hair:1+L.hair,cl:new Float32Array([...L.c,'#ffffff','#1d1a20','#a8433f','#c98f5a','#dff3ff'].flatMap(hex))}};
/* 카메라: 사람이 모두 들어오게 */
function camOf(sc,a,fl){const X=sc.w||1.05,f=.5,pitch=sc.pitch===undefined?.2:sc.pitch,top=sc.top||2.06,lo0=sc.lo||0,v0=sc.tags===0||fl?.32:.72,pts=[[-X,lo0,sc.head?.25:v0],[X,lo0,sc.head?.25:v0],[-X,top,0],[X,top,0]];let lo=1,hi=20,oy=0;const view=(d,oy)=>{const c=[0,(sc.head?1.3:.85)+oy,0];return [c,[0,c[1]+sin(pitch)*d,cos(pitch)*d]]};
 for(let r=0;r<3;r++){lo=1;hi=24;for(let k=0;k<20;k++){const d=(lo+hi)/2,[c,e]=view(d,oy),m=mul(persp(f,a,.4,60),look(e,c)),q=pts.map(p=>proj(m,p)),ok=max(...q.map(v=>abs(v[0])))<.97&&max(...q.map(v=>v[1]))-min(...q.map(v=>v[1]))<1.8;ok?hi=d:lo=d}const [c,e]=view(hi,oy),m=mul(persp(f,a,.5,60),look(e,c)),q=pts.map(p=>proj(m,p)[1]);oy+=((max(...q)+min(...q))/2)*Math.tan(f/2)*hi}
 return {c:[0,(sc.head?1.3:.85)+oy,0],d:hi,pitch,f}}
function people(pr,P,vp,lp){gl.useProgram(pr.p);gl.uniformMatrix4fv(pr.u('VP'),false,vp);gl.uniformMatrix4fv(pr.u('LP'),false,lp);P.forEach(p=>{gl.uniformMatrix4fv(pr.u('B'),false,p.B);gl.uniform3fv(pr.u('L'),p.L);if(pr===pr1)gl.uniform3fv(pr.u('C'),p.cl);[VA[0],VA[p.hair],...(p.prop>=0?[PV[p.prop]]:[])].forEach(m=>{gl.bindVertexArray(m.a);gl.drawElements(gl.TRIANGLES,m.n,gl.UNSIGNED_SHORT,0)})})}
/* 말풍선과 기호 */
function heart(g,x,y,h,c){g.fillStyle=c;g.beginPath();g.moveTo(x,y+h*.75);g.bezierCurveTo(x-h*1.5,y-h*.2,x-h*.6,y-h*1.1,x,y-h*.35);g.bezierCurveTo(x+h*.6,y-h*1.1,x+h*1.5,y-h*.2,x,y+h*.75);g.fill()}
function bubble(g,x,y,s,kind,k,time,W){if(k<=0)return;s*=k;const think=/^(clock|zz|busy|broken|q|wait|rain)$/.test(kind);y-=s*.75;x=cl(x,s*1.3,W-s*1.3);y=max(y,s*.95);g.save();g.shadowColor='rgba(120,70,40,.22)';g.shadowBlur=9;g.shadowOffsetY=3;g.fillStyle='#fff';
 if(think){[[.12,1.02,.17],[0,1.3,.1]].forEach(q=>{g.beginPath();g.arc(x+q[0]*s,y+q[1]*s,q[2]*s,0,7);g.fill()})}else{g.beginPath();g.moveTo(x-s*.25,y+s*.55);g.lineTo(x,y+s*1.2);g.lineTo(x+s*.3,y+s*.55);g.fill()}
 g.beginPath();g.ellipse(x,y,s*1.2,s*.86,0,0,7);g.fill();g.restore();g.lineCap=g.lineJoin='round';const T=(t,c,z)=>{g.fillStyle=c;g.font='800 '+s*(z||1.05)+'px "Pretendard Variable",Pretendard,"Apple SD Gothic Neo","Noto Sans KR",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,x,y+s*.05)};
 if(kind==='talk'||kind==='wait')[-1,0,1].forEach(i=>{g.fillStyle=kind==='talk'?'#B4532A':'#9b8a7d';g.beginPath();g.arc(x+i*s*.5,y-(still?0:max(0,sin(time*(kind==='talk'?6:3)-i*.9))*s*.18),s*.15,0,7);g.fill()});
 else if(kind==='heart')heart(g,x,y,s*.55*(still?1:1+.07*sin(time*4)),'#ef5a6f');
 else if(kind==='broken'){heart(g,x,y,s*.58,'#d77784');g.strokeStyle='#fff';g.lineWidth=s*.13;g.beginPath();g.moveTo(x,y-s*.36);g.lineTo(x-s*.13,y-s*.08);g.lineTo(x+s*.12,y+s*.12);g.lineTo(x,y+s*.44);g.stroke()}
 else if(kind==='clock'){g.strokeStyle='#8F3F1E';g.lineWidth=s*.12;g.beginPath();g.arc(x,y,s*.52,0,7);g.stroke();const a=still?1:time*1.6;g.beginPath();g.moveTo(x+sin(a)*s*.36,y-cos(a)*s*.36);g.lineTo(x,y);g.lineTo(x+s*.2,y+s*.08);g.stroke()}
 else if(kind==='bolt'){g.fillStyle='#d9471f';g.beginPath();[[.12,-.62],[-.34,.1],[-.04,.1],[-.14,.62],[.36,-.14],[.05,-.14]].forEach((q,i)=>g[i?'lineTo':'moveTo'](x+q[0]*s,y+q[1]*s));g.fill()}
 else if(kind==='busy'){[-1,0,1].forEach(i=>{g.fillStyle=['#e0a93a','#B4532A','#2f8f83'][i+1];const h=s*(.5+.18*sin(time*5+i*2));g.beginPath();g.rect(x+i*s*.42-s*.14,y+s*.4-h,s*.28,h);g.fill()})}
 else if(kind==='rain'){g.fillStyle='#9fb0bd';g.beginPath();g.arc(x-s*.28,y-s*.08,s*.26,0,7);g.arc(x+s*.05,y-s*.22,s*.33,0,7);g.arc(x+s*.36,y-s*.06,s*.24,0,7);g.fill();g.strokeStyle='#5b8fb3';g.lineWidth=s*.1;[-.3,.05,.4].forEach((q,i)=>{const d=still?0:(time*1.4+i*.3)%1*s*.14;g.beginPath();g.moveTo(x+q*s,y+s*.26+d);g.lineTo(x+(q-.08)*s,y+s*.46+d);g.stroke()})}
 else if(kind==='zz')T('Zz','#5b6f8f',.95);else if(kind==='q')T('?','#B4532A',1.25);else if(kind==='bang')T('!','#d9471f',1.25);else if(kind==='sorry')T('미안','#8F3F1E',.62);else if(kind==='ok')T('응!','#8F3F1E',.78);else if(kind.length===3)T(kind,'#8F3F1E',.55);else if(kind.length===2)T(kind,'#8F3F1E',.72);else T(kind,'#8F3F1E',1.1)}
function tag(g,x,y,t,c,z){g.font='700 '+z+'px "Pretendard Variable",Pretendard,"Apple SD Gothic Neo","Noto Sans KR",sans-serif';g.textAlign='center';g.textBaseline='middle';const w=g.measureText(t).width+z*1.2;g.fillStyle=c;g.beginPath();const h=z*1.75;g.roundRect?g.roundRect(x-w/2,y-h/2,w,h,h/2):g.rect(x-w/2,y-h/2,w,h);g.fill();g.fillStyle='#fff';g.fillText(t,x,y+z*.06)}
/* 한 장면 그리기: v = {cv,g,P,sc,W,H} */
function draw(v,time,e,dt){const sc=v.sc,W=v.W,H=v.H,acts=sc.f(e,time),ks=sc.who||['a','b','c','d','e'];if(!gl||gl.isContextLost())return;
 const P=acts.map((o,i)=>{const p=v.P[i]||(v.P[i]=person(ks[i],sc.look));pose(p,o,time,dt);return p});if(v.cw!==W/H||v.cs!==sc){v.cam=camOf(sc,W/H,v.flat);v.cw=W/H;v.cs=sc}
 const d=v.d,cw=max(1,floor(W*d)),ch=max(1,floor(H*d));if(c3.width!==cw||c3.height!==ch){c3.width=cw;c3.height=ch}
 const cam=v.cam,zm=v.zoom||1,yaw=(still||v.flat?0:sin(time*.22)*.08)+(v.turn||0),c=[cam.c[0]+(v.cx||0),cam.c[1]+(v.cy||0),cam.c[2]],D=cam.d*zm,ey=[sin(yaw)*cos(cam.pitch)*D,c[1]+sin(cam.pitch)*D,c[2]+cos(yaw)*cos(cam.pitch)*D],vp=mul(persp(cam.f,W/H,.4,60),look(ey,c)),lc=[0,.6,0],lp=mul(ortho(2.6,.1,24),look(add(lc,nor([-.5,.95,.7]),12),lc));
 gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,null);gl.bindFramebuffer(gl.FRAMEBUFFER,shF);gl.viewport(0,0,SM,SM);gl.clear(gl.DEPTH_BUFFER_BIT);people(prS,P,lp,lp);
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cw,ch);gl.clearColor(...BG,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.bindTexture(gl.TEXTURE_2D,shT);
 const R=[],F=[];P.forEach(p=>{F.push(p.fx,p.fz,1)});if(!sc.head)P.forEach(p=>R.push(p.fx,p.fz,sc.r?sc.r(e):.46));while(R.length<12)R.push(0);while(F.length<12)F.push(0);
 gl.useProgram(prG.p);gl.uniformMatrix4fv(prG.u('VP'),false,vp);gl.uniformMatrix4fv(prG.u('LP'),false,lp);gl.uniform3fv(prG.u('R'),new Float32Array(R));gl.uniform3fv(prG.u('F'),new Float32Array(F));gl.uniform3fv(prG.u('bg'),new Float32Array(BG));gl.bindVertexArray(gVA);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 gl.useProgram(pr1.p);gl.uniform3fv(pr1.u('eye'),ey);people(pr1,P,vp,lp);
 const g=v.g;g.setTransform(1,0,0,1,0,0);g.drawImage(c3,0,0,cw,ch,0,0,v.cv.width,v.cv.height);g.setTransform(v.d,0,0,v.d,0,0);
 const px=p=>{const q=proj(vp,p);return [(q[0]*.5+.5)*W,(.5-q[1]*.5)*H]};
 if(!v.flat&&sc.tags!==0&&!v.notag)P.forEach((p,i)=>{const t=(sc.names||['나','상대'])[i];if(!t)return;const q=px([p.fx,0,p.fz+.5]);tag(g,q[0],min(H-13*(v.ts||1),q[1]+4),t,i?(i===1?'#2f6f68':'#8a6a1e'):'#B4532A',12.5*(v.ts||1))});
 P.forEach(p=>{if(!p.b)return;const q=px(p.top);p.s.bk=p.s.bn===p.b?min(1,(p.s.bk||0)+dt*5):0;p.s.bn=p.b;bubble(g,q[0],q[1]-H*.012,max(H*.082,v.flat?0:15)*(v.bs||1),p.b,still||v.flat?1:p.s.bk,time,W)})}
/* 보여 주기 */
let live=null,raf=0,last=0;
function fit(v){const r=v.cv.getBoundingClientRect();if(!r.width||!r.height)return false;const d=min(2,devicePixelRatio||1,MAXW/r.width);if(v.W!==r.width||v.H!==r.height||v.d!==d){v.W=r.width;v.H=r.height;v.d=d;v.cv.width=floor(r.width*d);v.cv.height=floor(r.height*d)}return true}
function loop(now){raf=0;if(!live)return;const v=live;if(!v.cv.isConnected||!v.cv.offsetParent){live=null;return}raf=requestAnimationFrame(loop);if(document.hidden||now-last<30)return;const r=v.cv.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;const dt=min(.1,(now-last)/1000);last=now;if(!fit(v))return;try{const nw=v.ps||now,e=max(0,(nw-v.t0)/1000);if(v.tick)v.tick(e);draw(v,nw/1000,e,v.ps?0:dt)}catch(x){live=null}}
function show(host,sc,o){if(!host)return;o=o||{};if(!api.ready){host._w=[sc,o];return}if(!api.ok||!sc){host.classList.add('no3');return}host.classList.remove('no3');let v=host._v;if(!v){const cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');host.insertBefore(cv,host.firstChild);v=host._v={cv,g:cv.getContext('2d'),P:[]}}
 if(!o.keep)v.P=[];if(v.sc!==sc||!o.keep){v.sc=sc;v.t0=performance.now()}v.ps=0;v.tick=o.tick;live=v;if(still)requestAnimationFrame(()=>{if(fit(v)){v.P.forEach(p=>p.s={});if(v.tick)v.tick(sc.still||0);draw(v,2.1,sc.still||0,.03)}});else if(!raf){last=performance.now()-40;raf=requestAnimationFrame(loop)}}
const cache={};
function thumb(sc,key,w,h){const k=relN+avSig+key+w;const cv=document.createElement('canvas'),d=2;cv.width=w*d;cv.height=h*d;cv.setAttribute('aria-hidden','true');if(!api.ok)return null;if(!cache[k]){const c=document.createElement('canvas');c.width=w*d;c.height=h*d;const v={cv:c,g:c.getContext('2d'),P:[],sc,W:w,H:h,d,flat:1,bs:sc.bs||1.45};try{draw(v,sc.tt||2.1,sc.still||2,.03)}catch(e){return null}cache[k]=c}cv.getContext('2d').drawImage(cache[k],0,0);return cv}
/* 영상용: 정해진 시각의 한 장면을 그림으로. o = {bg,zoom,cx,cy,turn,ts} */
function film(v,sc,e,time,dt,W,H,o){if(!api.ok)return null;if(!v.cv){v.cv=document.createElement('canvas');v.g=v.cv.getContext('2d');v.P=[]}if(v.cv.width!==W||v.cv.height!==H){v.cv.width=W;v.cv.height=H}Object.assign(v,{W,H,d:1,sc},o);const n=sc.f(e,time).length;let fresh=!v.P.length;if(v.n!==n||v.r!==relN){v.P=[];v.n=n;v.r=relN;fresh=true}const os=still,ob=BG;still=false;if(o.bg)BG=o.bg;try{draw(v,time,e,dt);if(fresh){v.P.forEach(p=>{p.s.bk=1});draw(v,time,e,.001)}}finally{still=os;BG=ob}return v.cv}
const api={ok:false,bg:c=>{BG=c},film,show,thumb,rel:r=>{relN=RELB[r]?r:'couple'},stop:()=>{live=null},av:o=>{AV3=o||{};avSig=JSON.stringify(AV3)}};
api.pause=x=>{if(!live)return;if(x)live.ps=performance.now();else if(live.ps){live.t0+=performance.now()-live.ps;live.ps=0}};api.wake=()=>{if(!api.ok)return;if(live&&live.cv.offsetParent)return;const h=[...document.querySelectorAll('.s3')].find(x=>x._v&&x.offsetParent);if(!h)return;live=h._v;if(still)return;if(!raf){last=performance.now()-40;raf=requestAnimationFrame(loop)}};api.init=()=>{if(api.ready)return;api.ready=true;if(gl){try{setup();api.ok=true;c3.addEventListener('webglcontextlost',e=>{e.preventDefault()});c3.addEventListener('webglcontextrestored',()=>{try{setup()}catch(e){}})}catch(e){api.ok=false;api.err=e.message}}};
return api})();

/* 말하기 장면: 나(왼쪽)와 듣는 사람 */
window.TS=(function(){
function m(){return Object.assign.apply(null,[{}].concat([].slice.call(arguments)))}
var A={x:-.58,z:.05,yaw:.72,hy:.2},B={x:.58,z:-.02,yaw:-.66,hy:-.2},C={x:1.02,z:-.5,yaw:-.62,hy:-.1};
var ST={x:-.98,z:.1,yaw:.62,hy:.12},L=[{x:.12,z:-.5,yaw:-.55},{x:.62,z:-.05,yaw:-.75},{x:1.12,z:-.55,yaw:-.7},{x:1.3,z:.22,yaw:-.95}];
/* k: talk(마주 앉은 둘) desk(면접관 둘) crowd(여러 사람) */
function make(k,a,b,b2){return {f:function(e){var x=typeof a==='function'?a(e):a,y=typeof b==='function'?b(e):b;
  if(k==='crowd')return [m(ST,x)].concat(L.map(function(l,i){return m(l,y,i===1?(b2||{}):{b:null,talk:0},{hy:(y.hy||0)+(i%2?.08:-.08),hp:(y.hp||0)+i*.02,hl:i%2?'clasp':y.hl||'side',hr:i%2?'clasp':'side'})}));
  if(k==='desk')return [m(A,{x:-.78},x),m(B,{x:.42},y,b2||{}),m(C,{x:1.08},y,{b:null,talk:0,hl:'clasp',hr:'clasp'})];
  return [m(A,x),m(B,y,b2||{})]},w:k==='crowd'?1.5:k==='desk'?1.32:1.05,names:k==='crowd'?['나']:['나'],still:2.2}}
var S={kind:function(t){return /^(w2|w4|w10|k1|k2|k7|k8|k10)$/.test(t[0])?'crowd':t[0][0]==='i'?'desk':'talk'}};
S.ask=function(k){return make(k,{hl:'clasp',hr:'clasp',mood:'worry',hp:.1,bend:-.03},k==='crowd'?{mood:'flat'}:{talk:1,hl:'low',hr:'open',mood:'flat'},{b:k==='crowd'?'q':'talk'})};
S.bad=function(k){return make(k,function(e){return {hl:'clasp',hr:'clasp',mood:'worry',hp:.3,hy:-.1,bend:.1,sh:.7,b:'wait',talk:e%2.4<.7?1:0}},{hr:'chin',hl:'fold',mood:'worry',hz:.12},{b:'q'})};
var G=[['open','low'],['low','up'],['open','open']];
S.say=function(k,n){return make(k,function(e){return {hl:G[n][0],hr:G[n][1],mood:'happy',talk:1,hp:-.05,b:'talk'}},function(e){var y=e>1.1+n*.1;return {mood:y?'happy':'flat',hp:y?.1*Math.max(0,Math.sin(e*4.2)):0,hl:'clasp',hr:'clasp',bend:y?.06:0}},{b:n===2?'heart':null})};
S.good=function(k){return make(k,{hl:'low',hr:'up',mood:'happy',b:null},{mood:'happy',hl:'heart',hr:'heart'},{b:'최고'})};
/* 체험: 내 목소리 크기에 듣는 사람이 반응한다 */
S.live=function(k,lev){var y=0,p=0;return make(k,function(e){var v=lev?lev():0;return {hl:'low',hr:v>.25?'open':'low',mood:lev?'happy':'flat',talk:v>.25?1:0,b:lev&&v>.25?'talk':null}},function(e){var v=lev?lev():0;y=v>.25?Math.min(1,y+.06):Math.max(0,y-.012);return {mood:y>.35?'happy':'flat',hp:y>.35?.12*Math.max(0,Math.sin(e*4)):0,hl:'clasp',hr:lev?'clasp':'open',bend:y*.07,talk:lev?0:1}},{b:lev?null:'talk'})};
S.pick=function(k){return make(k,{hr:'chin',hl:'fold',mood:'flat',hz:.12,b:'q'},{mood:'flat',hl:'clasp',hr:'clasp'})};
function br(e){var c=e%8;return c<2?.75*c/2:c<3?.75+.25*(c-2):1-(c-3)/5}
S.breath={f:function(e0){var e=e0*8/5.6,k=br(e),u=e%8<3;return [{x:0,z:0,yaw:.1,puff:k,hl:[.2+.26*k,.68+.36*k,.1],hr:[.2+.26*k,.68+.36*k,.1],hp:u?-.12*k:.06,eye:.14,mood:'happy',sh:u?.3*k:0}]},r:function(e){return .34+.38*br(e*8/5.6)},w:.95,tags:0,still:2};
S.br=br;return S})();
