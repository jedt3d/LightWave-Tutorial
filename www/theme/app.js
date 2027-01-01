(function () {
  const root = document.documentElement, $ = (s) => document.querySelectorAll(s);
  const themeBtn = document.getElementById('theme'), system = matchMedia('(prefers-color-scheme: dark)');
  const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : system.matches);
  const nameTheme = () => { themeBtn.title = isDark() ? 'เปลี่ยนเป็นธีมสว่าง' : 'เปลี่ยนเป็นธีมมืด'; themeBtn.setAttribute('aria-label', themeBtn.title); };
  themeBtn.addEventListener('click', () => { root.dataset.theme = isDark() ? 'light' : 'dark'; nameTheme(); try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {} });
  system.addEventListener('change', nameTheme); nameTheme();
  const bar = document.querySelector('.progress'), heads = [...$('.prose h2[id]')], links = [...$('.toc a')]; let tick = false;
  const onScroll = () => { tick = false; const h = root.scrollHeight - innerHeight; bar.style.transform = `scaleX(${h > 0 && document.body.className === 'chapter' ? scrollY / h : 0})`; let on = -1; heads.forEach((x, i) => { if (x.getBoundingClientRect().top < 140) on = i; }); const id = on >= 0 ? '#' + heads[on].id : ''; links.forEach((a) => a.classList.toggle('on', a.getAttribute('href') === id)); };
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(onScroll); } }, { passive: true }); onScroll();
  /* contents menu */
  const menu = document.querySelector('.menu');
  menu.addEventListener('toggle', () => { const on = menu.open && menu.querySelector('li [aria-current], .menu-gloss[aria-current]'), p = menu.querySelector('.menu-panel'); if (on) p.scrollTop += on.getBoundingClientRect().top - p.getBoundingClientRect().top - p.clientHeight / 2; });
  document.addEventListener('pointerdown', (e) => { if (!menu.contains(e.target)) menu.open = false; });
  menu.addEventListener('focusout', (e) => { if (e.relatedTarget && !menu.contains(e.relatedTarget)) menu.open = false; });
  addEventListener('blur', () => { if (document.activeElement && document.activeElement.tagName === 'IFRAME') menu.open = false; }); /* a click inside a circuit */
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });
  addEventListener('pageshow', (e) => { if (e.persisted) menu.open = false; });
  /* full names: point at, tap or focus an <abbr> */
  const tip = document.createElement('div'); tip.id = 'tip'; tip.setAttribute('role', 'tooltip'); tip.hidden = true; document.body.append(tip); let tipFor = null;
  function hideTip() { if (tipFor) tipFor.removeAttribute('aria-describedby'); tipFor = null; tip.hidden = true; }
  const showTip = (a) => {
    if (tipFor === a) return; hideTip(); tipFor = a;
    tip.replaceChildren(...a.dataset.name.split('\n').map((s, i) => { const p = document.createElement(i ? 'span' : 'b'); p.textContent = s; return p; }));
    tip.hidden = false; a.setAttribute('aria-describedby', 'tip'); const r = a.getBoundingClientRect(), t = tip.getBoundingClientRect(), up = r.bottom + 8 + t.height > innerHeight;
    tip.style.left = Math.max(12, Math.min(innerWidth - t.width - 12, r.left + r.width / 2 - t.width / 2)) + 'px'; tip.style.top = (up ? r.top - t.height - 8 : r.bottom + 8) + 'px';
  };
  $('abbr[title]').forEach((a) => { a.dataset.name = a.title; a.removeAttribute('title'); a.addEventListener('mouseenter', () => showTip(a)); a.addEventListener('mouseleave', () => { if (document.activeElement !== a) hideTip(); }); a.addEventListener('focus', () => showTip(a)); a.addEventListener('blur', hideTip); a.addEventListener('click', () => showTip(a)); });
  document.addEventListener('pointerdown', (e) => { if (!e.target.closest('abbr')) hideTip(); });
  addEventListener('scroll', hideTip, { passive: true }); addEventListener('keydown', (e) => { if (e.key === 'Escape') hideTip(); });
  /* a link to a collapsed answer opens it */
  const open = () => { const id = decodeURIComponent(location.hash.slice(1)), t = id && document.getElementById(id); if (t && t.tagName === 'DETAILS') { t.open = true; t.scrollIntoView(); } };
  addEventListener('hashchange', open); open(); document.addEventListener('click', (e) => { const a = e.target.closest('a[href^="#"]'); if (a && a.getAttribute('href') === location.hash) open(); });
  $('.print-lab').forEach((b) => b.addEventListener('click', () => { const l = b.closest('.lab'); l.classList.add('printing'); document.body.classList.add('lab-print'); print(); l.classList.remove('printing'); document.body.classList.remove('lab-print'); }));
  /* lab answers: a field with data-want turns green or red when the reader leaves it, and the lab counts them */
  $('.lab').forEach((l) => {
    const q = [...l.querySelectorAll('[data-want]')]; if (!q.length) return;
    const say = document.createElement('p'); say.className = 'lab-score'; say.setAttribute('role', 'status'); l.querySelector('.answer').before(say);
    const count = () => { const ok = q.filter((i) => i.classList.contains('ok')).length, no = q.filter((i) => i.classList.contains('no')).length; say.textContent = ok + no ? `ตรวจแล้ว ถูก ${ok} จาก ${q.length} ช่อง${no ? ` ยังไม่ตรง ${no} ช่อง ลองอ่านมิเตอร์และหน่วยอีกครั้ง` : ok === q.length ? ' ครบทุกช่อง เปิดเฉลยดูเหตุผลได้เลย' : ''}` : `ตารางตรวจคำตอบให้เมื่อกรอกแล้วกด Tab หรือคลิกที่อื่น (${q.length} ช่อง)`; };
    q.forEach((i) => i.addEventListener('change', () => { const v = parseFloat(i.value.replace(',', '.')), w = +i.dataset.want, ok = Math.abs(v - w) <= Math.max(0.05, w * 0.015); i.classList.toggle('ok', ok); i.classList.toggle('no', !ok && i.value.trim() !== ''); i.setAttribute('aria-invalid', !ok && i.value.trim() !== ''); count(); }));
    count();
  });
  /* live protoboards: loaded when scrolled near and drawn at 800 x 505, scaled to the column */
  const load = (v) => {
    if (v.querySelector('iframe')) return;
    const f = document.createElement('iframe'); f.title = 'protoboard ให้ลองต่อ'; f.src = v.dataset.src; v.replaceChildren(f);
    const fit = () => { const big = v.classList.contains('big'), k = v.clientWidth / 800; f.style.transform = big ? 'none' : `scale(${k})`; v.style.height = big ? '' : Math.round(505 * k) + 'px'; };
    fit(); new ResizeObserver(fit).observe(v); v.addEventListener('board-fit', fit);
  };
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { io.unobserve(e.target); load(e.target); } }), { rootMargin: '400px' });
  /* "big" fills the browser window. The frame stays where it is in the document, because moving it would restart the circuit. */
  let bigView = null;
  const small = document.createElement('button'); small.type = 'button'; small.className = 'board-small'; small.textContent = 'ย่อกลับ (Esc)'; small.hidden = true; document.body.append(small);
  const setBig = (v) => {
    const old = bigView; if (old === v) return; bigView = v;
    if (old) old.classList.remove('big'); if (v) { load(v); v.classList.add('big'); }
    root.classList.toggle('has-big', !!v); small.hidden = !v;
    for (const x of [old, v]) if (x) { x.dispatchEvent(new Event('board-fit')); const w = x.querySelector('iframe').contentWindow, say = () => w.postMessage(x === bigView ? 'board-big' : 'board-small', '*'); say(); x.querySelector('iframe').addEventListener('load', say, { once: true }); }
    if (v) small.focus(); else if (old) old.closest('.board').querySelector('.board-big').focus({ preventScroll: true });
  };
  small.addEventListener('click', () => setBig(null));
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && bigView) setBig(null); });
  addEventListener('message', (e) => { if (e.data === 'board-small' && bigView && e.source === bigView.querySelector('iframe').contentWindow) setBig(null); });
  $('.board-view').forEach((v) => {
    io.observe(v); v.querySelector('button').addEventListener('click', () => load(v));
    v.closest('.board').querySelector('.board-big').addEventListener('click', () => setBig(v));
    v.addEventListener('click', () => { if (innerWidth <= 700) setBig(v); }); /* on a phone the small frame ignores touch, so the page scrolls */
  });
  let was = []; addEventListener('beforeprint', () => { was = [...$('details:not([open])')]; was.forEach((d) => { d.open = true; }); }); addEventListener('afterprint', () => was.forEach((d) => { d.open = false; }));
  const q = document.getElementById('gq'); if (q) q.addEventListener('input', () => { const s = q.value.trim().toLowerCase(); $('.gloss dl').forEach((d) => { d.hidden = !d.textContent.toLowerCase().includes(s); }); });
})();
