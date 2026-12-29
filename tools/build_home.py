# 2분 말하기 체험(practice.js)을 캔버스 원본 안에 넣는다. 고칠 때는 practice.js 만 고친다.
SRC='source/home-canvas/Main.dc.html'
s=open(SRC,encoding='utf-8').read(); PR=open('source/home-canvas/practice.js',encoding='utf-8').read().strip().replace('/*PLAN*/',open('source/home-canvas/plan.js',encoding='utf-8').read().strip())
TP=open('source/home-canvas/topics.js',encoding='utf-8').read().strip(); PF=PR.replace('/*TOPICS*/',''); PR=PR.replace('/*TOPICS*/',TP); assert '/*TOPICS*/' not in PR
assert '</script' not in PR
import re as _r; _c=lambda t,p:_r.findall(p,t); assert _c(open('source/home-canvas/plan.js',encoding='utf-8').read(),r"\['([wtki]\d)', '([^']+)', '[wtki]\d+'")==_c(s[s.index('    const P = ['):s.index('    const PV')],r"\['([wtki]\d)', '([^']+)'\]"), '고민 이름이 plan.js 와 Main.dc.html 에서 다릅니다'
_a=s.index('/*PRACTICE*/')+len('/*PRACTICE*/'); _b=s.index('/*PRACTICE-END*/'); s=s[:_a]+'\n'+PR+'\n'+s[_b:]; open(SRC,'w',encoding='utf-8').write(s)
L=s.split('\n')
block=lambda a,b:'\n'.join(L[a-1:b])
helm=s[s.index('<helmet>')+8:s.index('</helmet>')]
body=s[s.index('</helmet>')+9:s.index('</x-dc>')]
def blk(start,endtag):
    a=s.index(start); b=s.index(endtag,a)
    # handle nested sc-for: find matching close for outer qs
    return a,b
def seg(start,close,nested=0):
    a=s.index(start); i=a
    for _ in range(nested+1): i=s.index(close,i)+len(close)
    return s[a:i]
per=seg('<sc-for list="{{personas}}"','</sc-for>')
goals=seg('<sc-for list="{{cur.cares}}"','</sc-for>')
body=body.replace(per,'<div id="personas" style="display:contents"></div>')
body=body.replace(goals,'<div id="cares" style="display:contents"></div>')
body=body.replace('{{cur.when}}','<span id="when"></span>').replace('https://givercany.github.io/baeuda-speech/home/talk/" target="_blank" rel="noopener"','talk/"')
body=body.replace('href="{{cur.iv}}" target="_blank" rel="noopener"','href="presentation/"').replace('{{cur.ivt}}','발표 불안 안내 보기')
import re as _re; body=_re.sub(r'https://givercany\.github\.io/baeuda-speech/home/(presentation|conversation|kids|lecture|talk|interview)/" target="_blank" rel="noopener"',r'\1/"',body)
body=body.replace('https://givercany.github.io/baeuda-speech/home/interview/" target="_blank" rel="noopener"','interview/"').replace('/_blob/b4decb744a06a15f5c9870fb2658203b','img/interview-guide.mp4').replace('/_blob/b30f151a7d12c2a1313fb3c34c2df869','img/interview-guide-poster.jpg')
body=body.replace('{{cur.askWho}}','<span id="askwho"></span>').replace('{{cur.ask}}','<span id="ask"></span>').replace('{{cur.part}}','<span id="part"></span>')
body=body.replace('{{cur.who}}','<span id="pwho"></span>').replace('{{cur.said}}','<span id="psaid"></span>').replace('{{cur.src}}','<span id="psrc"></span>')
body=body.replace('onClick="{{openPlan}}"','data-try="plan"').replace('onClick="{{openMy}}"','data-try="my"').replace('onClick="{{openBook}}"','data-try="book"').replace(' open="{{yes}}"',' open')
body=body.replace('{{formUrl}}','https://naver.me/Gxr9Xw2q')
body=body.replace('https://givercany.github.io/baeuda-speech/home/lecture/','lecture/')
BLOBMAP={'82c711257f76c84e547e427616c4fca0': 'hero-mc', '6a2756fc25037f2b6799c484ad7227b6': 'suyeong-lecture', '50543cff3cecdfc4442d6a9d5021defe': 'profile', '2b7d328b153886615ba09f7209ad6645': 'kindness-lecture', 'cdb091288c3111e8ffd77fcc50e6399d': 'cs-workshop-1', '4911095adaa75491783dd386a4bcb263': 'cs-workshop-2', 'b8ba1a6fa5e51ee9132199955605f9f3': 'class-studio', '7b0a599faa570b6eb344ebd236518c75': 'class-circle', 'bcd6260ae3be17de19badad807eafb08': 'jeju-sotong', '0e9306f33beed826dc91eb22009791a5': 'jeju-office-workshop', '5a748b1f01823a9131b12252eb7b9173': 'class-pair'}
for k,v in BLOBMAP.items(): body=body.replace('/_blob/'+k,'img/'+v+'.jpg')
body=body.replace('/_blob/6eab908e55553afa33df156cdc658831','img/try-guide.mp4').replace('/_blob/3ab7370f259e3106c84816e326e6e6c7','img/try-guide-poster.jpg')
body=body.replace('/_blob/18dcce13c2915ad4915dbdf40d4b553e','img/app-today.jpg').replace('/_blob/4efd1a60b851d419ec234382e31876b1','img/class-move.mp4').replace('/_blob/c20ac66c315f8e762876246f0695fb6d','img/stage-group.jpg').replace('/_blob/b35a5559aec0a70f6fb6390f87ceefc5','img/stage-talk.jpg').replace('/_blob/b7488b5cdb098fc2fc2e3069557d85bc','img/class-promo.mp4').replace('/_blob/5e58af0d99d678f1936ef19abec5a459','img/class-promo-poster.jpg').replace('/_blob/ebe88f1d8d0caa58e846f8f108eaa70c','img/class-stage.mp4').replace('/_blob/25f354c55510894c8d6dcdfc738cf26a','img/class-stage-poster.jpg').replace('/_blob/121b1cd4751af4e02dc1d19cdc0e5bcd','img/class-move-poster.jpg')
body=body.replace('<img ','<img loading="lazy" ')
body=body.replace('<img loading="lazy" ','<img ',2)  # 첫 화면 사진 2장은 바로 불러오기
assert '{{' not in body and 'sc-' not in body
old=open('home/index.html').read()
head=old[:old.index('<link rel="preconnect"')].replace('<!-- 네이버 폼 주소: 본문의 https://naver.me/ 두 곳을 실제 폼 주소로 바꾸세요 -->\n','')
logic=s[s.index('const P = ['):s.index('    const s = this.state.sel')]
# 체험은 따로 둔 practice.js 를 홈페이지와 상황별 글이 함께 쓴다. 3D 인물(cast.js)은 체험을 열 때만 받는다
open('home/practice.js','w',encoding='utf-8').write(TP+'''
var BAEUDA_BASE=(document.currentScript&&document.currentScript.src||'').replace(/practice\\.js.*$/,'');
function talkOf(p){var L=TALK.T.filter(function(t){return t[0][0]===TALK.G[p][0]}),n=new Date();return L[Math.floor((n-new Date(n.getFullYear(),0,0))/864e5)%L.length][0]}
function openPractice(START){
'''+PF+'\n}\n')
import shutil; shutil.copy('source/home-canvas/cast.js','home/cast.js')
import hashlib; PV_=hashlib.md5(open('home/practice.js','rb').read()+open('home/cast.js','rb').read()).hexdigest()[:8]
script='<script src="practice.js?v='+PV_+'"></script>\n<script>\n'+logic+open('source/home-canvas/home.js',encoding='utf-8').read().strip()+'\n</script>'
# 움직이는 짧은 영상은 화면에 보일 때만 불러와서 튼다 (처음 여는 속도)
body=body.replace(' autoplay muted loop playsinline preload="metadata"',' data-auto muted loop playsinline preload="none"')
out=head+helm.strip()+'\n<style>html{scroll-behavior:smooth}[data-picture-slot]{overflow:hidden}.ptab{cursor:pointer;min-height:56px;padding:10px 14px;border-radius:14px;font-family:inherit;font-size:17px;font-weight:800;background:#FFFFFF;color:#241E1A;border:2px solid #E0D2C0}.ptab.on{background:#A94B27;color:#FFFFFF;border-color:#A94B27}</style>\n</head>\n<body>\n'+body.strip()+'\n'+script+'\n</body>\n</html>\n'
open('home/index.html','w').write(out)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath('tools/build_home.py')))
import seo
_h=seo.apply(open('home/index.html').read()); open('home/index.html','w').write(_h); seo.write_sitemap(); seo.write_robots_llms()
import build_lecture; build_lecture.build()
import build_talk; build_talk.build(PV_)
import build_interview; build_interview.build(PV_)
import build_guide; build_guide.build(PV_)
import seo_dates; seo_dates.apply()
