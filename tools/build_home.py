s=open('source/home-canvas/Main.dc.html').read(); L=s.split('\n')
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
qs=seg('<sc-for list="{{qs}}"','</sc-for>',1)
res=seg('<sc-if value="{{done}}"','</sc-if>')
nd=seg('<sc-if value="{{notDone}}"','</sc-if>')
per=seg('<sc-for list="{{personas}}"','</sc-for>')
goals=seg('<sc-for list="{{cur.goals}}"','</sc-for>')
body=body.replace(qs,'<div id="qs" style="display:contents"></div>')
body=body.replace(res,'<div id="res" hidden>'+res.split('\n',1)[1].rsplit('\n',1)[0].replace('{{res.title}}','<span id="resTitle"></span>').replace('{{res.desc}}','<span id="resDesc"></span>')+'</div>')
body=body.replace(nd,'<p id="left" style="font-size:15px;color:#6E6056;margin:20px 0 0"></p>')
body=body.replace(per,'<div id="personas" style="display:contents"></div>')
body=body.replace(goals,'<div id="goals"></div>')
body=body.replace('"{{cur.feel}}"','"<span id="feel"></span>"').replace('{{cur.first}}','<span id="first"></span>')
body=body.replace('{{cur.who}}','<span id="pwho"></span>').replace('{{cur.said}}','<span id="psaid"></span>').replace('{{cur.src}}','<span id="psrc"></span>')
body=body.replace('onClick="{{copyRes}}"','id="copyBtn"').replace('{{copyLabel}}','결과 복사하기')
body=body.replace('{{formUrl}}','https://naver.me/Gxr9Xw2q')
body=body.replace('https://givercany.github.io/baeuda-speech/home/lecture/','lecture/')
BLOBMAP={'82c711257f76c84e547e427616c4fca0': 'hero-mc', '6a2756fc25037f2b6799c484ad7227b6': 'suseong-lecture', '50543cff3cecdfc4442d6a9d5021defe': 'profile', '2b7d328b153886615ba09f7209ad6645': 'kindness-lecture', 'cdb091288c3111e8ffd77fcc50e6399d': 'cs-workshop-1', '4911095adaa75491783dd386a4bcb263': 'cs-workshop-2', 'b8ba1a6fa5e51ee9132199955605f9f3': 'class-studio', '7b0a599faa570b6eb344ebd236518c75': 'class-circle', 'bcd6260ae3be17de19badad807eafb08': 'jeju-sotong', '0e9306f33beed826dc91eb22009791a5': 'jeju-office-workshop', '5a748b1f01823a9131b12252eb7b9173': 'class-pair'}
for k,v in BLOBMAP.items(): body=body.replace('/_blob/'+k,'img/'+v+'.jpg')
body=body.replace('/_blob/18dcce13c2915ad4915dbdf40d4b553e','img/app-today.jpg').replace('/_blob/4efd1a60b851d419ec234382e31876b1','img/class-move.mp4').replace('/_blob/c20ac66c315f8e762876246f0695fb6d','img/stage-group.jpg').replace('/_blob/b35a5559aec0a70f6fb6390f87ceefc5','img/stage-talk.jpg').replace('/_blob/b7488b5cdb098fc2fc2e3069557d85bc','img/class-promo.mp4').replace('/_blob/5e58af0d99d678f1936ef19abec5a459','img/class-promo-poster.jpg').replace('/_blob/ebe88f1d8d0caa58e846f8f108eaa70c','img/class-stage.mp4').replace('/_blob/25f354c55510894c8d6dcdfc738cf26a','img/class-stage-poster.jpg').replace('/_blob/121b1cd4751af4e02dc1d19cdc0e5bcd','img/class-move-poster.jpg')
body=body.replace('<img ','<img loading="lazy" ')
body=body.replace('<img loading="lazy" ','<img ',2)  # 첫 화면 사진 2장은 바로 불러오기
assert '{{' not in body and 'sc-' not in body
old=open('home/index.html').read()
head=old[:old.index('<link rel="preconnect"')].replace('<!-- 네이버 폼 주소: 본문의 https://naver.me/ 두 곳을 실제 폼 주소로 바꾸세요 -->\n','')
script=old[old.index('<script>'):old.rindex('</script>')+9]
if 'copyBtn' not in script: script=script.replace('drawPersonas(); drawQs();',"drawPersonas(); drawQs();\ndocument.getElementById('copyBtn').addEventListener('click', (e) => { const t = '[1분 고민 확인] ' + document.getElementById('resTitle').textContent + ' — ' + document.getElementById('resDesc').textContent; navigator.clipboard.writeText(t).then(() => { e.target.textContent = '복사됐어요'; }).catch(() => {}); });")
out=head+helm.strip()+'\n<style>html{scroll-behavior:smooth}[data-picture-slot]{overflow:hidden}</style>\n</head>\n<body>\n'+body.strip()+'\n'+script+'\n</body>\n</html>\n'
open('home/index.html','w').write(out)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath('tools/build_home.py')))
import seo
_h=seo.apply(open('home/index.html').read()); open('home/index.html','w').write(_h); seo.write_sitemap(); seo.write_robots_llms()
import build_lecture; build_lecture.build()
