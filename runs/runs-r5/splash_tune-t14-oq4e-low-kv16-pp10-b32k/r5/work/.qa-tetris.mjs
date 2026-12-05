export default async function run(page) {
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  const r = await page.evaluate(() => {
    const out = {};
    const g = window.game, gt = window.gameTest;
    out.hasGame = !!g && !!gt;
    out.boardShape = g.board.length === 18 && g.board[0].length === 10;
    gt.reset();
    out.afterReset = { score: g.score, lines: g.lines, level: g.level, hold: g.hold, gameOver: g.gameOver };
    out.nextLetter = 'IOTSZJL'.includes(g.next);
    const before = JSON.stringify(gt.current().cells);
    return new Promise(res => setTimeout(() => {
      out.gravityOff = JSON.stringify(gt.current().cells) === before;
      const key = k => document.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true }));
      key('ArrowLeft');
      out.moveWorks = JSON.stringify(gt.current().cells) !== before;
      gt.spawn('O');
      const b2 = Array.from({ length: 18 }, () => new Array(10).fill(0));
      for (let c = 0; c < 10; c++) { b2[17][c] = 1; b2[16][c] = 1; }
      b2[17][4] = 0; b2[17][5] = 0; b2[16][4] = 0; b2[16][5] = 0;
      gt.setBoard(b2);
      gt.spawn('O');
      out.ghostRows = [...new Set(gt.ghost().cells.map(c => c[0]))];
      key(' ');
      out.afterDrop = { score: g.score, lines: g.lines, full: g.board.filter(row => row.every(v => v)).length };
      gt.reset();
      key('c');
      out.holdSet = g.hold !== null;
      const h1 = g.hold;
      key('c');
      out.holdOnceOnly = g.hold === h1;
      key('Enter');
      out.restart = g.score === 0 && g.lines === 0 && g.level === 0 && g.hold === null && !g.gameOver;
      gt.reset();
      const b3 = Array.from({ length: 18 }, () => new Array(10).fill(0));
      for (let c = 3; c <= 6; c++) { b3[0][c] = 1; b3[1][c] = 1; }
      gt.setBoard(b3);
      key('c');
      out.gameOverFlag = g.gameOver;
      return res(out);
    }, 300));
  });
  return { errors, result: r };
}