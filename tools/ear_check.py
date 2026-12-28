#!/usr/bin/env python3
# 한 소리만 다르게 들렸을 때 · 그 말만 한 번 더 하고, 두 번째에는 넘어가고, 잘못 들었다고 하면 너그러워지는지
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BAD=0
def ok(c,t,x=""):
    global BAD
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"));BAD+=not c
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);g=b.new_page(locale="ko-KR",viewport={"width":390,"height":780});E=[];g.on("pageerror",lambda e:E.append(str(e)));g.goto("file://"+os.path.join(R,os.environ.get("PAGE","new.html")));g.wait_for_timeout(1500)
    r=g.evaluate("""()=>{const q='우리 약속 지켜요.',W=['우리','약속','지켜요'],TK=[['▁우리',.99,100],['▁약속',.99,500],['▁지켜요',.99,900]],n=7,F=e=>({o:Array.from({length:n},(_,i)=>[.95,3,100+i*150]),s:-3,g:-3,w:W.map(()=>[-9,0]),e}),
     bad={z:9,n:14,w:[[[0,'으리',-4,'v']],[[1,'약석',40,'v'],[0,'먁속',-9,'o']],[[0,'치켜요',-5,'o']]]},good={z:3,n:14,w:[[[0,'으리',-4,'v']],[[1,'약석',-12,'v']],[[0,'치켜요',-5,'o']]]};
     S.er=null;const R_=[],J=e=>{const A=asJudge(q,TK,F(e)),r={A,TK,db:-20,nf:-70,hf:-18,g:0,lim:1500,pt:1,dur:1500};return [...dpJudge({q},r,null),A.s.join(''),A.pass]};
     R_.push(J(good));DP.erq=null;R_.push(J(bad));R_.push(J(good));DP.erq=null;R_.push(J(bad));R_.push(J(bad));DP.erq=null;DP.ere=null;
     S.er=null;let k=0;for(;k<9;k++){DP.erq=null;const x=J(bad);if(x[0])break;erNo()}R_.push(k);const F0=F();delete F0.e;const A=asJudge(q,TK,F0);R_.push([A.pass,A.er]);S.er=null;return R_}""")
    ok(r[0][0]==1 and r[0][4],"맞게 말하면 바로 통과",r[0]);ok(r[1][0]==0 and r[1][1]=="‘약속’이 ‘약석’처럼 들렸어요" and r[1][2]=="snd" and r[1][3]=="1112111","다르게 들린 말과 글자를 짚음",r[1])
    ok(r[2][0]==1 and "약속" in r[2][1],"고치면 칭찬",r[2]);ok(r[3][0]==0 and r[4][0]==1,"같은 말은 한 번만 다시 시킴",r[3:5]);ok(1<=r[5]<=8,"제대로 말했다고 하면 너그러워짐",r[5]);ok(r[6]==[True,None],"새 귀가 없어도 그대로 됨",r[6]);ok(not E,"오류 없음",E[:3]);b.close()
s=open(os.path.join(R,"asr/worker6.js"),encoding="utf8").read();ok(os.path.getsize(os.path.join(R,"asr/ear.bin"))>1e6 and "ear.bin" in s and "fetch(" in s and "XMLHttp" not in s and "http" not in s,"새 귀 파일이 있고 밖으로 보내지 않음")
sys.exit(bool(BAD))
