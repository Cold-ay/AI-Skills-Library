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
    // A saved preference from the old site must not affect search or downloads.
    await page.addInitScript(() => localStorage.setItem('ai-skill-library-zh-Hant', 'on'));
    await page.goto(origin + '/#library/excel-spreadsheets');
    await page.locator('#skills h2').first().waitFor();
    assert.equal(await page.locator('#reading-toggle, .zh-note').count(), 0);
    assert.equal(await page.locator('#library-view h1').innerText(), 'A skill for your next idea.');
    await page.locator('#skill-search').fill('audit-xls');
    await page.waitForURL(url => url.hash.includes('q=audit-xls'));
    await page.reload();
    assert.equal(await page.locator('#skill-search').inputValue(), 'audit-xls');
    assert.equal(await page.locator('#skills [data-skill="audit-xls"]').count(), 1);
    await page.goto(origin + '/#combinations');
    await page.locator('#bundle-search').fill('microinteractions');
    await page.locator('#combinations .member-purpose').first().waitFor();
    assert.equal(await page.locator('#combinations dt').first().innerText(), 'Purpose');
    await page.goto(origin + '/#reports');
    await page.locator('#report-search').fill('audit-xls');
    const name = '2026-12-08-writing-excel';
    await page.locator('#posts a[href="#article/' + name + '"]').click();
    await page.locator('#article .prose').waitFor();
    const downloadPromise = page.waitForEvent('download');
    await page.locator('#article button').click();
    const download = await downloadPromise;
    assert.equal(download.suggestedFilename(), name + '.md');
    const source = path.resolve(__dirname, '../reports', name + '.md');
    assert.equal(await fs.readFile(await download.path(), 'utf8'), await fs.readFile(source, 'utf8'));
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.goto(origin + '/#draft');
    await page.locator('#reports-view').waitFor();
    assert.equal(await page.locator('#draft-form').count(), 0);
    await page.goto(origin + '/#install/combination/clear-website-interactions');
    await page.locator('#bridge-platform').selectOption('cursor');
    assert.equal(await page.locator('#bridge-platform').inputValue(), 'cursor');
    assert.equal(await page.evaluate(() => localStorage.length), 1);
    assert.deepEqual(errors, []);
    console.log('Passed mobile catalogue, search, report export and legacy links on ' + origin);
  } finally { await browser.close(); }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
