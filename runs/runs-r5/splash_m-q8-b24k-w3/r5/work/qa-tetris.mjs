export default async function run(page) {
  const res = await page.evaluate(() => {
    const out = {};
    const t = window.gameTest;
    t.reset();
    out.hasAPI = !!(window.game && t);
    out.queueSize = window.game.queue.length;

    t.seed(42);
    const q1 = window.game.queue.slice();
    t.seed(42);
    out.seedDeterministic = JSON.stringify(q1) === JSON.stringify(window.game.queue.slice());

    t.spawn("T");
    out.currentType = t.current().type;
    out.ghostHasCells = t.ghost().cells.length === 4;

    t.setBoard(Array.from({length:18},(_,i)=> Array.from({length:10},(_,j)=> i===17 ? (j===9?0:1) : 0)));
    t.addGarbage(2);
    out.garbageWorked = window.game.board[0][0] === 1 && window.game.board[1][0] === 1;

    t.reset();
    t.spawn("L");
    const mv = t.bestMove();
    out.bestMoveShape = !!mv && typeof mv.rotation === "number" && typeof mv.x === "number";
    const played = t.playBest();
    out.played = !!played;
    out.placedAfterPlay = window.game.stats.placed === 1;

    const snapUndo = JSON.stringify(window.game.board);
    const undoOk = t.undo();
    out.undoRestoresSpawn = undoOk;
    out.undoReturnsFalseWhenEmpty = (() => { while(t.undo()){} return t.undo() === false; })();

    t.reset();
    t.spawn("I");
    t.playBest(); t.playBest();
    const saved = t.save();
    const savedScore = window.game.score;
    t.playBest();
    const loadOk = t.load(saved);
    out.saveLoadRoundtrip = loadOk && window.game.score === savedScore &&
      JSON.stringify(window.game.queue) === JSON.stringify(JSON.parse(saved).queue);
    out.badLoadRejected = t.load("not json") === false;

    t.reset();
    const n = t.autoplay(15);
    out.autoplayPlayed = n >= 10 && n <= 15;
    out.statsPlaced = window.game.stats.placed;
    out.notGameOver = !window.game.gameOver;

    return out;
  });
  return res;
}