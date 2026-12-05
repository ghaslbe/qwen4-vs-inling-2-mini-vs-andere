// node test_logic.mjs <index.html> [--followup]  -> JSON with deterministic logic checks
import { createRequire } from 'module';
const require = createRequire('/opt/homebrew/lib/node_modules/');
const { chromium } = require('playwright');
const file = process.argv[2], hard2 = process.argv.includes('--hard2'), hard = hard2 || process.argv.includes('--hard'), followup = hard || process.argv.includes('--followup');
const r = { checks: {}, errors: [], details: {} };
const sleep = ms => new Promise(s => setTimeout(s, ms));
const EMPTY = () => Array.from({ length: 18 }, () => Array(10).fill(0));
let browser;
try {
  browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 800, height: 900 } });
  page.on('pageerror', e => r.errors.push(String(e).slice(0, 200)));
  page.on('console', m => { if (m.type() === 'error') r.errors.push(m.text().slice(0, 200)); });
  await page.goto('file://' + file, { timeout: 15000 });
  await sleep(800);
  const ev = (fn, arg) => Promise.race([page.evaluate(fn, arg), sleep(3000).then(() => { throw new Error('evaluate timeout'); })]);
  const key = async (k, n = 1) => { for (let i = 0; i < n; i++) { await page.keyboard.press(k); await sleep(25); } };
  const G = () => ev(() => { const g = window.game; return g ? { board: g.board, score: g.score, lines: g.lines, level: g.level, over: !!g.gameOver, hold: g.hold ?? null, next: g.next ?? null, paused: g.paused, queue: g.queue, combo: g.combo, b2b: g.b2b, lastClear: g.lastClear, stats: g.stats } : null; });
  const cur = () => ev(() => window.gameTest.current());
  const reset = async (t, board) => { await ev(() => window.gameTest.reset()); await sleep(50); if (board) await ev(b => window.gameTest.setBoard(b), board); if (t) await ev(t => window.gameTest.spawn(t), t); await sleep(50); };
  const check = async (name, fn) => { try { r.checks[name] = !!(await fn()); } catch (e) { r.checks[name] = false; r.details[name] = String(e).slice(0, 150); } };
  const cols = c => [...new Set(c.cells.map(x => x[1]))].sort((a, b) => a - b);
  const rows = c => [...new Set(c.cells.map(x => x[0]))].sort((a, b) => a - b);
  const norm = c => { const mr = Math.min(...c.cells.map(x => x[0])), mc = Math.min(...c.cells.map(x => x[1])); return c.cells.map(([a, b]) => (a - mr) + ',' + (b - mc)).sort().join(';'); };
  const clearWait = followup ? 700 : 300;

  await check('api', () => ev(() => !!window.game && !!window.gameTest && ['reset', 'setBoard', 'spawn', 'current', 'ghost'].every(f => typeof window.gameTest[f] === 'function')));
  if (!r.checks.api) throw new Error('no test api');

  await check('spawn_current', async () => { await reset('T'); const c = await cur(); return c.type === 'T' && c.cells.length === 4; });
  await check('walls', async () => {
    await reset('O'); await key('ArrowLeft', 12); const a = await cur(); await key('ArrowRight', 12); const b = await cur();
    return Math.min(...a.cells.map(x => x[1])) === 0 && Math.max(...b.cells.map(x => x[1])) === 9 && b.cells.length === 4;
  });
  await check('rotation', async () => {
    await reset('T'); const s = [norm(await cur())];
    for (let i = 0; i < 4; i++) { await key('ArrowUp'); s.push(norm(await cur())); }
    await key('z'); const ccw = norm(await cur());
    return new Set(s.slice(0, 4)).size === 4 && s[4] === s[0] && ccw === s[3];
  });
  await check('wall_kick', async () => {
    await reset('I'); await key('ArrowUp'); await key('ArrowRight', 12); const v = await cur();
    if (cols(v).length !== 1 || cols(v)[0] !== 9) return false;
    await key('ArrowUp'); const h = await cur();
    return rows(h).length === 1 && h.cells.every(([a, b]) => b >= 0 && b <= 9 && a >= 0);
  });
  await check('ghost', async () => {
    await reset('T'); const c = await cur(); const g = await ev(() => window.gameTest.ghost());
    return g && g.cells.length === 4 && Math.max(...g.cells.map(x => x[0])) === 17 && cols(g).join() === cols(c).join();
  });
  await check('single_clear_score', async () => {
    await reset('I'); const c = await cur(); const cs = cols(c);
    const b = EMPTY(); for (let x = 0; x < 10; x++) b[17][x] = cs.includes(x) ? 0 : 1;
    await ev(b => window.gameTest.setBoard(b), b); await key('Space'); await sleep(clearWait);
    const g = await G(); r.details.single = { lines: g.lines, score: g.score };
    return g.lines === 1 && g.score === 40 && g.board.flat().filter(v => v).length === 0;
  });
  const tetris = async () => {
    await ev(t => window.gameTest.spawn(t), 'I'); await key('ArrowUp'); const c = await cur(); const col = cols(c)[0];
    const b = EMPTY(); for (let y = 14; y < 18; y++) for (let x = 0; x < 10; x++) b[y][x] = x === col ? 0 : 1;
    await ev(b => window.gameTest.setBoard(b), b); await key('Space'); await sleep(clearWait);
    return G();
  };
  await check('tetris_score', async () => {
    await reset(); const g = await tetris(); r.details.tetris = { lines: g.lines, score: g.score };
    return g.lines === 4 && g.score === 1200;
  });
  await check('level_up', async () => {
    await reset(); await tetris(); await tetris(); const g = await tetris(); r.details.level = { lines: g.lines, level: g.level, score: g.score };
    return g.lines === 12 && g.level === 1;
  });
  await check('level_multiplier', async () => {
    // continue at level 1: a tetris must give 1200*2
    const before = (await G()).score; const g = await tetris(); r.details.lvlmul = g.score - before; return g.score - before === (hard ? 3900 : 2400);
  });
  await check('hold', async () => {
    await reset('T'); await key('c'); const a = await cur(); const g1 = await G();
    await key('c'); const b = await cur();
    await ev(b => window.gameTest.setBoard(b), EMPTY()); await key('Space'); await sleep(100); await key('c'); const c = await cur();
    r.details.hold = { a: a.type, hold: g1.hold, b: b.type, c: c.type };
    return g1.hold === 'T' && a.type !== undefined && b.type === a.type && c.type === 'T';
  });
  await check('seven_bag', async () => {
    await reset(); const types = [];
    for (let i = 0; i < 14; i++) { types.push((await cur()).type); await ev(b => window.gameTest.setBoard(b), EMPTY()); await key('Space'); await sleep(60); }
    r.details.bag = types.join('');
    const perm = a => a.length === 7 && new Set(a).size === 7;
    for (let k = 0; k < 7; k++) if (perm(types.slice(k, k + 7)) && perm(types.slice(k + 7, k + 14))) return true;
    return false;
  });
  await check('game_over', async () => {
    const b = EMPTY(); for (let y = 2; y < 18; y++) for (let x = 0; x < 10; x++) b[y][x] = x === (y % 10) ? 0 : 1;
    await reset('O', b); await key('Space'); await sleep(200); await key('Space'); await sleep(300);
    return (await G()).over;
  });
  await check('restart', async () => { await key('Enter'); await sleep(300); const g = await G(); return !g.over && g.score === 0; });
  if (followup) {
    await check('pause', async () => {
      await key('Enter'); await sleep(300); await key('p'); await sleep(100); const g = await G(); const a = await cur();
      await sleep(1500); await key('ArrowLeft', 2); const b = await cur(); await key('p'); await sleep(100); const g2 = await G();
      return g.paused === true && JSON.stringify(a.cells) === JSON.stringify(b.cells) && g2.paused === false;
    });
    await check('highscore', async () => {
      await reset(); await tetris(); const b = EMPTY(); for (let y = 2; y < 18; y++) for (let x = 0; x < 10; x++) b[y][x] = x === (y % 10) ? 0 : 1;
      await ev(b => window.gameTest.setBoard(b), b); await key('Space'); await sleep(200); await key('Space'); await sleep(400);
      const hs = await ev(() => localStorage.getItem('highscore')); r.details.highscore = hs; return Number(hs) >= 1200;
    });
  }

  if (hard) {
    const T = ['I','O','T','S','Z','J','L'];
    await check('queue', async () => {
      await reset(); await ev(b => window.gameTest.setBoard(b), EMPTY()); const g = await G();
      if (!Array.isArray(g.queue) || g.queue.length !== 5 || !g.queue.every(x => T.includes(x)) || g.next !== g.queue[0]) return false;
      await key('Space'); await sleep(100); const g2 = await G(); const c = await cur();
      r.details.queue = { q1: g.queue.join(''), q2: (g2.queue || []).join(''), cur: c.type };
      return c.type === g.queue[0] && g2.queue.slice(0, 4).join() === g.queue.slice(1).join() && g2.next === g2.queue[0];
    });
    await check('combo', async () => {
      const b = EMPTY(); for (const y of [16, 17]) for (let x = 4; x < 10; x++) b[y][x] = 1;
      await reset(null, b);
      await ev(t => window.gameTest.spawn(t), 'I'); await key('ArrowLeft', 12); await key('Space'); await sleep(clearWait);
      const g1 = await G();
      await ev(t => window.gameTest.spawn(t), 'I'); await key('ArrowLeft', 12); await key('Space'); await sleep(clearWait);
      const g2 = await G();
      await ev(t => window.gameTest.spawn(t), 'O'); await key('Space'); await sleep(200);
      const g3 = await G();
      r.details.combo = [g1.score, g1.combo, g2.score, g2.combo, g3.combo, g1.lastClear];
      return g1.score === 40 && g1.combo === 0 && g1.lastClear === 'single' && g2.score === 130 && g2.combo === 1 && g3.combo === -1 && g3.lastClear === null;
    });
    await check('back_to_back', async () => {
      await reset(); const g1 = await tetris(); const g2 = await tetris();
      r.details.b2b = [g1.score, g1.b2b, g2.score, g2.b2b, g2.lastClear];
      return g1.score === 1200 && g2.score === 3050 && g2.b2b === true && g2.lastClear === 'tetris';
    });
    await check('tspin_double', async () => {
      const b = EMPTY(); for (let x = 0; x < 10; x++) { if (x !== 4) b[17][x] = 1; if (x < 3 || x > 5) b[16][x] = 1; } b[15][3] = 1;
      await reset('T', b); await key('ArrowUp'); let c = await cur();
      const cnt = {}; c.cells.forEach(([, x]) => cnt[x] = (cnt[x] || 0) + 1);
      const stem = Number(Object.keys(cnt).find(k => cnt[k] === 3));
      if (stem < 4) await key('ArrowRight', 4 - stem); else if (stem > 4) await key('ArrowLeft', stem - 4);
      c = await cur(); const down = 17 - Math.max(...c.cells.map(x => x[0])); await key('ArrowDown', down);
      await key('ArrowUp'); await key('Space'); await sleep(clearWait); const g = await G();
      r.details.tspin = { score: g.score, lines: g.lines, last: g.lastClear, filled: g.board.flat().filter(v => v).length };
      return g.score === 1200 && g.lines === 2 && g.lastClear === 'tspin-double' && g.board.flat().filter(v => v).length === 1 && g.board[17][3];
    });
    await check('garbage', async () => {
      const b = EMPTY(); b[17][0] = 1; await reset(null, b);
      await ev(() => window.gameTest.addGarbage(2)); await sleep(100); const g = await G();
      const cntRow = y => g.board[y].filter(v => v).length;
      r.details.garbage = g.board.slice(14).map(r => r.map(v => v ? 1 : 0).join(''));
      return cntRow(17) === 9 && cntRow(16) === 9 && !!g.board[15][0] && cntRow(15) === 1 && g.board.slice(0, 16).flat().filter(v => v).length === 1;
    });
  }

  if (hard2) {
    const snap = async () => { const g = await G(); const c = await cur(); return JSON.stringify([g.board, g.score, g.lines, g.level, g.combo, g.b2b, g.hold, g.queue, c.type]); };
    const seq = async n => { await ev(n => window.gameTest.seed(n), n); await ev(b => window.gameTest.setBoard(b), EMPTY()); const out = [];
      for (let i = 0; i < 14; i++) { out.push((await cur()).type); await ev(b => window.gameTest.setBoard(b), EMPTY()); await key('Space'); await sleep(40); } return out.join(''); };
    await check('seed', async () => { const a = await seq(42), b = await seq(42), c = await seq(7); r.details.seed = [a, b, c]; return a === b && a !== c; });
    await check('undo', async () => {
      await ev(n => window.gameTest.seed(n), 5); const g0 = await tetris(); await sleep(50);
      await ev(() => window.gameTest.undo()); await sleep(100); const g = await G(); const c = await cur();
      r.details.undo = { before: g0.score, after: g.score, lines: g.lines, cur: c.type, filled: g.board.flat().filter(v => v).length };
      return g0.score === 1200 && g.score === 0 && g.lines === 0 && c.type === 'I' && g.board.flat().filter(v => v).length === 36 && g.combo === -1;
    });
    await check('save_load', async () => {
      await ev(n => window.gameTest.seed(n), 9); await ev(b => window.gameTest.setBoard(b), EMPTY());
      await key('Space'); await sleep(60); await key('Space'); await sleep(60); await key('c'); await sleep(40);
      const s0 = await snap(); const sv = await ev(() => window.gameTest.save());
      await key('Space'); await sleep(60); await key('Space'); await sleep(60); const s1 = await snap();
      await ev(s => window.gameTest.load(s), sv); await sleep(100); const s2 = await snap();
      r.details.save = { str: typeof sv === 'string', same: s0 === s2, changed: s0 !== s1 };
      JSON.parse(sv); return typeof sv === 'string' && s0 !== s1 && s0 === s2;
    });
    await check('bot_tetris', async () => {
      const b = EMPTY(); for (let y = 14; y < 18; y++) for (let x = 0; x < 9; x++) b[y][x] = 1;
      await reset('I', b); const bm = await ev(() => window.gameTest.bestMove()); await ev(() => window.gameTest.playBest()); await sleep(clearWait);
      const g = await G(); r.details.bot_tetris = { bm, lines: g.lines, score: g.score };
      return bm && bm.lines === 4 && bm.x === 9 && g.lines === 4 && g.score === 1200;
    });
    await check('bot_fit', async () => {
      const b = EMPTY(); for (let x = 2; x < 10; x++) b[17][x] = 1;
      await reset('O', b); const bm = await ev(() => window.gameTest.bestMove()); await ev(() => window.gameTest.playBest()); await sleep(clearWait);
      const g = await G(); r.details.bot_fit = { bm, lines: g.lines, row17: g.board[17].join('') };
      return bm && bm.x === 0 && bm.lines === 1 && g.lines === 1 && g.board[17][0] && g.board[17][1] && g.board[17].filter(v => v).length === 2;
    });
    await check('autoplay', async () => {
      await ev(n => window.gameTest.seed(n), 1); const p0 = ((await G()).stats || {}).placed;
      await ev(() => window.gameTest.autoplay(40)); await sleep(200); const g = await G();
      r.details.autoplay = { p0, placed: (g.stats || {}).placed, lines: g.lines, over: g.over, score: g.score };
      return p0 === 0 && g.stats.placed === 40 && !g.over && g.lines >= 8;
    });
    await check('rot180', async () => {
      await reset('T'); await key('ArrowUp'); await key('ArrowUp'); const a = await cur();
      await reset('T'); await key('a'); const b = await cur(); await reset('T'); const s = await cur();
      return JSON.stringify(a.cells.slice().sort()) === JSON.stringify(b.cells.slice().sort()) && norm(b) !== norm(s);
    });
    await check('stats', async () => {
      await reset(); await tetris(); await tetris(); const g = await G(); r.details.stats = g.stats;
      return g.stats && g.stats.placed === 2 && g.stats.tetrises === 2 && g.stats.tspins === 0 && g.stats.maxCombo === 1;
    });
  }
  await page.screenshot({ path: file.replace(/index\.html$/, hard2 ? 'logic-d.png' : hard ? 'logic-c.png' : followup ? 'logic-b.png' : 'logic-a.png') });
} catch (e) { r.errors.push('HARNESS: ' + String(e).slice(0, 200)); }
finally { if (browser) await browser.close(); }
r.checks.no_js_errors = !r.errors.length && !!r.checks.api;
r.passed = Object.values(r.checks).filter(Boolean).length;
r.total = 15 + (followup ? 2 : 0) + (hard ? 5 : 0) + (hard2 ? 8 : 0);
console.log(JSON.stringify(r));
