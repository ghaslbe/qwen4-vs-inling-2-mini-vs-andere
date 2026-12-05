'use strict';
const fs = require('fs');

const FILE = '/Users/USER/lmstudio-bench/stage2/runs-r5/splash_tune-t11-oq4e-high-kv16-pp10-b32k/r5/work/index.html';
const html = fs.readFileSync(FILE, 'utf8');
const m = html.match(/<script>([\s\S]*?)<\/script>/);
if (!m) { console.log('FAIL: no <script> block'); process.exit(1); }
const src = m[1];

const ctxStub = new Proxy({}, {
  get() { return function () {}; },
  set() { return true; }
});
const canvasStub = { width: 360, height: 392, getContext: function () { return ctxStub; } };

const listeners = {};
global.window = global;
global.document = { getElementById: function () { return canvasStub; } };
global.addEventListener = function (type, fn) { listeners[type] = fn; };
global.requestAnimationFrame = function () {};

try {
  (0, eval)(src);
} catch (e) {
  console.log('FAIL: script threw: ' + e.message);
  process.exit(1);
}

let failures = 0;
function check(name, cond, extra) {
  if (cond) { console.log('PASS: ' + name); }
  else { failures++; console.log('FAIL: ' + name + (extra ? ' -> ' + extra : '')); }
}
function key(code) {
  listeners['keydown']({ code: code, repeat: false, preventDefault: function () {} });
}
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

const g = global.game, gt = global.gameTest;

check('window.game exists', !!g);
check('window.gameTest exists', !!gt);

gt.reset();
check('board is 18x10', g.board.length === 18 && g.board.every(r => r.length === 10));
check('board empty after reset', g.board.every(r => r.every(v => v === 0)));
check('score/lines/level reset', g.score === 0 && g.lines === 0 && g.level === 0);
check('gameOver false', g.gameOver === false);
check('current exists after reset', !!gt.current().type);
check('next is a valid type', ['I','O','T','S','Z','J','L'].indexOf(g.next) !== -1);

const copied = g.board;
copied[0][0] = 9;
check('board getter returns a copy', g.board[0][0] === 0);

gt.reset(); gt.spawn('T');
check('T spawn cells', eq(gt.current().cells, [[0,4],[1,3],[1,4],[1,5]]), JSON.stringify(gt.current().cells));

check('T ghost on empty board', eq(gt.ghost().cells, [[16,4],[17,3],[17,4],[17,5]]), JSON.stringify(gt.ghost().cells));

gt.reset();
const b1 = [];
for (let r = 0; r < 18; r++) b1.push(new Array(10).fill(0));
b1[17] = [1,1,1,0,0,0,1,1,1,1];
gt.setBoard(b1);
gt.spawn('T');
key('Space');
check('single clear scores 40', g.score === 40, 'score=' + g.score);
check('single clear counts 1 line', g.lines === 1);
check('row above cleared area intact', g.board[16].every(v => v === 0));
check('T top cell shifted to (17,4)', g.board[17][4] === 3 && g.board[17].filter(v => v !== 0).length === 1, JSON.stringify(g.board[17]));

gt.reset();
const b2 = [];
for (let r = 0; r < 18; r++) b2.push(new Array(10).fill(0));
b2[16] = [1,1,1,1,0,0,1,1,1,1];
b2[17] = [1,1,1,1,0,0,1,1,1,1];
gt.setBoard(b2);
gt.spawn('O');
check('O ghost bottom at row 17', eq(gt.ghost().cells, [[16,4],[16,5],[17,4],[17,5]]), JSON.stringify(gt.ghost().cells));
key('Space');
check('double clear scores 100', g.score === 100, 'score=' + g.score);
check('double clear counts 2 lines', g.lines === 2);
check('rows 16+17 cleared', g.board[16].every(v => v === 0) && g.board[17].every(v => v === 0));

gt.reset();
const firstType = gt.current().type;
key('KeyC');
check('hold stores first piece', g.hold === firstType, 'hold=' + g.hold + ' expected=' + firstType);
const afterFirst = gt.current().type;
key('KeyC');
check('second hold in same turn ignored', g.hold === firstType && gt.current().type === afterFirst);

gt.reset(); gt.spawn('T');
key('KeyX'); key('KeyX');
check('T after two CW rotations', eq(gt.current().cells, [[1,3],[1,4],[1,5],[2,4]]), JSON.stringify(gt.current().cells));

gt.reset(); gt.spawn('I');
check('I stays at row 1 without gravity', eq(gt.current().cells, [[1,3],[1,4],[1,5],[1,6]]), JSON.stringify(gt.current().cells));

gt.reset();
const b3 = [];
for (let r = 0; r < 18; r++) b3.push(new Array(10).fill(r <= 1 ? 1 : 0));
gt.setBoard(b3);
gt.spawn('T');
check('gameOver when spawn is blocked', g.gameOver === true);

key('Enter');
check('Enter restarts the game', g.gameOver === false && g.score === 0 && g.lines === 0 && !!gt.current().type);

console.log(failures === 0 ? 'ALL TESTS PASSED' : failures + ' TEST(S) FAILED');
process.exit(failures === 0 ? 0 : 1);