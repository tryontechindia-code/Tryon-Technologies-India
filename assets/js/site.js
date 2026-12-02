/* Tryon Technologies: site behaviour. Plain JavaScript, no build step. */
(() => {
  'use strict';
  const C = window.TRYON_CONFIG || {};
  const CAT = window.TRYON_CATALOG || {products: [], services: []};
  const I = window.TryonI18n, t = (s, v) => I.t(s, v);
  const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const store = {get(k, d) {try {return JSON.parse(localStorage.getItem(k)) ?? d} catch (e) {return d}}, set(k, v) {try {localStorage.setItem(k, JSON.stringify(v))} catch (e) {}}};
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const email = C.email || 'tryontechindia@gmail.com';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  let toastT;
  function toast(msg) {const el = $('#toast'); if (!el) return; el.textContent = msg; el.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => el.classList.remove('on'), 3200);}
  document.addEventListener('tryon:toast', e => toast(e.detail));
  const mailto = (subject, body) => 'mailto:' + email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);

  /* ---------- theme ---------- */
  const root = document.documentElement;
  const themeBtn = $('#themeBtn');
  const curTheme = () => root.dataset.theme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  function paintTheme() {if (themeBtn) {themeBtn.textContent = curTheme() === 'dark' ? '☼' : '☾'; themeBtn.setAttribute('aria-label', curTheme() === 'dark' ? t('Switch to light mode') : t('Switch to dark mode'));}}
  themeBtn?.addEventListener('click', () => {const n = curTheme() === 'dark' ? 'light' : 'dark'; root.dataset.theme = n; try {localStorage.setItem('tryon-theme', n)} catch (e) {} paintTheme();});

  /* ---------- navigation ---------- */
  const nav = $('#nav'), scrim = $('#navScrim'), burger = $('#burger'), navClose = $('#navClose');
  function setNav(open) {nav.classList.toggle('open', open); scrim.classList.toggle('on', open); burger.setAttribute('aria-expanded', String(open)); document.body.style.overflow = open ? 'hidden' : '';}
  burger?.addEventListener('click', () => setNav(!nav.classList.contains('open')));
  scrim?.addEventListener('click', () => setNav(false));
  navClose?.addEventListener('click', () => setNav(false));
  $$('.dd > button').forEach(b => b.addEventListener('click', e => {e.stopPropagation(); const d = b.parentElement, o = !d.classList.contains('open'); $$('.dd').forEach(x => x.classList.remove('open')); d.classList.toggle('open', o); b.setAttribute('aria-expanded', String(o));}));
  document.addEventListener('click', e => {if (!e.target.closest('.dd')) $$('.dd').forEach(x => x.classList.remove('open')); if (!e.target.closest('.lang')) $('.lang')?.classList.remove('open');});
  document.addEventListener('keydown', e => {if (e.key === 'Escape') {setNav(false); $$('.dd,.lang').forEach(x => x.classList.remove('open')); closeDrawer(); $('#assist')?.classList.remove('open');}});

  /* ---------- language menu ---------- */
  function buildLang() {
    const list = $('#langList'); if (!list) return;
    const cur = I.current(), g = (document.cookie.match(/googtrans=\/en\/([^;]+)/) || [])[1];
    list.innerHTML = Object.keys(I.NATIVE).map(c => `<button role="menuitemradio" data-lang="${c}" aria-checked="${!g && c === cur}" data-no-i18n><span>${I.NATIVE[c]}</span><span>${!g && c === cur ? '✓' : ''}</span></button>`).join('') +
      `<hr><small>${esc(t('More languages (automatic translation by Google)'))}</small>` +
      Object.keys(I.AUTO).map(c => `<button role="menuitemradio" data-lang="${c}" aria-checked="${g === c}" data-no-i18n><span>${I.AUTO[c]}</span><span>${g === c ? '✓' : ''}</span></button>`).join('');
    $('#langLabel').textContent = g ? I.AUTO[g] : I.NATIVE[cur];
    $$('button', list).forEach(b => b.addEventListener('click', () => {$('.lang').classList.remove('open'); I.set(b.dataset.lang, true);}));
    const note = $('#langNote');
    if (note) note.classList.toggle('on', !g && cur !== 'en');
  }
  $('#langBtn')?.addEventListener('click', e => {e.stopPropagation(); $('.lang').classList.toggle('open');});
  $('#langGoogle')?.addEventListener('click', () => I.googleTo(I.current()));
  document.addEventListener('tryon:lang', () => {buildLang(); paintTheme(); rerender();});

  /* ---------- scroll effects, reveal, counters ---------- */
  const prog = $('#progress'), topBtn = $('#toTop');
  addEventListener('scroll', () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    if (prog) prog.style.width = (h > 0 ? scrollY / h * 100 : 0) + '%';
    topBtn?.classList.toggle('on', scrollY > 700);
  }, {passive: true});
  topBtn?.addEventListener('click', () => scrollTo({top: 0, behavior: reduce ? 'auto' : 'smooth'}));
  const revealAll = () => $$('.reveal').forEach(e => e.classList.add('in'));
  if (!('IntersectionObserver' in window) || reduce) revealAll();
  else {
    const io = new IntersectionObserver(es => es.forEach(en => {if (en.isIntersecting) {en.target.classList.add('in'); io.unobserve(en.target);}}), {threshold: .08, rootMargin: '0px 0px -30px'});
    $$('.reveal').forEach(e => io.observe(e));
    addEventListener('beforeprint', revealAll);
  }
  function count(el) {
    const to = +el.dataset.count, d = 1400, t0 = performance.now();
    if (reduce) {el.textContent = to; return;}
    (function f(n) {const p = Math.min(1, (n - t0) / d); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(f);})(t0);
  }
  if ('IntersectionObserver' in window) {
    const co = new IntersectionObserver(es => es.forEach(en => {if (en.isIntersecting) {count(en.target); co.unobserve(en.target);}}), {threshold: .6});
    $$('[data-count]').forEach(e => co.observe(e));
  } else $$('[data-count]').forEach(e => e.textContent = e.dataset.count);

  /* ---------- hero network canvas ---------- */
  (function hero() {
    const cv = $('#net'); if (!cv) return;
    const g = cv.getContext('2d'); let w, h, pts = [], run = true, dpr = Math.min(devicePixelRatio || 1, 2);
    function size() {const r = cv.getBoundingClientRect(); w = r.width; h = r.height; cv.width = w * dpr; cv.height = h * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.round(Math.min(70, Math.max(26, w * h / 17000))); pts = Array.from({length: n}, () => ({x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35, r: 1.2 + Math.random() * 1.8}));}
    function draw() {
      g.clearRect(0, 0, w, h);
      for (let i = 0; i < pts.length; i++) {
        const p = pts[i]; if (!reduce) {p.x += p.vx; p.y += p.vy; if (p.x < 0 || p.x > w) p.vx *= -1; if (p.y < 0 || p.y > h) p.vy *= -1;}
        for (let j = i + 1; j < pts.length; j++) {const q = pts[j], d = Math.hypot(p.x - q.x, p.y - q.y); if (d < 140) {g.strokeStyle = 'rgba(80,190,255,' + (.28 * (1 - d / 140)) + ')'; g.lineWidth = 1; g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(q.x, q.y); g.stroke();}}
        g.fillStyle = 'rgba(120,210,255,.85)'; g.beginPath(); g.arc(p.x, p.y, p.r, 0, 6.3); g.fill();
      }
      if (run && !reduce) requestAnimationFrame(draw);
    }
    size(); draw(); addEventListener('resize', () => {size(); if (reduce) draw();});
    if ('IntersectionObserver' in window) new IntersectionObserver(es => {const v = es[0].isIntersecting; if (v && !run) {run = true; draw();} run = v;}).observe(cv);
  })();

  /* ---------- enquiry basket ---------- */
  let basket = store.get('tryon-basket', []);
  const drawer = $('#drawer'), dscrim = $('#drawerScrim');
  const prodBy = s => CAT.products.find(p => p.slug === s);
  const saveBasket = () => {store.set('tryon-basket', basket); paintBasket();};
  function paintBasket() {
    const n = basket.reduce((a, b) => a + b.qty, 0), b = $('#basketCount'); if (b) {b.textContent = n || ''; b.dataset.n = n;}
    $$('[data-add]').forEach(btn => {const on = basket.some(x => x.slug === btn.dataset.add); btn.textContent = on ? t('Added ✓ (view basket)') : t('Add to enquiry basket'); btn.classList.toggle('primary', !on);});
    const body = $('#drawerBody'); if (!body) return;
    if (!basket.length) {body.innerHTML = `<div class="empty">${esc(t('Your enquiry basket is empty. Add products from the catalogue and send one combined enquiry.'))}</div>`; $('#sendBasket').disabled = true; $('#waBasket').hidden = true; return;}
    $('#sendBasket').disabled = false; $('#waBasket').hidden = !C.whatsapp;
    body.innerHTML = basket.map(x => {const p = prodBy(x.slug); if (!p) return ''; return `<div class="line-item"><img src="assets/img/${p.img}" alt="" loading="lazy"><div><b data-no-i18n>${esc(p.name)}</b><small data-no-i18n>${esc(p.code)}</small></div><div class="qty"><button data-q="-1" data-s="${x.slug}" aria-label="${esc(t('Decrease'))}">−</button><span>${x.qty}</span><button data-q="1" data-s="${x.slug}" aria-label="${esc(t('Increase'))}">+</button></div></div>`}).join('');
    $$('[data-q]', body).forEach(b => b.addEventListener('click', () => {const it = basket.find(x => x.slug === b.dataset.s); it.qty += +b.dataset.q; if (it.qty < 1) basket = basket.filter(x => x !== it); saveBasket();}));
  }
  function openDrawer() {drawer.classList.add('open'); dscrim.classList.add('on'); drawer.setAttribute('aria-hidden', 'false'); paintBasket();}
  function closeDrawer() {drawer?.classList.remove('open'); dscrim?.classList.remove('on'); drawer?.setAttribute('aria-hidden', 'true');}
  const basketText = () => basket.map(x => {const p = prodBy(x.slug); return p ? `- ${p.name} (${p.code}) x ${x.qty}` : ''}).filter(Boolean).join('\n');
  $('#basketBtn')?.addEventListener('click', openDrawer);
  $('#drawerClose')?.addEventListener('click', closeDrawer);
  dscrim?.addEventListener('click', closeDrawer);
  $('#clearBasket')?.addEventListener('click', () => {basket = []; saveBasket();});
  $('#sendBasket')?.addEventListener('click', () => {location.href = mailto('Product enquiry (' + basket.length + ' items)', 'Hello Tryon Technologies,\n\nI would like specifications and a quotation for:\n' + basketText() + '\n\nName:\nCompany:\nPhone:\nSite location / project type:\n');});
  $('#waBasket')?.addEventListener('click', () => {window.open('https://wa.me/' + C.whatsapp + '?text=' + encodeURIComponent('Hello Tryon Technologies, I would like specifications and a quotation for:\n' + basketText()), '_blank', 'noopener');});
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-add]'); if (!b) return;
    e.preventDefault(); const s = b.dataset.add, it = basket.find(x => x.slug === s);
    if (it) {openDrawer(); return;} basket.push({slug: s, qty: 1}); saveBasket(); toast(t('Added to your enquiry basket.'));
  });

  /* ---------- catalogue ---------- */
  (function catalogue() {
    const grid = $('#pGrid'); if (!grid) return;
    const q = $('#pSearch'), cnt = $('#pCount'), sort = $('#pSort'); let cat = 'all';
    const params = new URLSearchParams(location.search); if (params.get('cat')) cat = params.get('cat'); if (params.get('q')) q.value = params.get('q');
    const labels = {all: 'All products', cctv: 'CCTV', network: 'Networking', access: 'Access control', ids: 'IDS', fire: 'Fire safety'};
    $('#pFilters').innerHTML = Object.keys(labels).map(k => `<button class="filter" data-f="${k}" aria-pressed="${k === cat}" type="button">${labels[k]}</button>`).join('');
    $$('[data-f]').forEach(b => b.addEventListener('click', () => {cat = b.dataset.f; $$('[data-f]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); render();}));
    function render() {
      const term = q.value.trim().toLowerCase();
      let list = CAT.products.filter(p => (cat === 'all' || p.category === cat) && (!term || (p.name + ' ' + p.code + ' ' + p.desc + ' ' + p.category + ' ' + p.bullets.join(' ')).toLowerCase().includes(term)));
      if (sort.value === 'az') list = list.slice().sort((a, b) => a.name.localeCompare(b.name));
      grid.innerHTML = list.map(p => `<article class="p-card reveal in"><a href="${p.slug}.html" aria-label="${esc(p.name)}"><img src="assets/img/${p.img}" alt="${esc(p.alt)}" loading="lazy" width="640" height="400"></a><div class="p-body"><span class="p-code" data-no-i18n>${esc(p.code)}</span><h3 data-no-i18n>${esc(p.name)}</h3><p>${esc(p.desc)}</p><ul>${p.bullets.map(b => '<li>' + esc(b) + '</li>').join('')}</ul><div class="p-actions"><a class="btn outline small" href="${p.slug}.html">${esc(t('View details'))}</a><button class="btn primary small" data-add="${p.slug}" type="button"></button></div></div></article>`).join('') || `<div class="empty" style="grid-column:1/-1">${esc(t('No products match your search. Try another keyword or category.'))}</div>`;
      cnt.textContent = list.length === CAT.products.length ? t('Showing all {n} catalogue products', {n: list.length}) : t('Showing {n} of {m} products', {n: list.length, m: CAT.products.length});
      I.apply(grid); paintBasket();
    }
    q.addEventListener('input', render); sort.addEventListener('change', render); window.__renderCatalogue = render; render();
  })();

  /* ---------- solution finder ---------- */
  (function finder() {
    const box = $('#finder'); if (!box) return;
    const needs = {
      cctv: {l: 'Video surveillance (CCTV)', s: ['cctv'], p: ['visiondome-360', 'visionguard-bullet', 'recordvault-nvr', 'powerlink-poe-switch'], tip: 'Start with a site survey: camera positions, lighting, storage days and network readiness decide the design.'},
      network: {l: 'Network and Wi-Fi', s: ['network', 'support'], p: ['powerlink-poe-switch', 'airbridge-wifi-router', 'airmesh-wireless-access-point', 'rackcore-network-cabinet'], tip: 'Map the rooms, device count and cable routes first. A clean rack and a PoE budget avoid most later problems.'},
      access: {l: 'Access control and attendance', s: ['security'], p: ['accesskey-bio-terminal', 'entryguard-magnetic-contact'], tip: 'List the doors, who may enter where and whether you need attendance records. Fire exit rules must be checked.'},
      fire: {l: 'Fire alarm and intrusion detection', s: ['security'], p: ['safealert-fire-panel', 'smokewatch-detector', 'alertpoint-manual-call-point', 'securezone-ids-panel', 'motionsense-pir-detector'], tip: 'Zones, premises layout and local fire-safety requirements drive the design, so a site assessment comes first.'},
      software: {l: 'Website, software or AI', s: ['software', 'ai', 'consulting'], p: [], tip: 'Describe the process you want to improve and who will use it. A short scope document saves time and cost.'},
      it: {l: 'IT support and maintenance (AMC)', s: ['support', 'cyber', 'cloud'], p: [], tip: 'Share the device count, locations and the problems you face today so a support plan can be shaped around them.'}
    };
    const places = {office: 'Office', retail: 'Shop or showroom', factory: 'Factory or warehouse', campus: 'School, college or hospital', home: 'Home or society'};
    let need = 'cctv', place = 'office';
    box.querySelector('#fNeeds').innerHTML = Object.keys(needs).map(k => `<button type="button" class="opt" data-n="${k}" aria-pressed="${k === need}">${needs[k].l}</button>`).join('');
    box.querySelector('#fPlaces').innerHTML = Object.keys(places).map(k => `<button type="button" class="opt" data-p="${k}" aria-pressed="${k === place}">${places[k]}</button>`).join('');
    function out() {
      const n = needs[need], sv = n.s.map(s => CAT.services.find(x => x.slug === s)).filter(Boolean), pr = n.p.map(prodBy).filter(Boolean);
      const msg = `Need: ${n.l}\nPlace: ${places[place]}\n`;
      $('#fOut').innerHTML = `<h3>${esc(t('Suggested starting point'))}</h3><p>${esc(t(n.tip))}</p><ul>${sv.map(s => `<li><b>${esc(t(s.title))}</b><br><a href="${s.slug}.html">${esc(t('View service'))} →</a></li>`).join('')}${pr.slice(0, 3).map(p => `<li><b data-no-i18n>${esc(p.name)}</b><br><a href="${p.slug}.html">${esc(t('View product'))} →</a></li>`).join('')}</ul><a class="btn primary" href="contact.html?service=${encodeURIComponent(n.s[0])}&msg=${encodeURIComponent(msg)}">${esc(t('Get a plan for this'))} →</a>`;
      I.apply($('#fOut'));
    }
    box.addEventListener('click', e => {
      const a = e.target.closest('[data-n]'), b = e.target.closest('[data-p]');
      if (a) {need = a.dataset.n; $$('[data-n]', box).forEach(x => x.setAttribute('aria-pressed', String(x === a)));}
      if (b) {place = b.dataset.p; $$('[data-p]', box).forEach(x => x.setAttribute('aria-pressed', String(x === b)));}
      if (a || b) out();
    });
    out(); window.__renderFinder = () => {box.querySelectorAll('.opt').forEach(o => {if (o.__k === undefined) o.__k = 1;}); out();};
  })();

  /* ---------- calculators ---------- */
  (function tools() {
    const tabs = $$('.tab'); if (!tabs.length) return;
    const show = id => {tabs.forEach(b => b.setAttribute('aria-selected', String(b.dataset.tab === id))); $$('.tool').forEach(x => x.classList.toggle('on', x.id === id)); try {history.replaceState(null, '', '#' + id)} catch (e) {}};
    tabs.forEach(b => b.addEventListener('click', () => show(b.dataset.tab)));
    const h = location.hash.slice(1); const el = h ? document.getElementById(h) : null; show(el && el.classList.contains('tool') ? h : 'storage');
    const n = id => +$('#' + id).value || 0, f = (x, d) => (+x).toLocaleString(undefined, {maximumFractionDigits: d == null ? 1 : d});
    const send = (kind, text) => {location.href = 'contact.html?service=network&msg=' + encodeURIComponent(kind + '\n' + text);};
    // storage
    const bit = {'2': 2, '4': 3.5, '5': 4, '8': 6};
    function storage() {
      const cams = n('sCams'), br = n('sBr'), days = n('sDays'), mode = +$('#sMode').value, head = 1.2;
      const gbDay = br * 10.8 * mode, raw = gbDay * cams * days / 1000, rec = raw * head, size = n('sHdd'), raid = $('#sRaid').value;
      let drives, usable;
      if (raid === 'none') drives = Math.max(1, Math.ceil(rec / size)); else if (raid === '5') {drives = Math.max(3, Math.ceil(rec / size) + 1);} else if (raid === '6') {drives = Math.max(4, Math.ceil(rec / size) + 2);} else {drives = Math.max(4, 2 * Math.ceil(rec / size));}
      $('#sOut').innerHTML = `<div class="res-grid"><div class="res"><b>${f(gbDay, 1)} GB</b><span>${esc(t('per camera per day'))}</span></div><div class="res"><b>${f(raw, 2)} TB</b><span>${esc(t('raw storage for the retention period'))}</span></div><div class="res"><b>${f(rec, 2)} TB</b><span>${esc(t('recommended with 20% headroom'))}</span></div><div class="res"><b>${drives} × ${size} TB</b><span>${esc(t('drives needed with the selected RAID'))}</span></div></div><p class="fine">${esc(t('Total recording bitrate:'))} ${f(cams * br, 1)} Mbps</p>`;
      window.__storageText = `Cameras: ${cams}, bitrate ${br} Mbps each, ${days} days retention, recording factor ${mode * 100}%\nRecommended storage: ${f(rec, 2)} TB (${drives} x ${size} TB, RAID ${raid})`;
    }
    $('#sRes').addEventListener('change', () => {$('#sBr').value = bit[$('#sRes').value]; storage();});
    $$('#storage input,#storage select').forEach(e => e.addEventListener('input', storage));
    $('#sSend').addEventListener('click', () => send('CCTV storage estimate', window.__storageText));
    // poe
    const dev = ['pFix', 'pPtz', 'pAp', 'pAcc', 'pOther'];
    function poe() {
      let tot = 0, maxw = 0, ports = 0;
      dev.forEach(d => {const c = n(d + 'N'), w = n(d + 'W'); tot += c * w; ports += c; if (c > 0) maxw = Math.max(maxw, w);});
      const need = tot * 1.2, budget = n('pBudget'), pct = budget ? tot / budget * 100 : 0;
      const cls = maxw <= 12.95 ? 'IEEE 802.3af (PoE)' : maxw <= 25.5 ? 'IEEE 802.3at (PoE+)' : maxw <= 51 ? 'IEEE 802.3bt Type 3 (PoE++)' : maxw <= 71.3 ? 'IEEE 802.3bt Type 4 (PoE++)' : 'Beyond PoE limits';
      const fit = need <= budget;
      $('#pOut').innerHTML = `<div class="res-grid"><div class="res"><b>${f(tot, 1)} W</b><span>${esc(t('total power drawn by devices'))}</span></div><div class="res"><b>${f(need, 1)} W</b><span>${esc(t('switch budget needed (20% margin)'))}</span></div><div class="res"><b>${ports}</b><span>${esc(t('PoE ports needed'))}</span></div><div class="res"><b style="font-size:1.05rem">${esc(cls)}</b><span>${esc(t('minimum standard for the largest device'))}</span></div></div><div class="bar" aria-hidden="true"><i class="${pct > 83 ? 'warn' : ''}" style="width:${Math.min(100, pct)}%"></i></div><p class="status ${fit ? 'ok' : 'err'}">${fit ? esc(t('Fits within the selected switch budget.')) : esc(t('Exceeds the selected switch budget. Choose a higher budget or split across switches.'))}</p>`;
      window.__poeText = `PoE devices: ${ports}, total ${f(tot, 1)} W, budget needed ${f(need, 1)} W, minimum standard ${cls}`;
    }
    $$('#poe input').forEach(e => e.addEventListener('input', poe));
    $('#pSend').addEventListener('click', () => send('PoE budget estimate', window.__poeText));
    // bandwidth
    function bw() {
      const cams = n('bCams'), br = n('bBr'), live = n('bLive'), rem = n('bRem'), sub = n('bSub'), link = n('bLink');
      const rec = cams * br, view = live * br, tot = rec + view, up = rem * sub, need = tot * 1.3, pct = tot / link * 100;
      $('#bOut').innerHTML = `<div class="res-grid"><div class="res"><b>${f(rec, 1)} Mbps</b><span>${esc(t('recording traffic to the NVR'))}</span></div><div class="res"><b>${f(tot, 1)} Mbps</b><span>${esc(t('total on the camera network'))}</span></div><div class="res"><b>${f(up, 1)} Mbps</b><span>${esc(t('internet upload for remote viewing'))}</span></div><div class="res"><b>${f(pct, 0)}%</b><span>${esc(t('of the selected link used'))}</span></div></div><div class="bar" aria-hidden="true"><i class="${pct > 70 ? 'warn' : ''}" style="width:${Math.min(100, pct)}%"></i></div><p class="status ${pct <= 70 ? 'ok' : 'err'}">${pct <= 70 ? esc(t('Link has healthy headroom (below 70%).')) : esc(t('Link is above 70% load. Use a faster uplink or reduce bitrate.'))}</p><p class="fine">${esc(t('Suggested minimum link capacity:'))} ${f(need, 0)} Mbps</p>`;
      window.__bwText = `Cameras: ${cams} at ${br} Mbps, ${live} live viewers, ${rem} remote viewers, total ${f(tot, 1)} Mbps on a ${link} Mbps link (${f(pct, 0)}%)`;
    }
    $$('#bandwidth input,#bandwidth select').forEach(e => e.addEventListener('input', bw));
    $('#bSend').addEventListener('click', () => send('Network bandwidth estimate', window.__bwText));
    storage(); poe(); bw(); window.__renderTools = () => {storage(); poe(); bw();};
  })();

  /* ---------- contact form ---------- */
  (function form() {
    const f = $('#contactForm'); if (!f) return;
    const p = new URLSearchParams(location.search), st = $('#formStatus');
    if (p.get('service')) {const map = {software: 'Website / Software Development', ai: 'AI & Automation', network: 'Network & IT Infrastructure', cctv: 'CCTV / Security Systems', security: 'CCTV / Security Systems', cyber: 'Cybersecurity', cloud: 'Cloud / IT Support', support: 'Cloud / IT Support', consulting: 'Other', iot: 'Other'}; const v = map[p.get('service')]; if (v) f.service.value = v;}
    if (p.get('msg')) f.message.value = p.get('msg');
    const status = (m, c) => {st.textContent = m; st.className = 'status ' + (c || '');};
    f.addEventListener('submit', async e => {
      e.preventDefault();
      if (f.company_site.value) return;
      if (!f.reportValidity()) return;
      const d = Object.fromEntries(new FormData(f)); delete d.company_site;
      if (C.formEndpoint) {
        status(t('Sending…'));
        try {
          const r = await fetch(C.formEndpoint, {method: 'POST', headers: {'Content-Type': 'application/json', Accept: 'application/json'}, body: JSON.stringify(d)});
          if (!r.ok) throw new Error(r.status);
          f.reset(); status(t('Thank you. Your enquiry has been sent. We will get back to you by email.'), 'ok');
        } catch (err) {status(t('Could not send online. Please use the email button instead.'), 'err');}
      } else {
        status(t('Opening your email application with the enquiry details…'), 'ok');
        location.href = mailto('Website enquiry: ' + d.service, `Name: ${d.name}\nEmail: ${d.email}\nPhone: ${d.phone || '-'}\nService: ${d.service}\n\nProject details:\n${d.message}`);
      }
    });
  })();

  /* ---------- testimonials / projects from config ---------- */
  (function content() {
    const T = (window.TRYON_CONTENT || {}).testimonials || [], P = (window.TRYON_CONTENT || {}).projects || [];
    const tl = $('#testimonialList'), pl = $('#projectList');
    if (tl && T.length) tl.innerHTML = T.map(x => `<article class="card"><p>“${esc(x.quote)}”</p><b data-no-i18n>${esc(x.name)}</b><small data-no-i18n>${esc(x.company || '')}</small></article>`).join('');
    if (pl && P.length) pl.innerHTML = P.map(x => `<article class="card"><span class="tag">${esc(t('Tryon project'))}</span><h3 data-no-i18n>${esc(x.title)}</h3><p data-no-i18n>${esc(x.summary || '')}</p></article>`).join('');
  })();

  /* ---------- assistant ---------- */
  (function assistant() {
    const btn = $('#aiBtn'), panel = $('#assist'); if (!btn) return;
    const log = $('#aiLog'), form = $('#aiForm'), input = $('#aiIn'), qk = $('#aiQuick');
    const KB = [
      {k: ['cctv', 'camera', 'nvr', 'dvr', 'surveillance'], q: 'CCTV and cameras', a: 'Tryon plans, installs and supports CCTV: site survey, indoor and outdoor cameras, NVR/DVR setup, storage planning and remote viewing. See the CCTV service page, or try the CCTV storage calculator in Tools.', l: 'cctv.html'},
      {k: ['network', 'wifi', 'wi-fi', 'switch', 'router', 'lan', 'poe'], q: 'Network and Wi-Fi', a: 'We design LAN/Wi-Fi networks: structured cabling, racks, PoE switching, access points, routers and maintenance. The PoE budget calculator in Tools helps you size switches.', l: 'network.html'},
      {k: ['fire', 'alarm', 'ids', 'intrusion', 'access', 'biometric', 'door'], q: 'Fire, IDS and access control', a: 'We plan intrusion detection, fire alarm and access control systems around your premises. A site assessment is the first step, as zones and local requirements decide the design.', l: 'security.html'},
      {k: ['website', 'software', 'app', 'ai', 'automation', 'web'], q: 'Websites, software and AI', a: 'Tryon builds business websites, portals, custom software and AI-enabled workflows. Tell us the process you want to improve and who will use it.', l: 'software.html'},
      {k: ['price', 'cost', 'quote', 'quotation', 'rate'], q: 'Request a quote', a: 'Prices depend on the site and the exact products, so we do not publish fixed prices. Add products to your enquiry basket or send your requirement and the team will prepare a quotation.', l: 'contact.html'},
      {k: ['support', 'amc', 'maintenance', 'repair'], q: 'Support and AMC', a: 'We offer preventive maintenance, troubleshooting and AMC for IT, network and CCTV setups. Existing installations can be reviewed before a support scope is agreed.', l: 'support.html'},
      {k: ['contact', 'email', 'phone', 'call', 'whatsapp', 'address'], q: 'Contact', a: 'You can reach Tryon at ' + email + '. Use the contact form for project details.', l: 'contact.html'}
    ];
    const add = (txt, who) => {const m = document.createElement('div'); m.className = 'msg ' + who; m.textContent = txt; log.appendChild(m); log.scrollTop = log.scrollHeight; return m;};
    function qkRender() {qk.innerHTML = KB.slice(0, 6).map((x, i) => `<button type="button" data-i="${i}">${esc(t(x.q))}</button>`).join(''); $$('button', qk).forEach(b => b.addEventListener('click', () => answer(KB[+b.dataset.i], t(KB[+b.dataset.i].q))));}
    function answer(x, qtext) {add(qtext, 'me'); const m = add(t(x.a), 'bot'); const a = document.createElement('a'); a.href = x.l; a.textContent = ' → ' + t('Open page'); m.appendChild(a);}
    function greet() {log.innerHTML = ''; add(t('Hello! I can help with Tryon services, CCTV, networking, fire and access control, websites and enquiries. Pick a topic or type a question.'), 'bot'); qkRender();}
    greet(); document.addEventListener('tryon:lang', greet);
    btn.addEventListener('click', () => {panel.classList.toggle('open'); if (panel.classList.contains('open')) input.focus();});
    $('#aiClose').addEventListener('click', () => panel.classList.remove('open'));
    form.addEventListener('submit', async e => {
      e.preventDefault(); const q = input.value.trim(); if (!q) return; add(q, 'me'); input.value = '';
      const hit = KB.find(x => x.k.some(k => q.toLowerCase().includes(k)));
      if (C.aiApiBase) {
        const pend = add('…', 'bot');
        try {const r = await fetch(C.aiApiBase.replace(/\/$/, '') + '/api/chat', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({message: q, lang: I.current()})}); if (!r.ok) throw 0; pend.textContent = (await r.json()).reply;}
        catch (err) {pend.textContent = t('I cannot reach the AI service right now. Please email {e}.', {e: email});}
      } else if (hit) {const m = add(t(hit.a), 'bot'); const a = document.createElement('a'); a.href = hit.l; a.textContent = ' → ' + t('Open page'); m.appendChild(a);}
      else add(t('I could not find a ready answer for that. Please email {e} with your requirement and the team will reply.', {e: email}), 'bot');
    });
  })();

  /* ---------- misc ---------- */
  const y = $('#year'); if (y) y.textContent = new Date().getFullYear();
  if (C.whatsapp) {const w = $('#waFab'); if (w) {w.hidden = false; w.href = 'https://wa.me/' + C.whatsapp;}}
  function rerender() {window.__renderCatalogue?.(); window.__renderFinder?.(); window.__renderTools?.(); paintBasket();}
  paintTheme(); paintBasket(); I.init();
})();
