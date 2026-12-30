/* 홈페이지 고민 카드 · 체험 열기 · 짧은 영상 (고민 글은 Main.dc.html 의 P, PV 에서 가져옵니다) */
let sel = 0;
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const byId = (i) => document.getElementById(i);
function drawPersonas() {
  const v = PV[sel];
  byId('personas').innerHTML = P.map((p, i) => '<button type="button" data-i="' + i + '" aria-pressed="' + (i === sel) + '" class="ptab' + (i === sel ? ' on' : '') + '">' + esc(p.tag) + '</button>').join('');
  byId('cares').innerHTML = P[sel].cares.map((c) => '<button type="button" class="care" data-try="c:' + c[0] + '">' + esc(c[1]) + '</button>').join('');
  [['pwho', v.who], ['psaid', v.said], ['psrc', v.src]].forEach((x) => { byId(x[0]).textContent = x[1]; });
  byId('ivlink').href = v.iv.split('/home/')[1]; byId('ivlink').textContent = v.ivt;
}
/* 하던 계획: 첫 화면 버튼과 신청 칸에 이어 준다 */
function myPlan() { try { const p = JSON.parse(localStorage.getItem('baeuda-plan') || 'null'), c = p && P.flatMap((x) => x.cares).find((x) => x[0] === p.w); return c && p.o && p.s ? { ...p, name: c[1], at: ['몸', '마음', '말'][p.o[0]] } : null; } catch (e) { return null; } }
function drawPlan(copied) {
  const p = myPlan(), b = byId('myplan'); byId('herogo').textContent = p && p.n > 0 && p.n < 7 ? '내 7일 계획 이어 하기' : '2분 만에 막히는 곳 찾기';
  b.style.display = p ? '' : 'none'; if (!p) return;
  b.innerHTML = '<b>' + (copied === true ? '내 고민을 복사했습니다' : '내 고민') + '</b><p>' + esc(p.name) + '<br>먼저 막히는 곳은 ' + p.at + '입니다.</p><p>신청서에 붙여 넣으면 상담이 빨라집니다.</p><button type="button" class="tofind">' + (copied === true ? '다시 복사하기' : '복사하기') + '</button>';
  b.querySelector('button').addEventListener('click', () => { const t = '[배우다스피치 · 내 고민]\n고민 · ' + p.name + '\n먼저 막히는 곳 · ' + p.at + '\n어려움 · 처음 ' + p.s + ', 지금 ' + p.l + ' (5가 가장 어려움)\n연습한 날 · ' + p.n + '일' + (p.k && p.k.length ? '\n알게 된 것 · ' + p.k.map((z) => z[1]).join(', ') : ''), ok = () => drawPlan(true), old = () => { const a = document.createElement('textarea'); a.value = t; a.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(a); a.select(); try { if (document.execCommand('copy')) ok(); } catch (e) {} a.remove(); }; try { navigator.clipboard.writeText(t).then(ok, old); } catch (e) { old(); } });
}
/* 전에 써 둔 대답이 있는 고객에게만 보인다 */
function drawBook() { let n = 0; try { n = Object.values(JSON.parse(localStorage.getItem('baeuda-mine') || '{}')).filter((m) => m.join('')).length; } catch (e) {} byId('mybook').style.display = n ? '' : 'none'; }
drawBook(); window.addEventListener('focus', drawBook); document.addEventListener('click', () => setTimeout(() => { drawBook(); if (!document.getElementById('try')) { const p = myPlan(); byId('herogo').textContent = p && p.n > 0 && p.n < 7 ? '내 7일 계획 이어 하기' : '2분 만에 막히는 곳 찾기'; } }, 50)); window.addEventListener('baeuda-plan', () => drawPlan(true));
byId('personas').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; sel = +b.dataset.i; drawPersonas(); byId('personas').children[sel].focus({ preventScroll: true }); });
document.addEventListener('click', (e) => { const b = e.target.closest('[data-try]'); if (b) openPractice(b.dataset.try); });
/* 주소로 온 고객: ?p= 계획 이어 하기, ?c= 고민, ?t= 상황 */
(function () { let u = null; try { u = new URLSearchParams(location.search); } catch (e) { return; } const p = u.get('p'), c = u.get('c'), q = u.get('t'); if (p) { openPractice('p:' + p); return; } if (c) { sel = Math.max(0, 'wtki'.indexOf(c[0])); openPractice('c:' + c); return; } if (q === 'my' || q === 'book') { openPractice(q); return; } if (!q || !TALK.T.some((x) => x[0] === q)) return; sel = TALK.G.findIndex((g) => g[0] === q[0]); openPractice(q); })();
drawPersonas(); drawPlan();
/* 첫 화면에서는 아래 신청 줄을 숨기고, 내려가면 보여 준다 */
(function () {
  const bar = document.querySelector('.mbar'), hero = document.querySelector('.herotry');
  if (!bar || !hero || !('IntersectionObserver' in window)) return;
  new IntersectionObserver((e) => { const x = e[e.length - 1]; bar.classList.toggle('off', x.isIntersecting || x.boundingClientRect.top > 0); }).observe(hero);
})();
(function () {
  const vs = [].slice.call(document.querySelectorAll('video[data-auto]'));
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  const io = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { const p = x.target.play(); if (p) p.catch(() => {}); } else x.target.pause(); }), { rootMargin: '100px 0px' });
  vs.forEach((v) => io.observe(v));
})();
