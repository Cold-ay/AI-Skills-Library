// Run against the locally served site, or pass its production URL as an argument.
'use strict';
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');

async function check() {
  const origin = new URL(process.argv[2] || 'http://127.0.0.1:8765/').origin;
  const browser = await chromium.launch({executablePath: process.env.CHROME_PATH || undefined});
  try {
    const page = await browser.newPage({locale:'zh-HK', viewport:{width:390, height:844}, acceptDownloads:true});
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(origin + '/#library/excel-spreadsheets');
    const toggle = page.locator('#reading-toggle');
    await page.locator('#skills h2').first().waitFor();
    assert.equal(await toggle.getAttribute('aria-pressed'), 'true');
    assert.equal(await page.locator('#skills .zh-note:visible').count(), 2);
    await page.locator('#skill-search').fill('公式');
    await page.waitForURL(url => url.hash.includes('q='));
    const filteredURL = page.url();
    await toggle.click();
    assert.equal(await page.locator('#skills .zh-note:visible').count(), 0);
    assert.equal(page.url(), filteredURL);
    await page.reload();
    await page.locator('#skills h2').first().waitFor();
    assert.equal(await toggle.getAttribute('aria-pressed'), 'true');
    assert.equal(await page.locator('#skill-search').inputValue(), '公式');
    assert.equal(await page.evaluate(() => localStorage.length), 0);
    await page.goto(origin + '/#combinations');
    await page.locator('#bundle-search').fill('同事');
    await page.locator('#combinations .zh-note:visible').first().waitFor();
    await page.goto(origin + '/#reports');
    await page.locator('#report-search').fill('公式審核');
    await page.locator('#posts a').click();
    await page.locator('.report-translation').waitFor();
    assert.equal(await page.locator('.paired-original').isVisible(), false);
    const downloadPromise = page.waitForEvent('download');
    await page.locator('#article button').click();
    const download = await downloadPromise;
    const name = '2026-12-08-writing-excel';
    assert.equal(download.suggestedFilename(), name + '.zh-Hant.md');
    const source = path.resolve(__dirname, '../reports/translations/zh-Hant', name + '.md');
    assert.equal(await fs.readFile(await download.path(), 'utf8'), await fs.readFile(source, 'utf8'));
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await toggle.click();
    assert.equal(await page.locator('.paired-original').isVisible(), true);
    await page.goto(origin + '/#draft');
    await page.locator('#reports-view').waitFor();
    assert.equal(await page.locator('#draft-form').count(), 0);
    await toggle.click();
    await page.goto(origin + '/#install/combination/clear-website-interactions');
    await page.locator('#bridge-platform').selectOption('cursor');
    await toggle.click();
    assert.equal(await page.locator('#bridge-platform').inputValue(), 'cursor');
    assert.deepEqual(errors, []);
    console.log('Passed Traditional Chinese search, reading preferences, report download and form state on ' + origin);
  } finally { await browser.close(); }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
