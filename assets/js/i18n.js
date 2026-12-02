/* Tryon i18n: translates the page from an English string table, no page reload needed. */
(() => {
  'use strict';
  const NATIVE = {en:'English', hi:'हिन्दी', gu:'ગુજરાતી', es:'Español', fr:'Français', ar:'العربية'};
  const AUTO = {de:'Deutsch', bn:'বাংলা', ja:'日本語', pt:'Português', 'zh-CN':'中文', it:'Italiano', ru:'Русский'};
  const RTL = {ar:1};
  const FONTS = {hi:'Noto+Sans+Devanagari:wght@400;500;700', gu:'Noto+Sans+Gujarati:wght@400;500;700', ar:'Noto+Sans+Arabic:wght@400;500;700'};
  const ATTRS = ['placeholder','aria-label','title','alt'];
  const SKIP = {SCRIPT:1,STYLE:1,NOSCRIPT:1,CODE:1,TEXTAREA:1};
  const dicts = (window.TRYON_I18N = window.TRYON_I18N || {});
  const store = {get(k){try{return localStorage.getItem(k)}catch(e){return null}}, set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  let lang = 'en', ready = Promise.resolve();

  function pick() {
    const q = new URLSearchParams(location.search).get('lang');
    const saved = store.get('tryon-lang');
    const nav = (navigator.language || 'en').slice(0, 2).toLowerCase();
    for (const c of [q, saved]) if (c && (NATIVE[c] || AUTO[c])) return c;
    return NATIVE[nav] && !store.get('tryon-lang-chosen') ? nav : 'en';
  }
  function loadDict(code) {
    if (code === 'en' || dicts[code] || !NATIVE[code]) return Promise.resolve();
    return new Promise(res => {
      const s = document.createElement('script');
      s.src = 'assets/js/i18n/' + code + '.js';
      s.onload = s.onerror = () => res();
      document.head.appendChild(s);
    });
  }
  function loadFont(code) {
    if (!FONTS[code] || document.getElementById('font-' + code)) return;
    const l = document.createElement('link');
    l.id = 'font-' + code; l.rel = 'stylesheet';
    l.href = 'https://fonts.googleapis.com/css2?family=' + FONTS[code] + '&display=swap';
    document.head.appendChild(l);
  }
  function t(str, vars) {
    let out = (lang !== 'en' && dicts[lang] && dicts[lang][str]) || str;
    if (vars) out = out.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m));
    return out;
  }
  function tr(node, key) {
    const d = dicts[lang];
    return lang === 'en' || !d ? key : (d[key] || key);
  }
  function apply(root) {
    root = root || document.body;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: n => {
        const p = n.parentNode;
        if (!p || SKIP[p.nodeName] || (p.closest && p.closest('[data-no-i18n]'))) return NodeFilter.FILTER_REJECT;
        return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
      }
    });
    const nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
    nodes.forEach(n => {
      if (n.__k === undefined) n.__k = n.nodeValue.replace(/\s+/g, ' ').trim();
      const lead = /^\s/.test(n.nodeValue) ? ' ' : '', trail = /\s$/.test(n.nodeValue) ? ' ' : '';
      const v = lead + tr(n, n.__k) + trail;
      if (n.nodeValue !== v) n.nodeValue = v;
    });
    (root.querySelectorAll ? root.querySelectorAll('[placeholder],[aria-label],[title],[alt],option') : []).forEach(el => {
      el.__a = el.__a || {};
      ATTRS.forEach(a => {
        if (!el.hasAttribute(a)) return;
        if (el.__a[a] === undefined) el.__a[a] = el.getAttribute(a);
        el.setAttribute(a, tr(el, el.__a[a]));
      });
    });
    if (root === document.body) {
      if (document.__title === undefined) document.__title = document.title;
      document.title = tr(null, document.__title);
      const md = document.querySelector('meta[name="description"]');
      if (md) { if (md.__d === undefined) md.__d = md.content; md.content = tr(null, md.__d); }
    }
  }
  function applyLang(code) {
    const auto = AUTO[code] ? true : false;
    lang = NATIVE[code] ? code : 'en';
    document.documentElement.lang = auto ? 'en' : lang;
    document.documentElement.dir = RTL[lang] ? 'rtl' : 'ltr';
    loadFont(lang);
    apply(document.body);
    document.dispatchEvent(new CustomEvent('tryon:lang', {detail: {lang: lang}}));
  }
  // Google Translate is only used as an optional fallback (extra languages, or the rest of a page in a native language)
  function googleTo(code) {
    document.cookie = 'googtrans=/en/' + code + ';path=/';
    document.cookie = 'googtrans=/en/' + code + ';path=/;domain=' + location.hostname;
    if (window.google && window.google.translate) { location.reload(); return; }
    window.googleTranslateElementInit = () => new google.translate.TranslateElement({pageLanguage:'en', autoDisplay:false}, 'google_translate_element');
    const s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    s.onerror = () => document.dispatchEvent(new CustomEvent('tryon:toast', {detail: t('Automatic translation could not load. Please check your internet connection.')}));
    document.head.appendChild(s);
  }
  function clearGoogle() {
    ['', ';domain=' + location.hostname].forEach(d => document.cookie = 'googtrans=;path=/;expires=Thu, 01 Jan 1970 00:00:00 GMT' + d);
  }
  function set(code, user) {
    if (!(NATIVE[code] || AUTO[code])) code = 'en';
    const wasGoogle = /googtrans=\/en\/[^;]+/.test(document.cookie);
    store.set('tryon-lang', code); if (user) store.set('tryon-lang-chosen', '1');
    if (AUTO[code]) { document.documentElement.dir = 'ltr'; applyLang('en'); googleTo(code); return; }
    if (wasGoogle) { clearGoogle(); store.set('tryon-lang', code); location.reload(); return; }
    ready = loadDict(code).then(() => applyLang(code));
  }
  function init() {
    const code = pick();
    const g = (document.cookie.match(/googtrans=\/en\/([^;]+)/) || [])[1];
    if (g && AUTO[g]) { applyLang('en'); googleTo(g); return; }
    if (g) clearGoogle();
    ready = loadDict(code).then(() => applyLang(NATIVE[code] ? code : 'en'));
  }
  window.TryonI18n = {t, apply, set, init, NATIVE, AUTO, current: () => lang, whenReady: () => ready, googleTo};
})();
