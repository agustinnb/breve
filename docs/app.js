'use strict';
// BREVE B4 page: language toggle and rule copy. The text mirrors core.md (keep in sync).
const RULE = {
  so: 'If you are Sonnet or Opus: report in one line: status, files, verification; no greeting, no restating, no summary; answer directly.',
  h: 'If you are Haiku: no greeting, no restating the task, no closing summary; keep every fact (status, what changed, verification, blocker).',
  briefs: 'Briefs to other agents: plain full sentences, never compressed.',
};
const ruleText = (v) => (v === 'so' ? RULE.so : v === 'h' ? RULE.h : RULE.so + ' ' + RULE.h) + '\n' + RULE.briefs;

if (typeof document !== 'undefined') {
  const $ = (id) => document.getElementById(id);
  const html = document.documentElement;
  let lang = (navigator.language || 'en').toLowerCase().startsWith('es') ? 'es' : 'en';
  const MSG = { en: ['Copied', 'Copy failed'], es: ['Copiado', 'No se pudo copiar'] };

  const renderRule = () => { $('rule').textContent = ruleText($('variant').value); };
  const OPTS = { en: ['Claude Code (both branches)', 'Sonnet or Opus only', 'Haiku only'], es: ['Claude Code (las dos ramas)', 'Solo Sonnet u Opus', 'Solo Haiku'] };
  const setLang = (l) => {
    lang = l; html.lang = l; html.dataset.lang = l;
    [...$('variant').options].forEach((o, i) => { o.textContent = OPTS[l][i]; });
  };
  $('variant').addEventListener('change', renderRule);
  $('lang-toggle').addEventListener('click', () => setLang(lang === 'en' ? 'es' : 'en'));

  // Copy buttons: Invoker Commands (command="--copy" commandfor=id) with a click fallback where unsupported.
  const timers = new WeakMap();
  let last = '';
  function report(button, ok) {
    const tip = button.nextElementSibling;
    clearTimeout(timers.get(button));
    button.removeAttribute('data-copied'); button.removeAttribute('data-failed');
    let message = MSG[lang][ok ? 0 : 1];
    if (message === last) message += ' '; // VoiceOver skips a repeated identical message
    last = message;
    tip.textContent = '';
    void button.offsetWidth;
    button.setAttribute(ok ? 'data-copied' : 'data-failed', '');
    requestAnimationFrame(() => { tip.textContent = message; });
    timers.set(button, setTimeout(() => {
      button.removeAttribute('data-copied'); button.removeAttribute('data-failed'); tip.textContent = '';
    }, 2000));
  }
  async function copy(button, target) {
    const text = target.innerText.trim();
    if (!text) return;
    try { await navigator.clipboard.writeText(text); report(button, true); } catch { report(button, false); }
  }
  document.addEventListener('command', (e) => { if (e.command.startsWith('--copy')) copy(e.source, e.target); }, true);
  if (!('CommandEvent' in window)) {
    document.addEventListener('click', (e) => {
      if (e.defaultPrevented) return;
      const b = e.target.closest('button[command^="--copy"]');
      const t = b && document.getElementById(b.getAttribute('commandfor'));
      if (t) copy(b, t);
    });
  }

  setLang(lang);
  renderRule();
}
if (typeof module !== 'undefined') module.exports = { ruleText };
