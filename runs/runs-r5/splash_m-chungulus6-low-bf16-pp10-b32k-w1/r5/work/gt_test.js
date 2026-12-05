var fs = require('fs');
var vm = require('vm');
var lines = fs.readFileSync(__dirname + '/index.html', 'utf8').split('\n');
var code = lines.slice(27, 404).join('\n');
fs.writeFileSync(__dirname + '/gt_script.js', code);

var ctxStub = {
  fillRect: function () {}, strokeRect: function () {}, fillText: function () {},
  strokeStyle: '', fillStyle: '', lineWidth: 0, font: '', textBaseline: '',
  textAlign: '', globalAlpha: 1
};
var canvas = { getContext: function () { return ctxStub; }, width: 0, height: 0 };
var win = {};
var keyHandler = null;
var sandbox = {
  window: win,
  document: { getElementById: function () { return canvas; }, addEventListener: function (ev, fn) { if (ev === 'keydown') keyHandler = fn; } },
  performance: { now: function () { return 0; } },
  requestAnimationFrame: function () {},
  console: console, Math: Math, Object: Object, Array: Array
};
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(code, sandbox, { filename: 'gt_script.js' });

function assert(name, cond) {
  console.log((cond ? 'PASS' : 'FAIL') + ' ' + name);
  if (!cond) process.exitCode = 1;
}

var TYPES = ['I', 'O', 'T', 'S', 'Z', 'J', 'L'];
var gt = win.gameTest;
assert('window.gameTest exists', !!gt);
gt.reset();
var b = win.game.board;
assert('board is 18x10', b.length === 18 && b.every(function (r) { return r.length === 10; }));
assert('board all zeros', b.every(function (r) { return r.every(function (v) { return v === 0; }); }));
var cur = gt.current();
assert('current has valid type', !!cur.type && TYPES.indexOf(cur.type) >= 0);
assert('current cells length 4', cur.cells.length === 4);
assert('ghost cells length 4', gt.ghost().cells.length === 4);
gt.spawn('T');
assert('spawn T -> current.type T', gt.current().type === 'T');
var testBoard = [];
for (var r = 0; r < 18; r++) { var row = new Array(10).fill(0); if (r === 17) for (var c = 0; c < 10; c += 2) row[c] = 1; testBoard.push(row); }
gt.setBoard(testBoard);
var okSet = true;
for (r = 0; r < 18; r++) for (c = 0; c < 10; c++) if (win.game.board[r][c] !== testBoard[r][c]) okSet = false;
assert('setBoard applied', okSet);

gt.reset();
keyHandler({ key: 'c', repeat: false, preventDefault: function () {} });
var held = win.game.hold;
assert('hold stores a piece after pressing c', typeof held === 'string' && TYPES.indexOf(held) >= 0);
var curAfterHold = gt.current().type;
keyHandler({ key: 'c', repeat: false, preventDefault: function () {} });
assert('double hold is gated by holdUsed', win.game.hold === held && gt.current().type === curAfterHold);
keyHandler({ key: ' ', repeat: false, preventDefault: function () {} });
var curBeforeSwap = gt.current().type;
keyHandler({ key: 'c', repeat: false, preventDefault: function () {} });
assert('hold swaps current with held piece', gt.current().type === held && win.game.hold === curBeforeSwap);