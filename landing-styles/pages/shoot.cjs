// Photograph the pages into screens/: node pages/shoot.cjs [name ...]
// Needs puppeteer-core and a Chromium (CHROMIUM=/path/to/chromium).
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

(async () => {
  const asked = process.argv.slice(2);
  const names = asked.length ? asked : fs.readdirSync(__dirname).filter((f) => f.endsWith('.html')).map((f) => f.slice(0, -5));
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM || '/usr/bin/chromium',
    args: ['--no-sandbox', '--hide-scrollbars', '--force-color-profile=srgb', '--disable-dev-shm-usage'],
  });
  for (const name of names) {
    const page = await browser.newPage();
    await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1.5 });
    await page.goto('file://' + path.join(__dirname, name + '.html'), { waitUntil: 'load', timeout: 60000 });
    await page.evaluate(() => document.fonts.ready);
    await new Promise((resolve) => setTimeout(resolve, 400));
    await page.screenshot({ path: path.join(__dirname, '..', 'screens', name + '.jpg'), type: 'jpeg', quality: 88 });
    console.log(name);
    await page.close();
  }
  await browser.close();
})();
