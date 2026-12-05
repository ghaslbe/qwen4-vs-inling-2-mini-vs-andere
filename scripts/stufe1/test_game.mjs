// usage: node test_game.mjs <path/to/index.html>  -> prints JSON
import { createRequire } from 'module';
const require = createRequire('/opt/homebrew/lib/node_modules/');
const { chromium } = require('playwright');
const file = process.argv[2];
const r = { checks: {}, errors: [], notes: [] };
const sleep = ms => new Promise(s => setTimeout(s, ms));
let browser;
try {
  browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 800, height: 900 } });
  page.on('pageerror', e => r.errors.push(String(e).slice(0, 200)));
  page.on('console', m => { if (m.type() === 'error') r.errors.push(m.text().slice(0, 200)); });
  await page.goto('file://' + file, { timeout: 15000 });
  await sleep(1000);
  await page.screenshot({ path: file.replace(/index\.html$/, 'shot-1-start.png') });
  const shot = async () => page.evaluate(() => {
    const c = [...document.querySelectorAll('canvas')].sort((a, b) => b.width * b.height - a.width * a.height)[0];
    if (!c) return null;
    try { return c.toDataURL(); } catch { return 'tainted'; }
  });
  const bottomSample = () => page.evaluate(() => {
    const c = [...document.querySelectorAll('canvas')].sort((a, b) => b.width * b.height - a.width * a.height)[0];
    if (!c) return null;
    const y0 = Math.floor(c.height * 0.75);
    const d = c.getContext('2d').getImageData(0, y0, c.width, c.height - y0).data;
    const out = []; for (let i = 0; i < d.length; i += 4 * 7) out.push(d[i], d[i+1], d[i+2]);
    return out;
  }).catch(() => null);
  const bottom0 = await bottomSample();
  const s1 = await shot();
  r.checks.canvas = !!s1;
  const nonblank = await page.evaluate(() => {
    const c = [...document.querySelectorAll('canvas')].sort((a, b) => b.width * b.height - a.width * a.height)[0];
    if (!c) return false;
    const ctx = c.getContext('2d'); if (!ctx) return false;
    const d = ctx.getImageData(0, 0, c.width, c.height).data; const set = new Set();
    for (let i = 0; i < d.length; i += 4 * 37) set.add(d[i] + ',' + d[i + 1] + ',' + d[i + 2]);
    return set.size > 1;
  }).catch(() => false);
  r.checks.renders = nonblank;
  await sleep(2500);
  const s2 = await shot();
  r.checks.animates = !!s1 && s1 !== s2;
  const st = () => page.evaluate(() => {
    const g = window.game; if (!g || !Array.isArray(g.board)) return null;
    return { filled: g.board.flat().filter(v => v).length, rows: g.board.length, cols: (g.board[0] || []).length,
      score: g.score, lines: g.lines, over: !!g.gameOver };
  }).catch(() => null);
  const g0 = await st();
  r.checks.state_api = !!g0 && g0.rows === 18 && g0.cols === 10;
  // input reacts: move left a few times and compare canvas
  await page.focus('body').catch(() => {});
  const b1 = await shot();
  for (let i = 0; i < 4; i++) { await page.keyboard.press('ArrowLeft'); await sleep(40); }
  await page.keyboard.press('ArrowUp');
  const b2 = await shot();
  r.checks.input = b1 !== b2;
  // hard drop -> piece lands
  await page.keyboard.press('Space'); await sleep(300);
  const g1 = await st();
  r.checks.hard_drop = !!g1 && g1.filled > (g0 ? g0.filled : 0);
  for (let i = 0; i < 6; i++) { await page.keyboard.press(i % 2 ? 'ArrowRight' : 'ArrowLeft'); await page.keyboard.press('ArrowRight'); await page.keyboard.press('Space'); await sleep(120); }
  await sleep(300);
  await page.screenshot({ path: file.replace(/index\.html$/, 'shot-2-mid.png') });
  const vis = await page.evaluate(() => {
    const pal = [[15,56,15],[48,98,48],[139,172,15],[155,188,15]];
    const cs = [...document.querySelectorAll('canvas')];
    if (!cs.length) return null;
    const c = cs.sort((a, b) => b.width * b.height - a.width * a.height)[0];
    const rect = c.getBoundingClientRect();
    const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
    let n = 0, palHits = 0, greenish = 0, empty = 0, white = 0;
    for (let i = 0; i < d.length; i += 4 * 13) {
      n++; const [R, G, B, A] = [d[i], d[i+1], d[i+2], d[i+3]];
      if (A < 128) { empty++; continue; }
      if (R > 235 && G > 235 && B > 235) white++;
      if (pal.some(p => Math.abs(p[0]-R) + Math.abs(p[1]-G) + Math.abs(p[2]-B) < 60)) palHits++;
      if (G >= R && G >= B) greenish++;
    }
    // board consistency: does canvas show more "dark/filled" cells at bottom than at top when board says so?
    let consistent = null;
    const g = window.game;
    if (g && Array.isArray(g.board) && g.board.length === 18) {
      const bottom = g.board.slice(12).flat().filter(v => v).length, top = g.board.slice(0, 6).flat().filter(v => v).length;
      consistent = { bottom, top };
    }
    return { w: rect.width, h: rect.height, palette: palHits / n, greenish: greenish / n, empty: empty / n, white: white / n, consistent };
  }).catch(e => ({ error: String(e).slice(0, 100) }));
  r.visual = vis;
  const bottom1 = await bottomSample();
  if (bottom0 && bottom1 && bottom0.length === bottom1.length) {
    let diff = 0; for (let i = 0; i < bottom0.length; i += 3)
      if (Math.abs(bottom0[i]-bottom1[i]) + Math.abs(bottom0[i+1]-bottom1[i+1]) + Math.abs(bottom0[i+2]-bottom1[i+2]) > 30) diff++;
    r.visual_bottom_changed = diff / (bottom0.length / 3);
  }
  const gm = await st();
  r.checks.board_drawn = !!gm && gm.filled > 0 && (r.visual_bottom_changed || 0) > 0.02;
  r.checks.palette = !!vis && !vis.error && vis.palette >= 0.8;
  r.checks.size = !!vis && !vis.error && vis.w >= 160 && vis.h >= 280;
  // line clear: fill bottom row except one column via state, then drop I pieces is unreliable -> spam drops and watch game over
  for (let i = 0; i < 60; i++) { await page.keyboard.press('Space'); await sleep(60); }
  await sleep(500);
  const g2 = await st();
  r.checks.game_over = !!g2 && g2.over;
  r.state = { g0, g1, g2 };
  await page.screenshot({ path: file.replace(/index\.html$/, 'shot-3-end.png') });
} catch (e) { r.errors.push('HARNESS: ' + String(e).slice(0, 200)); }
finally { if (browser) await browser.close(); }
r.checks.no_js_errors = !r.errors.length && !!r.checks.canvas;
r.passed = Object.values(r.checks).filter(Boolean).length;
r.total = Object.keys(r.checks).length;
console.log(JSON.stringify(r));
