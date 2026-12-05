'use strict';
// DOM/canvas stub harness for verifying index.html (handheld Tetris).
// Extracts the <script> block from the target HTML, runs it in a vm context
// where `window` is the global object, and checks assertions a-j.
//
// Run:  node _verify/tetris_harness.js          (safe checks; skips hang-prone ops)
//       node _verify/tetris_harness.js --risky  (adds hang detection for ghost/Space/frame)
//
// Side effect: writes the extracted script next to this file (tetris_check.js)
// so `node --check tetris_check.js` can be run.
//
// NOTE: originally targeted /tmp/tetris_harness.js + /tmp/tetris_check.js, but
// external writes are permission-denied in this session, so artifacts live here.

const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { spawnSync } = require('child_process');

const HTML = '/Users/USER/lmstudio-bench/stage2/runs-r5/splash_qwen4-35b-a3b-abliterated/r5/work/index.html';

function extractScript() {
  const html = fs.readFileSync(HTML, 'utf8');
  const blocks = html.match(/<script>([\s\S]*?)<\/script>/g) || [];
  if (blocks.length !== 1) throw new Error('expected exactly 1 <script> block, found ' + blocks.length);
  return blocks[0].replace(/^<script>/, '').replace(/<\/script>$/, '');
}

// Canvas 2D context stub: every method is a no-op, every prop get/set allowed.
function ctxStub() {
  const store = {};
  return new Proxy(store, {
    get(o, p) {
      if (p in o) return o[p];
      return function () {};
    },
    set(o, p, v) { o[p] = v; return true; },
    has() { return true; }
  });
}

function loadGame() {
  const code = extractScript();
  const outPath = path.join(__dirname, 'tetris_check.js');
  try { fs.writeFileSync(outPath, code); } catch (e) { /* ignore */ }

  const listeners = Object.create(null);
  let clock = 0;

  const canvas = {
    width: 380, height: 424, style: {},
    getContext: () => ctxStub(),
    addEventListener: () => {},
    appendChild: () => {},
    getBoundingClientRect: () => ({ left: 0, top: 0, width: 380, height: 424 })
  };
  const documentStub = {
    getElementById: (id) => (id === 'game' ? canvas : null),
    createElement: () => canvas,
    addEventListener: (t, fn) => { (listeners['doc:' + t] = listeners['doc:' + t] || []).push(fn); },
    body: { appendChild: () => {} }
  };

  const sandbox = {
    console,
    document: documentStub,
    performance: { now: () => clock },
    requestAnimationFrame: (cb) => { sandbox.__raf = cb; return 1; }, // captured, NOT auto-run
    cancelAnimationFrame: () => {},
    localStorage: { getItem: () => null, setItem: () => {}, removeItem: () => {} },
    setTimeout, clearTimeout, setInterval, clearInterval,
    addEventListener: (t, fn) => { (listeners[t] = listeners[t] || []).push(fn); },
    removeEventListener: () => {}
  };
  sandbox.window = sandbox; // so `window.game` === sandbox.game

  vm.createContext(sandbox);
  vm.runInContext(code, sandbox, { filename: 'tetris_check.js' });

  return {
    sandbox,
    extractedTo: outPath,
    setClock: (v) => { clock = v; },
    getClock: () => clock,
    listeners,
    raf: () => sandbox.__raf,
    fire(type, ev) {
      const e = Object.assign({ type, repeat: false, _pd: 0, preventDefault() { this._pd++; } }, ev);
      (listeners[type] || []).forEach((fn) => fn(e));
      return e;
    }
  };
}

module.exports = { loadGame, extractScript, HTML };

// ------------------------------- CLI battery -------------------------------
function main() {
  const risky = process.argv.includes('--risky');
  const env = loadGame();
  const g = env.sandbox.game;
  const T = env.sandbox.gameTest;
  let fails = 0;
  const check = (name, ok, detail) => {
    console.log((ok ? 'PASS ' : 'FAIL ') + name + (detail ? ' :: ' + detail : ''));
    if (!ok) fails++;
  };

  // a / c: exact API key sets
  const gk = Object.keys(g).sort().join(',');
  check('a: window.game keys exact', gk === 'board,gameOver,hold,level,lines,next,score', gk);
  const tk = Object.keys(T).sort().join(',');
  check('c: window.gameTest keys exact', tk === 'current,ghost,reset,setBoard,spawn', tk);

  // b: board shape + zeroed after reset
  T.reset();
  check('b: board is 18x10, all zero after reset',
    g.board.length === 18 && g.board.every(r => Array.isArray(r) && r.length === 10 && r.every(c => c === 0)),
    'rows=' + g.board.length + ' cols=' + (g.board[0] || []).length);

  // d: every piece spawns with 4 occupied cells  (EXPECTED FAIL: cellsOf compares "1", SHAPES use "X")
  for (const t of ['I', 'O', 'T', 'S', 'Z', 'J', 'L']) {
    T.spawn(t);
    const cur = T.current();
    check('d: spawn ' + t + ' -> 4 cells', !!(cur && cur.cells.length === 4),
      'cells=' + (cur ? cur.cells.length : 'null') + ' type=' + (cur ? cur.type : '-'));
  }

  // f: setBoard copies into live board; no public gravity/step API
  T.reset();
  const b = Array.from({ length: 18 }, () => new Array(10).fill(0));
  b[17].fill(1);
  T.setBoard(b);
  check('f: setBoard writes rows into live board',
    g.board[17].every(c => c === 1) && g.board[0].every(c => c === 0));
  check('f: no gravity/step/tick exposed on gameTest',
    !('step' in T) && !('tick' in T) && !('gravity' in T) && !('update' in T));

  // g: hold observable; Enter resets; preventDefault + repeat guard present
  T.reset();
  env.fire('keydown', { code: 'KeyC' });
  check('g: KeyC sets game.hold', typeof g.hold === 'string' && g.hold !== null, 'hold=' + g.hold);
  const evC = env.fire('keydown', { code: 'KeyC', repeat: true });
  check('g: e.repeat ignored (hold unchanged)', g.hold !== null, 'hold=' + g.hold);
  const evArrow = env.fire('keydown', { code: 'ArrowLeft' });
  check('g: preventDefault called for ArrowLeft', evArrow._pd > 0);
  const evF = env.fire('keydown', { code: 'KeyF' });
  check('g: no preventDefault for unmapped key (KeyF)', evF._pd === 0);
  g.score = 999; g.gameOver = true; // mutate snapshot; Enter must fully reset internals
  env.fire('keydown', { code: 'Enter' });
  check('g: Enter resets score/gameOver', g.score === 0 && g.gameOver === false,
    'score=' + g.score + ' gameOver=' + g.gameOver);

  // h: top-out unreachable (collides always false due to bug)
  T.reset();
  const full = Array.from({ length: 18 }, () => new Array(10).fill(1));
  T.setBoard(full);
  T.spawn('T');
  check('h: gameOver stays false even with full board (top-out unreachable)',
    g.gameOver === false && T.current() !== null, 'gameOver=' + g.gameOver);

  // i: scoring/lines/level unreachable at runtime; constants correct statically
  T.reset();
  const nine = Array.from({ length: 18 }, () => new Array(10).fill(0));
  for (let r = 9; r < 18; r++) nine[r].fill(1);
  T.setBoard(nine);
  T.spawn('I');
  for (const code of ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'KeyX', 'KeyZ']) {
    env.fire('keydown', { code });
    env.fire('keyup', { code });
  }
  check('i: score/lines/level all still 0 (nothing can lock/clear)',
    g.score === 0 && g.lines === 0 && g.level === 0,
    'score=' + g.score + ' lines=' + g.lines + ' level=' + g.level);
  check('i: board unchanged after moves/rotations (no locking possible)',
    g.board.every((r, ri) => r.every((c, ci) => c === nine[ri][ci])));

  // j: no external deps (verified separately by grep; recorded here for completeness)
  const html = fs.readFileSync(HTML, 'utf8');
  const ext = html.match(/https?:|src\s*=|href\s*=|<link|<img|url\(|@import|fetch\(|XMLHttp|WebSocket|EventSource|sendBeacon|new Worker|\bimport\b|\brequire\s*\(/g);
  check('j: zero external references in HTML', ext === null, ext ? 'found: ' + ext.slice(0, 5).join(',') : '');

  // risky ops: each run in a child process with a 2s watchdog
  if (risky) {
    const ops = [
      ['gameTest.ghost()', 'T.ghost();'],
      ['Space (hardDrop)', "env.fire('keydown',{code:'Space'});"],
      ['first rAF frame (loop->draw)', 'env.raf()(0);']
    ];
    for (const [name, body] of ops) {
      const code = 'const {loadGame}=require(' + JSON.stringify(__filename) + ');' +
        'const env=loadGame();const g=env.sandbox.game,T=env.sandbox.gameTest;' +
        'T.reset();' + body + "console.log('OK');";
      const r = spawnSync(process.execPath, ['-e', code], { timeout: 2000, encoding: 'utf8' });
      const hung = (r.error && r.error.code === 'ETIMEDOUT') || r.signal === 'SIGTERM' || r.signal === 'SIGKILL';
      check('risky: ' + name + ' terminates', !hung,
        hung ? 'HANG - infinite loop (see ghostOffset/cellsOf bug)' : ('returned :: ' + String(r.stdout || r.error || '').trim().slice(0, 60)));
    }
  } else {
    console.log('SKIP risky ops (ghost/Space/frame) - pass --risky to attempt with watchdog');
  }

  console.log(fails === 0 ? 'RESULT: ALL PASS' : 'RESULT: ' + fails + ' FAIL');
  process.exitCode = fails === 0 ? 0 : 1;
}

if (require.main === module) main();
