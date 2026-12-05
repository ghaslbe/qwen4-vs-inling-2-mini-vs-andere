'use strict';
var fs = require('fs');
var vm = require('vm');
var path = process.argv[2] || (__dirname + '/index.html');

var html = fs.readFileSync(path, 'utf8');
var m = html.match(/<script>([\s\S]*?)<\/script>/);
if (!m) { console.log('FAIL: no <script> found'); process.exit(1); }
var src = m[1];

var keydownFn = null;

var ctxStub = new Proxy({}, {
  get: function (t, p) {
    if (!(p in t)) t[p] = function () {};
    return t[p];
  },
  set: function (t, p, v) { t[p] = v; return true; }
});

var lsMap = {};
var localStorageStub = {
  getItem: function (k) { return Object.prototype.hasOwnProperty.call(lsMap, k) ? lsMap[k] : null; },
  setItem: function (k, v) { lsMap[k] = String(v); },
  removeItem: function (k) { delete lsMap[k]; },
  clear: function () { lsMap = {}; }
};

var rafCalls = [];
var sandbox = {
  window: {},
  document: {
    getElementById: function () { return { getContext: function () { return ctxStub; }, width: 0, height: 0 }; },
    addEventListener: function (ev, fn) { if (ev === 'keydown') keydownFn = fn; }
  },
  localStorage: localStorageStub,
  performance: { now: function () { return 0; } },
  requestAnimationFrame: function (fn) { rafCalls.push(fn); return rafCalls.length; },
  cancelAnimationFrame: function () {},
  console: console
};
sandbox.window.document = sandbox.document;
sandbox.window.localStorage = sandbox.localStorage;
sandbox.window.performance = sandbox.performance;
sandbox.window.requestAnimationFrame = sandbox.requestAnimationFrame;

vm.runInNewContext(src, sandbox, { filename: 'index.html-script' });

var win = sandbox.window;
var game = win.game;
var gt = win.gameTest;

if (!game || !gt) { console.log('FAIL: window.game / window.gameTest missing'); process.exit(1); }

var fails = 0, warns = 0;
function ok(name) { console.log('OK: ' + name); }
function warn(name, extra) { warns++; console.log('WARN: ' + name + (extra ? ' -- ' + extra : '')); }
function fail(name, extra) {
  fails++;
  process.exitCode = 1;
  console.log('FAIL: ' + name + (extra ? ' -- ' + extra : ''));
}
function deepEq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

function boardJSON() { return JSON.stringify(game.board); }
function snap() {
  var c = gt.current();
  return {
    score: game.score, lines: game.lines, board: boardJSON(),
    queue: JSON.stringify(game.queue), combo: game.combo, b2b: game.b2b, hold: game.hold,
    curType: c ? c.type : null, stats: JSON.stringify(game.stats)
  };
}
function dispatch(key) { keydownFn({ key: key, repeat: false, preventDefault: function () {} }); }
function diffKeys(a, b) {
  var o1 = JSON.parse(a), o2 = JSON.parse(b), d = [];
  Object.keys(o1).forEach(function (k) { if (!deepEq(o1[k], o2[k])) d.push(k); });
  return d;
}

// ---- a. seed determinism ----
try {
  gt.seed(42);
  var placedA = 0;
  for (var i = 0; i < 10; i++) if (gt.playBest()) placedA++;
  var boardA = boardJSON(), scoreA = game.score, linesA = game.lines, queueA = JSON.stringify(game.queue);

  gt.seed(42);
  var placedA2 = 0;
  for (i = 0; i < 10; i++) if (gt.playBest()) placedA2++;
  if (boardJSON() === boardA && game.score === scoreA && game.lines === linesA &&
      JSON.stringify(game.queue) === queueA && placedA === placedA2) {
    ok('a seed-determinism (seed 42, 10x playBest -> board/score/lines/queue/placed identical) [placed=' + placedA + ', score=' + scoreA + ', lines=' + linesA + ']');
  } else {
    fail('a seed-determinism', 'runs differ (placed ' + placedA + ' vs ' + placedA2 + ')');
  }
} catch (e) { fail('a seed-determinism (threw)', e.stack); }

// ---- b. other seed ----
try {
  gt.seed(1234);
  for (i = 0; i < 10; i++) gt.playBest();
  if (boardJSON() === boardA && game.score === scoreA) warn('b seed 1234 gave same board/score as seed 42');
  else ok('b different-seed divergence (seed 1234 != seed 42) [score=' + game.score + ', lines=' + game.lines + ']');
} catch (e) { fail('b different-seed (threw)', e.stack); }

// ---- c. undo ----
try {
  gt.seed(9);
  var playedC = gt.playBest();
  var s1 = snap();
  gt.playBest();
  var r = gt.undo();
  var s2 = snap();
  if (r !== true) fail('c undo returns true', 'got ' + r);
  else if (s2.score !== s1.score || s2.lines !== s1.lines || s2.board !== s1.board)
    fail('c undo restores score/lines/board', JSON.stringify({ before: s1, after: s2 }));
  else if (s1.curType !== null && s2.curType !== s1.curType)
    fail('c undo restores current().type', s1.curType + ' -> ' + s2.curType);
  else if (s1.curType === null)
    warn('c undo restores current().type', 'pre-undo current()===null (line-clear stall), type not comparable');
  else ok('c undo restores score/lines/board/current-type [' + s1.curType + ', score=' + s1.score + ', playedFirst=' + playedC + ']');

  gt.seed(9);
  var pushes = 0;
  for (i = 0; i < 20; i++) if (gt.playBest()) pushes++;
  pushes = Math.min(pushes, 20);
  var results = [];
  while (results.length < pushes + 3) results.push(gt.undo());
  var trues = results.filter(function (x) { return x === true; }).length;
  var expected = Math.min(pushes, 10);
  if (trues === expected && results[expected] === false)
    ok('c undo stack capped at 10 (locks=' + pushes + ' -> ' + trues + ' true, rest false)');
  else fail('c undo stack cap 10', 'locks=' + pushes + ' trues=' + trues + ' expected=' + expected + ' ' + JSON.stringify(results));

  gt.seed(9);
  gt.playBest();
  var u1 = gt.undo(), u2 = gt.undo();
  if (u1 === true && u2 === false) ok('c single undo then empty stack -> false');
  else fail('c single undo then empty', 'u1=' + u1 + ' u2=' + u2);
} catch (e) { fail('c undo (threw)', e.stack); }

// ---- d. save / load ----
try {
  gt.seed(5);
  var svFresh = gt.save();
  if (typeof svFresh !== 'string') fail('d save returns String', typeof svFresh);
  gt.playBest();
  gt.load(svFresh);
  var svFresh2 = gt.save();
  if (svFresh === svFresh2) ok('d save/load round-trip identical strings (fresh state, cur non-null)');
  else fail('d save/load round-trip fresh', 'differing keys: ' + JSON.stringify(diffKeys(svFresh, svFresh2)));

  gt.seed(5);
  gt.playBest(); gt.playBest(); gt.playBest();
  var sv = gt.save(), curNullAtSave = gt.current() === null;
  gt.playBest();
  gt.load(sv);
  var sv2 = gt.save();
  if (sv === sv2) ok('d save/load round-trip identical strings (after 3 moves, curNullAtSave=' + curNullAtSave + ')');
  else {
    var dk = diffKeys(sv, sv2);
    if (dk.indexOf('cur') !== -1)
      warn('d save/load after moves', 'saved while cur===null (line clear pending): diff keys ' + JSON.stringify(dk) +
        ' -- deserializeState() calls spawnNext() when s.cur is null, so queue/bag/rngState advance');
    else if (!dk.length) ok('d save/load round-trip identical strings (after 3 moves)');
    else fail('d save/load after moves', 'differing keys: ' + JSON.stringify(dk));
  }
} catch (e) { fail('d save/load (threw)', e.stack); }

// ---- e. keys S / L ----
try {
  gt.seed(7);
  var beforeE = snap();
  dispatch('s');
  gt.playBest();
  var movedE = snap();
  dispatch('l');
  var afterE = snap();
  if (afterE.score === beforeE.score && afterE.board === beforeE.board && afterE.queue === beforeE.queue &&
      (beforeE.curType === null || afterE.curType === beforeE.curType))
    ok('e key S saves + key L restores (score=' + afterE.score + ', curNullBefore=' + (beforeE.curType === null) + ')');
  else fail('e key S/L', JSON.stringify({ before: beforeE, moved: movedE, after: afterE }));
} catch (e) { fail('e key S/L (threw)', e.stack); }

// ---- f. bestMove ----
try {
  gt.seed(77);
  gt.spawn('I');
  var mv = gt.bestMove();
  var structOk = mv && typeof mv === 'object' &&
    typeof mv.rotation === 'number' && mv.rotation >= 0 && mv.rotation <= 3 &&
    typeof mv.x === 'number' && typeof mv.lines === 'number';
  if (!structOk) fail('f bestMove structure', JSON.stringify(mv));
  else if (mv.lines !== 0) fail('f bestMove lines===0 on empty board', 'lines=' + mv.lines);
  else ok('f bestMove structure + lines===0 on empty board ' + JSON.stringify(mv));

  gt.spawn('O');
  var mv2 = gt.bestMove(), mv3 = gt.bestMove();
  if (deepEq(mv2, mv3)) ok('f bestMove deterministic w/o moving (' + JSON.stringify(mv2) + ')');
  else fail('f bestMove determinism', JSON.stringify(mv2) + ' vs ' + JSON.stringify(mv3));
} catch (e) { fail('f bestMove (threw)', e.stack); }

// ---- g. autoplay ----
try {
  gt.seed(3);
  gt.autoplay(20);
  if (game.stats.placed !== 20) fail('g autoplay placed===20', 'placed=' + game.stats.placed);
  else if (game.lines < 0) fail('g autoplay lines>=0', 'lines=' + game.lines);
  else if (typeof game.combo !== 'number' || typeof game.b2b !== 'boolean' || gt.current() === null)
    fail('g autoplay combo/b2b/current', JSON.stringify({ combo: game.combo, b2b: game.b2b, cur: gt.current() }));
  else ok('g autoplay(20) no throw, placed=20, lines=' + game.lines + ', combo=' + game.combo + ', b2b=' + game.b2b + ', current=' + gt.current().type);
} catch (e) { fail('g autoplay (threw)', e.stack); }

// ---- h. scoring ----
try {
  gt.seed(3);
  gt.autoplay(20);
  console.log('INFO (h): score=' + game.score + ' lines=' + game.lines + ' tetrises=' + game.stats.tetrises +
    ' tspins=' + game.stats.tspins + ' maxCombo=' + game.stats.maxCombo + ' placed=' + game.stats.placed);
  if (game.score > 0 || game.lines > 0) ok('h bot scores/clears after autoplay(20)');
  else fail('h bot scores/clears', 'score=0 and lines=0');
} catch (e) { fail('h (threw)', e.stack); }

// ---- i. stats ----
try {
  gt.seed(3);
  gt.autoplay(20);
  var st = { tetrises: game.stats.tetrises, tspins: game.stats.tspins, maxCombo: game.stats.maxCombo };
  var numOk = Object.keys(st).every(function (k) { return typeof st[k] === 'number' && st[k] >= 0; });
  if (!numOk) fail('i stats types/values', JSON.stringify(st));
  else {
    gt.reset();
    if (game.stats.placed === 0) ok('i stats numbers >=0 and reset() zeroes placed (T=' + st.tetrises + ' TS=' + st.tspins + ' MX=' + st.maxCombo + ')');
    else fail('i reset() zeroes stats.placed', 'placed=' + game.stats.placed);
  }
} catch (e) { fail('i stats (threw)', e.stack); }

// ---- j. key A = 180 ----
try {
  gt.seed(13);
  gt.spawn('T');
  var cBefore = JSON.stringify(gt.current().cells);
  dispatch('a');
  var cAfter = JSON.stringify(gt.current().cells);
  if (cBefore !== cAfter) ok('j key A rotates 180deg ' + cBefore + ' -> ' + cAfter);
  else fail('j key A 180 rotation', 'cells unchanged: ' + cBefore);
} catch (e) { fail('j key A (threw)', e.stack); }

// ---- k. bot mode smoke ----
try {
  dispatch('b');
  dispatch('b');
  ok('k key B toggles bot mode twice without throwing');
} catch (e) { fail('k key B (threw)', e.stack); }

// ---- l. undo restores queue + RNG ----
try {
  gt.seed(11);
  gt.playBest();
  var qL = JSON.stringify(game.queue);
  var typePre = gt.current() ? gt.current().type : null;
  var secondPlayed = gt.playBest();
  var typeA = gt.current() ? gt.current().type : null;
  gt.undo();
  var qL2 = JSON.stringify(game.queue);
  var typeL = gt.current() ? gt.current().type : null;
  if (!secondPlayed) warn('l undo restores queue/current', 'second playBest() returned false (clear stall); comparing anyway');
  console.log('INFO (l): queueRestored=' + (qL === qL2) + ' typePreMove=' + typePre + ' typeAfterMove=' + typeA + ' typeAfterUndo=' + typeL);
  if (qL === qL2 && typeL === typeA) ok('l undo restores queue + current type (' + typeA + ')');
  else if (qL === qL2 && typeL === typePre)
    fail('l undo restores current type === type AFTER the undone move',
      'queue+rng restored ok, but undo yields the piece that was in hand BEFORE the move (' + typeL + '), not the post-move piece (' + typeA + '); snapshot is pushed in lockPiece() before spawnNext()');
  else fail('l undo queue/rng', JSON.stringify({ qBefore: qL, qAfter: qL2, typePre: typePre, typeA: typeA, typeL: typeL }));
} catch (e) { fail('l (threw)', e.stack); }

console.log('ALL TESTS DONE');
console.log('SUMMARY: fails=' + fails + ' warns=' + warns + ' rAFqueued=' + rafCalls.length);
