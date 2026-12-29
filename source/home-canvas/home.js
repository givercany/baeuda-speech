/* 홈페이지 고민 카드 · 체험 열기 · 짧은 영상 (고민 글은 Main.dc.html 의 P, PV 에서 가져옵니다) */
let sel = 0;
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const byId = (i) => document.getElementById(i);
const check = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#A94B27" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex:none;margin-top:4px"><path d="M5 12l5 5L20 7"></path></svg>';
function drawPersonas() {
  const c = P[sel], v = PV[sel], t = TALK.T.find((x) => x[0] === talkOf(sel));
  byId('personas').innerHTML = P.map((p, i) => '<button type="button" data-i="' + i + '" aria-pressed="' + (i === sel) + '" style="text-align:left;cursor:pointer;min-height:120px;padding:24px;border-radius:18px;font-family:inherit;background:#FFFFFF;border:2px solid ' + (i === sel ? '#A94B27' : '#E0D2C0') + '"><div style="font-size:15px;font-weight:700;color:#A94B27;margin-bottom:10px">' + esc(p.tag) + '</div><div style="font-size:17px;font-weight:700;line-height:1.55;color:#241E1A">' + esc(p.title) + '</div></button>').join('');
  [['when', t[2]], ['askwho', t[3]], ['ask', t[4]], ['part', TALK.P[t[1]].join(' → ')], ['pwho', v.who], ['psaid', v.said], ['psrc', v.src]].forEach((x) => { byId(x[0]).textContent = x[1]; });
  byId('ivlink').href = v.iv.split('/home/')[1]; byId('ivlink').textContent = v.ivt;
  byId('goals').innerHTML = c.goals.map((g) => '<div style="display:flex;gap:12px;align-items:flex-start;margin-bottom:8px">' + check + '<span>' + esc(g) + '</span></div>').join('');
}
/* 전에 써 둔 대답이 있는 고객에게만 보인다 */
function drawBook() { let n = 0; try { n = Object.values(JSON.parse(localStorage.getItem('baeuda-mine') || '{}')).filter((m) => m.join('')).length; } catch (e) {} byId('mybook').style.display = n ? '' : 'none'; }
drawBook(); window.addEventListener('focus', drawBook); document.addEventListener('click', () => setTimeout(drawBook, 50));
byId('personas').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; sel = +b.dataset.i; drawPersonas(); byId('personas').children[sel].focus({ preventScroll: true }); });
document.addEventListener('click', (e) => { const b = e.target.closest('[data-try]'); if (b) openPractice(b.dataset.try === 'cur' ? talkOf(sel) : /^(my|book)$/.test(b.dataset.try) ? b.dataset.try : -1); });
/* 영상이나 글에서 온 고객: 주소 끝의 ?t=w3 을 보고 같은 질문으로 바로 시작 */
(function () { let q = null; try { q = new URLSearchParams(location.search).get('t'); } catch (e) {} if (q === 'my' || q === 'book') { openPractice(q); return; } if (!q || !TALK.T.some((x) => x[0] === q)) return; sel = TALK.G.findIndex((g) => g[0] === q[0]); openPractice(q); })();
drawPersonas();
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
