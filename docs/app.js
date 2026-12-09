'use strict';
// Dictionary: mirrors BREVE.md (legacy B3 notation; the B4 core is core.md). Each entry is [EN, ES].
const VERBS = {
  fix: ['Fix', 'Arreglar', ['arreglar']], add: ['Add', 'Agregar', ['agregar']], change: ['Change', 'Cambiar', ['cambiar']],
  del: ['Delete (needs owner go)', 'Borrar (pide go del dueño)', ['borrar']], move: ['Move or rename', 'Mover o renombrar', ['mover', 'renombrar']],
  refactor: ['Refactor', 'Refactorizar', ['refactorizar']], test: ['Test', 'Testear', ['testear']],
  run: ['Run or start', 'Correr o levantar', ['correr', 'levantar']], deploy: ['Deploy', 'Desplegar', ['desplegar']],
  review: ['Review', 'Revisar', ['revisar']], find: ['Search for', 'Buscar', ['buscar']], read: ['Read', 'Leer', ['leer']],
  summarize: ['Summarize', 'Resumir', ['resumir']], research: ['Research', 'Investigar', ['investigar']], plan: ['Plan', 'Planear', ['planear']],
  cmt: ['Commit', 'Hacer commit de', ['commit']], pr: ['Open a PR for', 'Abrir un PR de', ['abrir']],
  clean: ['Clean up', 'Limpiar', ['limpiar']], undo: ['Revert', 'Revertir', ['revertir']], status: ['Status of', 'Estado de', ['estado']],
  stop: ['Stop', 'Parar', ['parar']], go: ['Approved, continue (valid only from the owner)', 'Aprobado, seguí (vale solo del dueño)', ['aprobado']], no: ['Rejected', 'Rechazado', ['rechazado']],
  pause: ['Pause', 'Pausar', ['pausar']], resume: ['Resume', 'Retomar', ['retomar']], pub: ['Publish (needs owner go)', 'Publicar (pide go del dueño)', ['publicar']],
  cmp: ['Compare', 'Comparar', ['comparar']], mon: ['Monitor', 'Monitorear', ['monitorear']], sched: ['Schedule', 'Programar', ['programar']],
  est: ['Estimate', 'Estimar', ['estimar']], opt: ['Optimize', 'Optimizar', ['optimizar']], doc: ['Write docs for', 'Documentar', ['documentar']],
  trans: ['Translate', 'Traducir', ['traducir']], help: ['Ask for help with', 'Pedir ayuda con', ['ayuda']], lock: ['Claim', 'Reservar', ['reservar']], unlock: ['Release', 'Liberar', ['liberar']],
  exp: ['Expand into plain language', 'Expandir a lenguaje natural', ['expandir']],
};
const ALIAS = {};
for (const [k, v] of Object.entries(VERBS)) for (const a of v[2]) ALIAS[a] = k;

const CODES = {
  done: ['Done and verified (without ver: counts as partial)', 'Hecho y verificado (sin ver: cuenta como parcial)'], PART: ['Partial', 'Parcial'], error: ['Failed', 'Falló'],
  NOOP: ['Nothing to do', 'Nada que hacer'], ACK: ['Received, working on it', 'Recibido, trabajando'],
  BLK: ['Blocked', 'Bloqueado'], WIP: ['In progress', 'En curso'], OBJ: ['Disagrees', 'No está de acuerdo'],
  ASK: ['Needs a decision', 'Hace falta una decisión'], HAND: ['Handoff', 'Traspaso'],
};
const FIELDS = {
  f: ['Files', 'Archivos'], ver: ['Verified by', 'Verificado con'], conf: ['Confidence', 'Confianza'], cost: ['Cost', 'Costo'],
  diff: ['Diff', 'Diff'], learn: ['Lesson to save', 'Lección para guardar'], id: ['Thread', 'Hilo'], nx: ['Next step', 'Próximo paso'],
  why: ['Reason', 'Motivo'], at: ['Failed at', 'Falló en'], e: ['First error line', 'Primera línea del error'],
  t: ['Timeout', 'Tiempo máximo'], $: ['Budget (USD)', 'Presupuesto (USD)'], tok: ['Token budget', 'Tope de tokens'],
  done: ['Done', 'Hecho'], left: ['Left', 'Falta'], ctx: ['Context', 'Contexto'], rec: ['Recommended', 'Recomendado'], unv: ['Not verified', 'No verificado'], rb: ['Rollback plan', 'Plan de vuelta atrás'],
  risk: ['Risk', 'Riesgo'], eta: ['ETA', 'Estimado'], pct: ['Progress %', 'Avance %'], alt: ['Alternative', 'Alternativa'], src: ['Source', 'Fuente'],
  url: ['URL', 'URL'], ref: ['Reference', 'Referencia'], try: ['Attempt', 'Intento'], need: ['Needs', 'Necesita'], who: ['Who', 'Quién'], side: ['Side effect', 'Efecto colateral'],
};
const CONF = { h: ['high', 'alta'], m: ['medium', 'media'], l: ['low', 'baja'] };
const AGENTS = { s: ['sonnet', 'sonnet'], h: ['haiku', 'haiku'], o: ['opus', 'opus'] };
const VLEVELS = {
  'v-': ['Reply: silent unless failure', 'Respuesta: callado salvo fallo'],
  v0: ['Reply: the bare result only', 'Respuesta: solo el resultado'], v1: ['Reply: one line', 'Respuesta: una línea'],
  v2: ['Reply: up to 5 lines', 'Respuesta: hasta 5 líneas'], v3: ['Reply: full', 'Respuesta: completa'],
};
const MODS = {
  '??': ['not sure: propose options, do not act', 'no seguro: proponer opciones, no actuar'], dry: ['dry run: say what would be done, do nothing', 'simulacro: decir qué se haría, no hacer nada'],
  ro: ['read-only', 'solo lectura'], pause: ['pause the task', 'pausar la tarea'], resume: ['resume the task', 'retomar la tarea'],
};
const SCOPES = {
  f: ['file', 'archivo'], fn: ['function', 'función'], ui: ['UI', 'UI'], api: ['API', 'API'], db: ['database', 'base de datos'],
  cfg: ['config', 'configuración'], deps: ['dependencies', 'dependencias'], env: ['environment', 'entorno'], local: ['local', 'local'],
  staging: ['staging', 'staging'], prod: ['production', 'producción'], ci: ['CI', 'CI'], doc: ['docs', 'documentación'],
  mob: ['mobile', 'móvil'], desk: ['desktop', 'escritorio'],
};
const SEPS = {
  ';': ['then', 'luego'], then: ['then, only if the previous step is done', 'luego, solo si el anterior salió bien'],
  else: ['otherwise, only if the first step failed', 'si no, solo si el primer paso falló'], '&': ['in parallel with', 'en paralelo con'],
};

const L = (lang) => (lang === 'es' ? 1 : 0);
const scopeList = (s, lang) => s.split(',').map((x) => (SCOPES[x] ? SCOPES[x][L(lang)] : x)).join(', ');

// Parse one message into parts [{tok, unknown?, text:[en,es]}]. Pure and deterministic.
function parseMessage(raw) {
  let s = raw.replace(/`/g, '').trim();
  const parts = [];
  const unknown = [];
  const add = (en, es, head) => { parts.push([en, es]); add.head = head || false; };
  add.parts = parts;
  const bad = (tok, en, es) => { unknown.push(tok); add(en, es); };

  if (/^b\s+(on|off)$/i.test(s)) {
    const on = /on$/i.test(s);
    add(on ? 'BREVE on for the whole session' : 'BREVE off', on ? 'BREVE activado toda la sesión' : 'BREVE desactivado');
    return { parts, unknown };
  }
  s = s.replace(/^B3\b\s*/, () => { add('Agent-to-agent thread (B3)', 'Hilo entre agentes (B3)'); return ''; });
  s = s.replace(/^b\s+/, () => { add('Owner order (b)', 'Orden del dueño (b)'); return ''; });

  // split chain steps; keep separators
  const steps = s.split(/\s*(;|&|\bthen\b|\belse\b)(?=\s|$)\s*/);
  for (let i = 0; i < steps.length; i += 2) {
    if (i > 0) add(SEPS[steps[i - 1]][0], SEPS[steps[i - 1]][1]);
    if (steps[i]) parseStep(steps[i], add, bad);
  }
  const risky = /^(?:B3\s+)?(?:b\s+)?(?:del|pub)\b/.test(raw.trim()) || (/^(?:B3\s+)?(?:b\s+)?deploy\b/.test(raw.trim()) && /\bprod\b/.test(raw));
  if (risky && !/^\s*(ASK|done|error)/.test(raw)) add('Risky: needs an explicit go from the owner, otherwise the reply is ASK', 'Riesgoso: pide un go explícito del dueño; sin él la respuesta es ASK');
  return { parts, unknown };
}

function parseStep(step, add, bad) {
  const segs = step.split('|').map((x) => x.trim());
  segs.forEach((seg, si) => {
    // "key: value" segment (replies and rules)
    const kv = seg.match(/^(\$|[a-z]+):\s+(.*)$/);
    if (si > 0 && /^[a-z]\)/.test(seg)) {
      seg.split(/\s(?=[a-z]\)\s)/).forEach((o) => add(`Option ${o[0]}: ${o.slice(2).trim()}`, `Opción ${o[0]}: ${o.slice(2).trim()}`));
      return;
    }
    if (si > 0 && kv) { fieldPart(kv[1], kv[2], `${kv[1]}:`, add, bad); return; }
    const toks = seg.split(/\s+/).filter(Boolean);
    let i = 0;
    if (si === 0 && toks.length) {
      const first = toks[0];
      const low = first.toLowerCase();
      const verb = VERBS[first] ? first : ALIAS[low];
      if (CODES[first]) {
        add(CODES[first][0], CODES[first][1], ': ');
      } else if (verb && VERBS[verb] && first === low) {
        add(VERBS[verb][0], VERBS[verb][1], ' ');
        if (low === 'abrir' && /^pr$/i.test(toks[1] || '')) i = 1;
      } else {
        bad(first, `"${first}" is not in the B3 verb list (free text is allowed)`, `"${first}" no está en la lista de verbos B3 (el texto libre se permite)`);
      }
      i += 1;
    }
    const obj = [];
    const flush = () => {
      if (!obj.length) return;
      const o = obj.join(' ');
      if (add.head) { const p = add.parts[add.parts.length - 1]; p[0] += add.head + o; p[1] += add.head + o; add.head = false; } else add(o, o);
      obj.length = 0;
    };
    for (; i < toks.length; i++) {
      const t = toks[i];
      let m;
      if (t === '_') { flush(); add('the last object', 'el último objeto'); }
      else if (t === '//') { flush(); add('comment (ignored)', 'comentario (se ignora)'); break; }
      else if (MODS[t]) { flush(); add(MODS[t][0], MODS[t][1]); }
      else if (t === '^') { flush(); add('urgent', 'urgente'); }
      else if ((m = t.match(/^\^(\d)$/))) { flush(); add(`priority ${m[1]} (1 first)`, `prioridad ${m[1]} (1 primero)`); }
      else if ((m = t.match(/^@(\S+)$/))) { flush(); add(`using ${AGENTS[m[1]] ? AGENTS[m[1]][0] : 'agent ' + m[1]}`, `con ${AGENTS[m[1]] ? AGENTS[m[1]][1] : 'el agente ' + m[1]}`); }
      else if ((m = t.match(/^#(\S+)$/))) { flush(); add(`project ${m[1]}`, `proyecto ${m[1]}`); }
      else if ((m = t.match(/^!(\S+)$/))) { flush(); add(`must: ${scopeList(m[1])}`, `obligatorio: ${scopeList(m[1], 'es')}`); }
      else if ((m = t.match(/^~(\S+)$/))) { flush(); add(`avoid or do not touch: ${scopeList(m[1])}`, `evitar o no tocar: ${scopeList(m[1], 'es')}`); }
      else if ((m = t.match(/^>(\S*)$/))) {
        flush(); const dest = m[1] || toks[++i] || '';
        add(`deliver output to ${dest}`, `entregar la salida en ${dest}`);
      } else if ((m = t.match(/^%(\S*)$/))) {
        flush(); const cmd = [m[1]];
        while (i + 1 < toks.length && !/^[@#!~>%^*]|^\w+:|^v(\d|-)$|^(\?\?|dry|ro|then|else)$/.test(toks[i + 1])) cmd.push(toks[++i]);
        add(`verify with ${cmd.join(' ').trim()}`, `verificar con ${cmd.join(' ').trim()}`);
      } else if (/^v(\d+|-)$/.test(t)) {
        if (VLEVELS[t]) { flush(); add(VLEVELS[t][0], VLEVELS[t][1]); } else { flush(); bad(t, `Unknown detail level "${t}"`, `Nivel de detalle desconocido "${t}"`); }
      } else if ((m = t.match(/^\*(\d+)$/))) { flush(); add(`at most ${m[1]} tries, then BLK`, `como máximo ${m[1]} intentos, después BLK`); }
      else if (/^\*/.test(t)) { flush(); bad(t, `Unknown token "${t}"`, `Token desconocido "${t}"`); }
      else if ((m = t.match(/^(\$|[A-Za-z]+):(.*)$/)) && !/^[a-z]*\//i.test(t)) { flush(); fieldPart(m[1], m[2], t.split(':')[0] + ':', add, bad); }
      else if ((m = t.match(/^([+\-=])(\S+)$/))) { flush(); add(`${{ '+': 'add', '-': 'remove', '=': 'set' }[m[1]]} ${m[2]}`, `${{ '+': 'agregar', '-': 'quitar', '=': 'poner' }[m[1]]} ${m[2]}`); }
      else if (SCOPES[t]) { flush(); add(`scope: ${SCOPES[t][0]}`, `ámbito: ${SCOPES[t][1]}`); }
      else obj.push(t.replace(/^"|"$/g, ''));
    }
    flush();
  });
}

function fieldPart(key, val, tok, add, bad) {
  if (!FIELDS[key]) { bad(tok, `Unknown field "${key}:"`, `Campo desconocido "${key}:"`); return; }
  const k = FIELDS[key];
  if (key === 'conf' && CONF[val]) add(`${k[0]}: ${CONF[val][0]}`, `${k[1]}: ${CONF[val][1]}`);
  else add(`${k[0]}: ${val}`, `${k[1]}: ${val}`);
}

// Render a message as HTML-safe DOM
function renderMessage(raw, lang) {
  const { parts, unknown } = parseMessage(raw);
  const box = document.createElement('div');
  box.className = 'msg';
  const src = document.createElement('p');
  src.className = 'src mono';
  raw.trim().split(/(\s+)/).forEach((w) => {
    if (unknown.includes(w)) { const m = document.createElement('mark'); m.textContent = w; src.append(m); }
    else src.append(w);
  });
  const text = document.createElement('p');
  text.textContent = parts.map((p) => p[L(lang)]).join('. ') + '.';
  box.append(src, text);
  if (/^error\b/.test(raw.trim()) && !(/\bat:/.test(raw) && /\be:/.test(raw))) {
    const w = document.createElement('p'); w.className = 'warn';
    w.textContent = lang === 'es' ? 'error debe incluir at: y e:.' : 'error must include at: and e:.';
    box.append(w);
  }
  if (unknown.length) {
    const u = document.createElement('p'); u.className = 'warn';
    u.textContent = (lang === 'es' ? 'No está en el diccionario B3: ' : 'Not in the B3 dictionary: ') + unknown.join(' ');
    box.append(u);
  }
  return box;
}

function explain(text, lang) {
  const out = document.createDocumentFragment();
  text.split(/\n/).flatMap((l) => l.split(/\s+(?:→|->)\s+/)).map((l) => l.trim()).filter(Boolean)
    .forEach((l) => out.append(renderMessage(l, lang)));
  return out;
}

// Builder
function buildOrder(v) {
  const list = (s) => s.trim().replace(/\s*,\s*/g, ',').replace(/\s+/g, '');
  const parts = ['b', v.verb];
  if (v.obj.trim()) parts.push(v.obj.trim());
  if (v.agent.trim()) parts.push('@' + v.agent.trim().replace(/^@/, ''));
  if (v.proj.trim()) parts.push('#' + v.proj.trim().replace(/^#/, ''));
  if (v.mod) parts.push(v.mod);
  if (v.v && v.v !== 'v1') parts.push(v.v);
  const rules = [];
  if (v.must.trim()) rules.push('!' + list(v.must));
  if (v.avoid.trim()) rules.push('~' + list(v.avoid));
  if (v.ver.trim()) rules.push('%' + v.ver.trim());
  let s = parts.join(' ') + (rules.length ? ' | ' + rules.join(' ') : '');
  if (v.chain && v.next.trim()) s += ' ' + v.chain + ' ' + v.next.trim();
  return s;
}

const EXAMPLES = [
  'b fix cart total %pytest -q → done fix cart total | f: cart.py:31 | ver: pytest -q 40 passed',
  'b fix typo then test else undo',
  'b deploy staging #blog ~prod %curl /ping',
  'b test api & test web',
  'b deploy prod #site → ASK deploy prod #site | a) go b) no | rec:b',
  'b change checkout flow ?? → ASK change checkout flow | a) one page b) keep steps | rec:a',
  'b review auth module v2 ^1 dry',
  'b del old backups srv1',
  'error fix crash on empty cart | at: cart.ts:77 | e: TypeError: items is undefined',
  'HAND fix checkout id:13 | done: repro + failing test | left: fix in cart.ts | f: cart.test.ts:20 | ctx: bug only with coupon + 2 items',
  'b suggest a slug for My Trip v0 → my-trip',
];

if (typeof document !== 'undefined') {
  const $ = (id) => document.getElementById(id);
  const html = document.documentElement;
  let lang = (navigator.language || 'en').toLowerCase().startsWith('es') ? 'es' : 'en';

  const verb = $('f-verb');
  for (const [k, v] of Object.entries(VERBS)) verb.add(new Option(`${k}: ${v[0].toLowerCase()} / ${v[1].toLowerCase()}`, k));
  $('x-ex').add(new Option('—', ''));
  EXAMPLES.forEach((e, i) => $('x-ex').add(new Option(e.length > 48 ? e.slice(0, 47) + '…' : e, String(i))));

  const ids = { verb: 'f-verb', obj: 'f-obj', agent: 'f-agent', proj: 'f-proj', must: 'f-must', avoid: 'f-avoid', ver: 'f-ver', v: 'f-v', mod: 'f-mod', chain: 'f-chain', next: 'f-next' };
  const renderOrder = () => {
    const v = {}; for (const k in ids) v[k] = $(ids[k]).value;
    $('out').firstElementChild.textContent = buildOrder(v);
  };
  const renderExplain = () => { $('x-out').replaceChildren(explain($('x-in').value, $('x-lang').value)); };
  const setLang = (l) => {
    lang = l; html.lang = l; html.dataset.lang = l; $('x-lang').value = l; renderExplain();
  };

  $('build').addEventListener('input', renderOrder);
  $('x-in').addEventListener('input', renderExplain);
  $('x-lang').addEventListener('change', renderExplain);
  $('x-ex').addEventListener('change', (e) => { if (e.target.value !== '') { $('x-in').value = EXAMPLES[+e.target.value]; renderExplain(); } });
  $('lang-toggle').addEventListener('click', () => setLang(lang === 'en' ? 'es' : 'en'));

  // Copy: click listener (Invoker Commands are not Baseline Widely available yet)
  const timers = new WeakMap();
  document.addEventListener('click', async (e) => {
    const btn = e.target.closest('button[data-copy]');
    if (!btn) return;
    const tip = btn.nextElementSibling;
    let ok = true;
    try { await navigator.clipboard.writeText($(btn.dataset.copy).textContent.trim()); } catch { ok = false; }
    clearTimeout(timers.get(btn));
    tip.textContent = '';
    requestAnimationFrame(() => { tip.textContent = ok ? (lang === 'es' ? 'Copiado' : 'Copied') : (lang === 'es' ? 'No se pudo copiar' : 'Copy failed'); });
    timers.set(btn, setTimeout(() => { tip.textContent = ''; }, 2000));
  });

  verb.value = 'fix';
  setLang(lang);
  renderOrder();
}
if (typeof module !== 'undefined') module.exports = { parseMessage, buildOrder, VERBS };
