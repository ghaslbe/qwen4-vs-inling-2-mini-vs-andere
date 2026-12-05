const fs = require('fs');
const html = fs.readFileSync('/Users/USER/lmstudio-bench/stage2/runs-ext/splash_ternary-bonsai-2.5-27b-pq2_0/r2/work/index.html', 'utf8');
const m = html.match(/<script>([\s\S]*?)<\/script>/);
const js = m[1];

// --- DOM stubs ---
function noop() {}
const ctxStub = new Proxy({}, {
  get: (t, p) => {
    if (p === 'canvas') return {};
    return typeof p === 'string' ? noop : undefined;
  },
  set: () => true,
});
const canvasStub = { getContext: () => ctxStub, width: 460, height: 472 };
global.document = { getElementById: () => canvasStub };
global.window = global;
global.requestAnimationFrame = () => {};
global.performance = { now: () => Date.now() };

eval(js);

const t = global.window.gameTest;
const g = global.window.game;
let pass = 0, fail = 0;
function check(name, cond) {
  if (cond) { pass++; console.log('PASS', name); }
  else { fail++; console.log('FAIL', name); }
}

// 1. reset + next != current
t.reset();
check('reset sets score 0', g.score === 0);
check('reset sets lines 0', g.lines === 0);
check('reset sets level 0', g.level === 0);
check('not game over after reset', g.gameOver === false);
const cur = t.current();
check('current at spawn pos', !!cur && cur.type && cur.row === 0 && cur.col === 3 && cur.rot === 0);
check('next is a type', !!g.next);
check('next differs from current', g.next !== cur.type);

// 2. bag uses all 7 types over 20 spawns
const seen = new Set();
for (let i = 0; i < 20; i++) {
  seen.add(t.current().type);
  t.spawn('I');
}
check('bag uses 7 types over 20 spawns', seen.size === 7);

// 3. setBoard + spawn
const emptyBoard = Array.from({ length: 18 }, () => new Array(10).fill(null));
t.setBoard(emptyBoard);
check('setBoard clears piece', t.current() === null);
t.spawn('T');
check('spawn T at spawn pos', JSON.stringify(t.current()) === JSON.stringify({ type: 'T', rot: 0, row: 0, col: 3 }));
check('ghost returns row/col', t.ghost() && t.ghost().col === 3 && t.ghost().row >= 0);

// 4. ghost on full column (O lands at row 0 over stack of 17)
const stackBoard = Array.from({ length: 18 }, (_, r) => new Array(10).fill(null));
for (let r = 1; r < 18; r++) stackBoard[r][5] = 'X';
t.setBoard(stackBoard);
t.spawn('O');
const ghost = t.ghost();
check('ghost lands on top of stack', ghost.row === 0);
console.log('  ghost row over stack:', ghost.row);

// 5. game over on full-board spawn
const topRow = new Array(10).fill('X');
const boardWithTop = [topRow, ...Array.from({ length: 17 }, () => new Array(10).fill(null))];
t.setBoard(boardWithTop);
t.spawn('T');
check('gameOver when spawn collides', g.gameOver === true);

// 6. current() null when no piece
t.setBoard(emptyBoard);
check('current null after setBoard', t.current() === null);
check('ghost null after setBoard', t.ghost() === null);

// 7. window.game getters are live
t.spawn('O');
check('game.next reflects bag', typeof g.next === 'string');

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
