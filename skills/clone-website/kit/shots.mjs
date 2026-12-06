// 元: TerminalSkills/skills clone-website (Apache-2.0) の capture/shots.mjs を箱向けに改変
// 変更点: 箱の /usr/bin/google-chrome を使う / 横オーバーフローと読み込み済みフォントを boxes に記録
// 使い方: node shots.mjs <URL> <出力dir> <sections.json> 390 768 1440
import fs from 'node:fs';
import { chromium } from 'playwright';

const [url, outDir, mapFile, ...widths] = process.argv.slice(2);
const sections = JSON.parse(fs.readFileSync(mapFile, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
for (const width of widths.map(Number)) {
  const context = await browser.newContext({ viewport: { width, height: 900 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
  const page = await context.newPage();
  await page.goto(url, { waitUntil: 'load' });
  await page.evaluate(async () => {
    await document.fonts.ready;
    for (let y = 0; y < document.documentElement.scrollHeight; y += 600) {
      scrollTo(0, y);
      await new Promise((done) => setTimeout(done, 150));
    }
    scrollTo(0, 0);
  });
  await page.waitForTimeout(300);
  await page.screenshot({ path: `${outDir}/page-${width}.png`, fullPage: true, animations: 'disabled' });
  const boxes = {};
  for (const [name, selector] of Object.entries(sections)) {
    const block = page.locator(selector).first();
    boxes[name] = await block.evaluate((el) => ({ top: Math.round(el.getBoundingClientRect().top + scrollY), height: Math.round(el.offsetHeight) }));
    await block.screenshot({ path: `${outDir}/${name}-${width}.png`, animations: 'disabled' });
  }
  boxes._page = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
    overflowX: document.documentElement.scrollWidth > document.documentElement.clientWidth,
    height: document.documentElement.scrollHeight,
    fonts: [...new Set([...document.fonts].filter((f) => f.status === "loaded").map((f) => `${f.family} ${f.weight}`))],
  }));
  fs.writeFileSync(`${outDir}/boxes-${width}.json`, JSON.stringify(boxes, null, 2));
  console.log(width, JSON.stringify(boxes));
  await context.close();
}
await browser.close();
