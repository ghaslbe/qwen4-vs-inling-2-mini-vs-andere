export default async function run(page, ui) {
  const res = await page.evaluate(() => {
    var out = {};
    var T = ["I","O","T","S","Z","J","L"];
    window.gameTest.reset();
    out.afterReset = {
      score: window.game.score, lines: window.game.lines, level: window.game.level,
      gameOver: window.game.gameOver, hold: window.game.hold,
      nextValid: T.indexOf(window.game.next) >= 0,
      boardEmpty: window.game.board.length === 18 && window.game.board.every(function(r){return r.length===10 && r.every(function(v){return v===0;});})
    };

    // gravity off after reset: wait ~600ms of real time via sync check is hard here; instead verify no auto-move by comparing current() twice across a short busy wait using performance.now spin? Use async not available in evaluate arrow -> use separate step below.
    window.gameTest.spawn("I");
    var c = window.gameTest.current();
    out.spawnI = { type: c.type, cells: c.cells };

    // ghost on empty board: I horizontal should rest at row 17
    var g = window.gameTest.ghost();
    out.ghostRows = g.cells.map(function(p){return p[0];});

    // CCW rotation must not crash (regression for missing kick keys)
    try {
      window.dispatchEvent(new KeyboardEvent("keydown", { key: "z" }));
      var c2 = window.gameTest.current();
      out.ccwOk = true;
      out.ccwCells = c2.cells;
    } catch (e) { out.ccwOk = false; out.ccwErr = String(e); }

    // CW rotation via X
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "x" }));
    out.cwBack = window.gameTest.current().cells;

    // setBoard + hard drop line clear: bottom row filled except cols 3..6, I fills them
    var b = [];
    for (var r = 0; r < 18; r++) { var row = []; for (var cc = 0; cc < 10; cc++) row.push(r === 17 && (cc < 3 || cc > 6) ? 1 : 0); b.push(row); }
    window.gameTest.setBoard(b);
    window.gameTest.spawn("I");
    window.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
    out.afterClear = { lines: window.game.lines, score: window.game.score, level: window.game.level, bottomRowEmpty: window.game.board[17].every(function(v){return v===0;}) };

    // hold behavior
    window.gameTest.reset();
    var firstType = window.game.next;
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "c" }));
    out.holdSwap = { holdEqualsFirstNext: window.game.hold === firstType, currentChanged: window.gameTest.current().type !== firstType };

    // game over on blocked spawn
    var b2 = [];
    for (var r2 = 0; r2 < 18; r2++) { var row2 = []; for (var c2b = 0; c2b < 10; c2b++) row2.push(r2 === 0 ? 1 : 0); b2.push(row2); }
    window.gameTest.setBoard(b2);
    window.gameTest.spawn("T");
    out.blockedSpawnGameOver = window.game.gameOver === true;

    // live getters: all reads above went through window.game, so liveness is covered;
    // additionally confirm board getter reflects setBoard immediately
    var probe = [];
    for (var r3 = 0; r3 < 18; r3++) { var row3 = []; for (var c3 = 0; c3 < 10; c3++) row3.push(r3 === 5 && c3 === 4 ? 7 : 0); probe.push(row3); }
    window.gameTest.setBoard(probe);
    out.boardGetterReflectsSetBoard = window.game.board[5][4] === 1;
    return out;
  });

  // gravity-off check across real time: piece must not move after reset without keys
  const moved = await page.evaluate(() => new Promise(function (resolve) {
    window.gameTest.reset();
    window.gameTest.spawn("O");
    var before = JSON.stringify(window.gameTest.current().cells);
    setTimeout(function () { resolve(before === JSON.stringify(window.gameTest.current().cells)); }, 700);
  }));
  res.gravityOffAfterReset = moved;

  // gravity ON after Enter restart: piece should fall by itself
  const fell = await page.evaluate(() => new Promise(function (resolve) {
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" }));
    var before = JSON.stringify(window.gameTest.current().cells);
    setTimeout(function () { resolve(before !== JSON.stringify(window.gameTest.current().cells)); }, 1200);
  }));
  res.gravityOnAfterRestart = fell;

  const pauseChecks = await page.evaluate(() => new Promise(function (resolve) {
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" }));
    window.gameTest.spawn("O");
    var p1 = { pausedBefore: window.game.paused };
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "p" }));
    p1.pausedAfterP = window.game.paused;
    var frozen = JSON.stringify(window.gameTest.current().cells);
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "ArrowLeft" }));
    p1.ignoredWhilePaused = (frozen === JSON.stringify(window.gameTest.current().cells));
    setTimeout(function () {
      p1.frozeOverTime = (frozen === JSON.stringify(window.gameTest.current().cells));
      window.dispatchEvent(new KeyboardEvent("keydown", { key: "p" }));
      p1.unpaused = window.game.paused === false;
      var beforeResume = JSON.stringify(window.gameTest.current().cells);
      setTimeout(function () {
        p1.resumedFalling = (beforeResume !== JSON.stringify(window.gameTest.current().cells));
        resolve(p1);
      }, 1200);
    }, 800);
  }));
  res.pauseChecks = pauseChecks;

  const hsRaw = await page.evaluate(() => localStorage.getItem("highscore"));
  res.highscoreStored = /^\d+$/.test(hsRaw) && parseInt(hsRaw, 10) >= 40;

  return res;
}
