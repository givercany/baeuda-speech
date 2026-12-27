"""문의 글 만들기: 고르고 적으면 문의 글이 저절로 써지고, 신청 버튼을 누를 때 복사된다. 출강과 면접 페이지가 함께 쓴다.
고객이 고른 내용은 어디로도 보내지 않는다. 자바스크립트가 꺼져 있으면 목록과 신청 버튼만 보인다."""
import html
CSS = '''
.inq{background:#FFFFFF;color:var(--ink);border-radius:20px;padding:26px 24px;margin:0 0 20px}.inq .qf{margin:0 0 22px;border:0;padding:0;min-width:0}.inq legend,.inq label.ql{display:block;font-weight:800;font-size:18px;margin:0 0 10px;padding:0}
.inq .qc{display:flex;flex-wrap:wrap;gap:8px}.inq .qc label{position:relative;cursor:pointer}.inq .qc input{position:absolute;opacity:0;width:100%;height:100%;margin:0;cursor:pointer}.inq .qc span{display:flex;align-items:center;min-height:48px;padding:0 16px;border:2px solid #E0D2C0;border-radius:12px;background:#FFFFFF;font-weight:700;line-height:1.4}.inq .qc input:checked+span{border-color:var(--point);background:#FBF0E8;color:#8E3F22}.inq .qc input:focus-visible+span{outline:3px solid var(--point);outline-offset:2px}
.inq input.qt{width:100%;box-sizing:border-box;min-height:54px;padding:0 16px;border:2px solid #CDBBA6;border-radius:12px;background:#FFFFFF;color:var(--ink);font:inherit;font-size:17px}.inq input.qt:focus{outline:none;border-color:var(--point);box-shadow:0 0 0 4px rgba(169,75,39,.16)}
.inq .qo{background:#F3ECE1;border-radius:14px;padding:16px 18px;white-space:pre-line;font-weight:500;line-height:1.7}.inq .qo b{display:block;font-size:15px;color:var(--sub)}.inqn{margin:14px 0 0;font-weight:700}.inq[hidden]{display:none}
'''


def build(head, fields, form, button):
    """fields: (이름, 'one'|'many'|'text', 고를 것 또는 보기 글)"""
    e = html.escape; out = []
    for n, (name, kind, v) in enumerate(fields):
        if kind == 'text':
            out.append(f'<div class="qf"><label class="ql" for="qi{n}">{n + 1}. {e(name)}</label><input id="qi{n}" class="qt" type="text" maxlength="80" data-n="{e(name)}" placeholder="{e(v)}" autocomplete="off"></div>')
        else:
            t = 'radio' if kind == 'one' else 'checkbox'
            out.append(f'<fieldset class="qf" data-n="{e(name)}"><legend>{n + 1}. {e(name)}</legend><div class="qc">' + ''.join(f'<label><input type="{t}" name="qi{n}" value="{e(o)}"><span>{e(o)}</span></label>' for o in v) + '</div></fieldset>')
    return f'''<div class="inq" id="inq" hidden>{"".join(out)}<div class="qo" id="qo" role="status"><b>이렇게 써집니다</b><span></span></div></div>
<a href="{form}" target="_blank" rel="noopener" class="btn btn-main" id="qgo">{e(button)}</a>
<p class="inqn" id="qn" role="status"></p>
<script>(function(){{var q=document.getElementById('inq'),o=document.querySelector('#qo span'),go=document.getElementById('qgo'),n=document.getElementById('qn'),H={head!r};q.hidden=false;[].forEach.call(document.querySelectorAll('[data-inq-list]'),function(x){{x.hidden=true}});
function text(){{var L=[];[].forEach.call(q.querySelectorAll('[data-n]'),function(f){{var v=f.tagName==='INPUT'?f.value.trim():[].map.call(f.querySelectorAll('input:checked'),function(c){{return c.value}}).join(', ');if(v)L.push(f.dataset.n+' · '+v)}});return L}}
function draw(){{var L=text();o.textContent=L.length?H+'\\n'+L.join('\\n'):'위에서 고르면 여기에 문의 글이 만들어집니다.';n.textContent=L.length?'버튼을 누르면 이 글이 복사되고 신청서가 열립니다. 신청서에 붙여 넣어 주세요.':''}}
q.addEventListener('input',draw);q.addEventListener('change',draw);draw();
go.addEventListener('click',function(){{var L=text();if(!L.length)return;var t=H+'\\n'+L.join('\\n'),old=function(){{var a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();try{{document.execCommand('copy')}}catch(e){{}}a.remove()}};try{{navigator.clipboard.writeText(t).catch(old)}}catch(e){{old()}}n.textContent='문의 글을 복사했습니다. 신청서에 붙여 넣어 주세요.'}})}})();</script>'''
