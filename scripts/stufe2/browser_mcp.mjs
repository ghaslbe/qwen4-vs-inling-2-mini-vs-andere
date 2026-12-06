// Minimaler MCP-Server (stdio, JSON-RPC 2.0) mit einem Werkzeug: die eigene index.html im Headless-Browser öffnen.
// Für Phase 4 („Selbsttest“). Der Agent bekommt KEINE Shell: Er kann nur Dateien im Arbeitsordner im Browser laden,
// optional Tasten drücken und einen JavaScript-Ausdruck in der Seite auswerten. Netzwerkzugriffe der Seite werden blockiert.
// Umgebung: WORK_DIR = Arbeitsordner des Laufs. Zeitlimit je Aufruf 20 s (danach wird der Browser beendet).
import { createRequire } from 'module';
import { spawn, execSync } from 'child_process';
import path from 'path';
import fs from 'fs';
import readline from 'readline';

const WORK = path.resolve(process.env.WORK_DIR || process.cwd());
const LOG = process.env.BROWSER_TOOL_LOG;   // optional: jeden Aufruf mitschreiben
const send = m => process.stdout.write(JSON.stringify(m) + '\n');

const LIMIT = +process.env.BROWSER_TOOL_LIMIT || 0; let CALLS = 0;   // Obergrenze je Aufgabe (ein MCP-Prozess je opencode-Lauf)
const COUNTDOWN = !!process.env.BROWSER_TOOL_COUNTDOWN; const CD2 = process.env.BROWSER_TOOL_COUNTDOWN === '2';   // Variante 2: ohne Aufforderung zum Abschließen   // Budget von Anfang an sichtbar (wie ein Task-Budget mit Countdown)
const TOOL = {
  name: 'open_in_browser',
  description: 'Open an HTML file from the project folder in a headless Chromium browser (800x900) and report what happened: ' +
    'uncaught JavaScript errors, console errors and warnings, the page title, visible text, and how much of each <canvas> is drawn. ' +
    'Optionally press keys (e.g. ["ArrowLeft","ArrowUp","Space"]) and evaluate a JavaScript expression in the page afterwards. ' +
    'Use it to check that your page loads and works. Network access is blocked.' +
    (LIMIT && COUNTDOWN ? (CD2 ? ` You have a budget of ${LIMIT} browser checks for this task. Spend them on what matters most (does the page load without errors, do the controls and the new features work) and combine several checks into one expression.` : ` You have a budget of ${LIMIT} browser checks for this task: plan them, test what matters most (does it load without errors, do the controls and the new features work), combine several checks into one expression, and finish once the important things are verified.`) : ''),
  inputSchema: {
    type: 'object',
    properties: {
      file: { type: 'string', description: 'Path relative to the project folder, default index.html' },
      wait_ms: { type: 'number', description: 'Milliseconds to wait after loading (default 1500, max 5000)' },
      keys: { type: 'array', items: { type: 'string' }, description: 'Keys to press one after another after loading (Playwright key names), max 50' },
      expression: { type: 'string', description: 'JavaScript expression evaluated in the page at the end; its JSON result is returned (max 4000 chars)' },
    },
  },
};

// Der eigentliche Browserlauf läuft in einem Kindprozess, damit eine Endlosschleife der Seite hart beendet werden kann.
const CHILD = `
import { createRequire } from 'module';
const require = createRequire('/opt/homebrew/lib/node_modules/');
const { chromium } = require('playwright');
const a = JSON.parse(process.argv[1]);
const out = { title: '', page_errors: [], console: [], canvases: [], text: '', key_results: 'not pressed' };
const sleep = ms => new Promise(s => setTimeout(s, ms));
const b = await chromium.launch();
try {
  const p = await b.newPage({ viewport: { width: 800, height: 900 } });
  await p.route('**/*', r => r.request().url().startsWith('file:') ? r.continue() : r.abort());
  p.on('pageerror', e => out.page_errors.length < 20 && out.page_errors.push(String(e).slice(0, 300)));
  p.on('console', m => (m.type() === 'error' || m.type() === 'warning') && out.console.length < 20 && out.console.push(m.type() + ': ' + m.text().slice(0, 300)));
  await p.goto('file://' + a.file, { timeout: 10000 });
  await sleep(a.wait);
  if (a.keys.length) { for (const k of a.keys) { await p.keyboard.press(k); await sleep(60); } out.key_results = 'pressed ' + a.keys.length + ' keys'; await sleep(300); }
  out.title = await p.title();
  out.text = (await p.evaluate(() => document.body ? document.body.innerText : '')).slice(0, 1500);
  out.canvases = await p.evaluate(() => [...document.querySelectorAll('canvas')].map(c => {
    let drawn = null;
    try { const d = c.getContext('2d')?.getImageData(0, 0, c.width, c.height).data;
      if (d) { let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 0) n++; drawn = Math.round(100 * n / (c.width * c.height)) + '% of pixels non-transparent'; } } catch (e) { drawn = 'not readable: ' + e.message; }
    return { id: c.id || null, width: c.width, height: c.height, drawn };
  }));
  if (a.expression) {
    try { out.expression_result = JSON.stringify(await p.evaluate(a.expression)).slice(0, 4000); }
    catch (e) { out.expression_error = String(e).slice(0, 500); }
  }
} finally { await b.close(); }
console.log(JSON.stringify(out));
`;

function runBrowser(args) {
  const rel = args.file || 'index.html';
  const file = path.resolve(WORK, rel);
  if (!file.startsWith(WORK + path.sep) && file !== WORK) return Promise.resolve({ error: 'file must be inside the project folder' });
  if (!fs.existsSync(file)) return Promise.resolve({ error: `file not found: ${rel}` });
  const a = { file, wait: Math.min(Math.max(+args.wait_ms || 1500, 0), 5000), keys: (args.keys || []).slice(0, 50).map(String), expression: args.expression ? String(args.expression) : '' };
  return new Promise(res => {
    const c = spawn(process.execPath, ['--input-type=module', '-e', CHILD, JSON.stringify(a)], { stdio: ['ignore', 'pipe', 'pipe'] });
    let o = '', e = '';
    c.stdout.on('data', d => o += d); c.stderr.on('data', d => e += d);
    const t = setTimeout(() => {
      c.kill('SIGKILL'); try { execSync('pkill -f chrome-headless-shell'); } catch {}
      res({ error: 'TIMEOUT: the page did not finish within 20 seconds (possible endless loop or blocking code on load). The browser was killed.' });
    }, 20000);
    c.on('close', () => { clearTimeout(t); try { res(JSON.parse(o.trim().split('\n').pop())); } catch { res({ error: 'browser failed: ' + (e || o).slice(-800) }); } });
  });
}

const rl = readline.createInterface({ input: process.stdin });
rl.on('line', async line => {
  let m; try { m = JSON.parse(line); } catch { return; }
  if (m.id === undefined) return;   // Benachrichtigungen
  if (m.method === 'initialize') return send({ jsonrpc: '2.0', id: m.id, result: { protocolVersion: m.params?.protocolVersion || '2024-11-05', capabilities: { tools: {} }, serverInfo: { name: 'bench-browser', version: '1.0' } } });
  if (m.method === 'tools/list') return send({ jsonrpc: '2.0', id: m.id, result: { tools: [TOOL] } });
  if (m.method === 'tools/call' && m.params?.name === TOOL.name) {
    CALLS++;
    if (LIMIT && CALLS > LIMIT) {
      const r = { error: CD2 ? `LIMIT: the browser check budget of ${LIMIT} calls for this task is used up. Do not call this tool again; continue without browser checks.` : `LIMIT: the browser check budget of ${LIMIT} calls for this task is used up. Do not call this tool again; finish the task with the information you have.` };
      if (LOG) fs.appendFileSync(LOG, JSON.stringify({ ts: new Date().toISOString(), ms: 0, call: CALLS, args: m.params.arguments, result: r }) + '\n');
      return send({ jsonrpc: '2.0', id: m.id, result: { content: [{ type: 'text', text: JSON.stringify(r, null, 1) }], isError: true } });
    }
    const t0 = Date.now(); const r = await runBrowser(m.params.arguments || {});
    if (LIMIT && COUNTDOWN) r.budget = `Browser check ${CALLS} of ${LIMIT} used, ${LIMIT - CALLS} left for this task.${CALLS >= LIMIT ? (CD2 ? ' No browser checks left.' : ' This was the last one: finish now.') : ''}`;
    else if (LIMIT && CALLS >= LIMIT - 4) r.notice = `Browser check ${CALLS} of ${LIMIT} for this task. ${CALLS >= LIMIT ? 'This was the last one: finish now.' : 'Only test what is still unverified, then finish.'}`;
    if (LOG) fs.appendFileSync(LOG, JSON.stringify({ ts: new Date().toISOString(), ms: Date.now() - t0, args: m.params.arguments, result: r }) + '\n');
    return send({ jsonrpc: '2.0', id: m.id, result: { content: [{ type: 'text', text: JSON.stringify(r, null, 1) }], isError: !!r.error } });
  }
  if (m.method === 'ping') return send({ jsonrpc: '2.0', id: m.id, result: {} });
  send({ jsonrpc: '2.0', id: m.id, error: { code: -32601, message: 'method not found' } });
});
