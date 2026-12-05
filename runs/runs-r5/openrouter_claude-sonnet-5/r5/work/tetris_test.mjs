export default async function run(page, ui) {
  const results = {};

  // basic sanity
  results.title = await page.title();

  // seed + deterministic queue
  const q1 = await page.evaluate(() => {
    window.gameTest.seed(42);
    return window.game.queue.slice();
  });
  const q2 = await page.evaluate(() => {
    window.gameTest.seed(42);
    return window.game.queue.slice();
  });
  results.seedDeterministic = JSON.stringify(q1) === JSON.stringify(q2);
  results.q1 = q1;

  // stats before
  results.statsInitial = await page.evaluate(() => window.game.stats);

  // bestMove / playBest / autoplay
  const botResult = await page.evaluate(() => {
    window.gameTest.seed(7);
    var move = window.gameTest.bestMove();
    var played = window.gameTest.playBest();
    var statsAfter = window.game.stats;
    return { move: move, played: played, statsAfter: statsAfter, score: window.game.score };
  });
  results.botResult = botResult;

  const autoplayResult = await page.evaluate(() => {
    window.gameTest.seed(7);
    window.gameTest.autoplay(20);
    return { score: window.game.score, lines: window.game.lines, gameOver: window.game.gameOver, stats: window.game.stats };
  });
  results.autoplayResult = autoplayResult;

  // undo test
  const undoResult = await page.evaluate(() => {
    window.gameTest.seed(5);
    var scoreBefore = window.game.score;
    var boardBefore = window.game.board;
    window.gameTest.playBest(); // places one piece, possibly clears lines
    var scoreAfterPlace = window.game.score;
    var ok = window.gameTest.undo();
    var scoreAfterUndo = window.game.score;
    var boardAfterUndo = window.game.board;
    return {
      ok: ok,
      scoreBefore: scoreBefore,
      scoreAfterPlace: scoreAfterPlace,
      scoreAfterUndo: scoreAfterUndo,
      boardsMatch: JSON.stringify(boardBefore) === JSON.stringify(boardAfterUndo)
    };
  });
  results.undoResult = undoResult;

  // save/load test
  const saveLoadResult = await page.evaluate(() => {
    window.gameTest.seed(9);
    window.gameTest.autoplay(5);
    var saved = window.gameTest.save();
    var scoreBeforeMoreMoves = window.game.score;
    window.gameTest.autoplay(5);
    var scoreAfterMoreMoves = window.game.score;
    window.gameTest.load(saved);
    var scoreAfterLoad = window.game.score;
    return { scoreBeforeMoreMoves, scoreAfterMoreMoves, scoreAfterLoad, restored: scoreAfterLoad === scoreBeforeMoreMoves };
  });
  results.saveLoadResult = saveLoadResult;

  // localStorage save/load via S/L keys
  const keyResult = await page.evaluate(() => {
    window.gameTest.seed(3);
    window.gameTest.autoplay(3);
    var scoreAfter3 = window.game.score;
    window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyS' }));
    window.gameTest.autoplay(3);
    var scoreAfter6 = window.game.score;
    window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyL' }));
    var scoreAfterLoadKey = window.game.score;
    return { scoreAfter3, scoreAfter6, scoreAfterLoadKey, matches: scoreAfterLoadKey === scoreAfter3 };
  });
  results.keyResult = keyResult;

  // rotate180 test via keyboard
  const rotateResult = await page.evaluate(() => {
    window.gameTest.reset();
    window.gameTest.spawn('T');
    var before = window.gameTest.current();
    var rotBefore = before.cells;
    window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyA' }));
    var after = window.gameTest.current();
    return { rotBefore, rotAfter: after.cells };
  });
  results.rotateResult = rotateResult;

  // bot toggle via B key
  const botToggle = await page.evaluate(() => {
    window.gameTest.reset();
    window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyB' }));
    return true;
  });
  results.botToggleTriggered = botToggle;

  await page.waitForTimeout(1500); // let bot loop run a few ticks

  const afterBotLoop = await page.evaluate(() => {
    return { score: window.game.score, gameOver: window.game.gameOver };
  });
  results.afterBotLoop = afterBotLoop;

  return results;
}
