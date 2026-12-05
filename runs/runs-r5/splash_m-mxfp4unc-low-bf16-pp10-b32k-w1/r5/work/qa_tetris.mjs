import { readFileSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

export default async function(page) {
  const consoleErrors = [];
  const pageErrors = [];
  page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });
  page.on('pageerror', e => pageErrors.push(e && e.message ? e.message : String(e)));
  await page.reload({ waitUntil: 'load' });
  await page.waitForTimeout(400);

  const canvasInfo = await page.evaluate(() => {
    const cv = document.getElementById('game');
    if (!cv) return { exists: false };
    const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
    let nonBg = 0;
    const seen = {};
    for (let i = 0; i < d.length; i += 4) {
      const r = d[i], g = d[i + 1], b = d[i + 2];
      if (!(r === 155 && g === 188 && b === 15)) nonBg++;
      seen[r + ',' + g + ',' + b] = 1;
    }
    return { width: cv.width, height: cv.height, pixels: d.length / 4, nonBgPixels: nonBg, distinctColors: Object.keys(seen).length };
  });

  const tProbe = await page.evaluate(() => {
    window.gameTest.spawn('T');
    return { current: window.gameTest.current().cells, ghost: window.gameTest.ghost().cells };
  });

  await page.keyboard.press('Space');
  await page.waitForTimeout(150);
  const afterSpace = await page.evaluate(() => ({
    score: window.game.score, lines: window.game.lines, level: window.game.level, gameOver: window.game.gameOver
  }));

  await page.keyboard.press('Enter');
  await page.waitForTimeout(150);
  const afterEnter = await page.evaluate(() => ({
    score: window.game.score, lines: window.game.lines, level: window.game.level, gameOver: window.game.gameOver
  }));

  let syntax = null;
  const htmlPath = '/Users/USER/lmstudio-bench/stage2/runs-r5/splash_m-mxfp4unc-low-bf16-pp10-b32k-w1/r5/work/index.html';
  const blocks = [...readFileSync(htmlPath, 'utf8').matchAll(/<script>([\s\S]*?)<\/script>/g)];
  let syntaxDetail = 'no <script> block found';
  if (blocks.length) {
    const f = join(tmpdir(), 'tetris_inline_check.js');
    writeFileSync(f, blocks[blocks.length - 1][1]);
    try {
      execFileSync(process.execPath, ['--check', f], { stdio: 'pipe' });
      syntax = true;
    } catch (e) {
      syntax = false;
      syntaxDetail = String(e.stderr || e.stdout || e.message);
    }
  }

  return { consoleErrors, pageErrors, canvasInfo, tProbe, afterSpace, afterEnter, syntaxOk: syntax, syntaxDetail };
}