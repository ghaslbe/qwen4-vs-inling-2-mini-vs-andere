export default async function run(page, ui) {
  const res = {};
  await page.waitForFunction(() => window.game && window.gameTest);
  const cells = () => page.evaluate(() => window.gameTest.current().cells.map(c => c.join(',')).join(';'));

  res.pausedInit = await page.evaluate(() => window.game.paused);

  await page.keyboard.press('p');
  await page.waitForTimeout(50);
  res.pausedAfterP = await page.evaluate(() => window.game.paused);

  const a = await cells();
  await page.keyboard.press('ArrowLeft');
  await page.waitForTimeout(500);
  const b = await cells();
  res.blockedWhilePaused = (a === b);

  await page.keyboard.press('P');
  res.unpausedAfterUpperP = await page.evaluate(() => window.game.paused === false);
  await page.keyboard.press('ArrowLeft');
  await page.waitForTimeout(50);
  res.moveWorksAfterUnpause = ((await cells()) !== b);

  await page.keyboard.press('p');
  await page.keyboard.press('Enter');
  res.pausedAfterEnter = await page.evaluate(() => window.game.paused);

  await page.evaluate(() => {
    localStorage.removeItem('highscore');
    window.gameTest.reset();
    const bd = [];
    for (let r = 0; r < 18; r++) {
      const row = new Array(10).fill(0);
      if (r === 17) for (let c = 0; c < 10; c++) if (c !== 4 && c !== 5) row[c] = 1;
      bd.push(row);
    }
    window.gameTest.setBoard(bd);
    window.gameTest.spawn('O');
  });
  await page.keyboard.press(' ');
  await page.waitForTimeout(50);
  res.scoreAfterClear = await page.evaluate(() => window.game.score);
  res.highscoreStored = await page.evaluate(() => localStorage.getItem('highscore'));
  res.boardRow17Empty = await page.evaluate(() => window.game.board[17].every(v => !v));
  res.gameOverStillFalse = await page.evaluate(() => window.game.gameOver === false);
  res.testApiOk = await page.evaluate(() => {
    window.gameTest.reset();
    window.gameTest.spawn('T');
    return !!(window.gameTest.current() && window.gameTest.ghost() &&
      window.game.paused === false && 'next' in window.game && 'hold' in window.game);
  });

  await page.reload();
  await page.waitForFunction(() => window.game);
  res.highAfterReload = await page.evaluate(() => localStorage.getItem('highscore'));
  return res;
}
