// Check local catalogue search and download-only setup, including old import links.
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs/promises');
const http = require('node:http');
const {chromium} = require('playwright');
const dist = path.resolve(__dirname, '../site/dist');
const deployment = process.argv[2];

async function serveLocalSite() {
  const types = {'.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.zip': 'application/zip'};
  const server = http.createServer(async (req, res) => {
    const pathname = new URL(req.url, 'http://127.0.0.1').pathname;
    const target = path.resolve(dist, '.' + (pathname === '/' ? '/index.html' : pathname));
    try {
      if (!target.startsWith(dist + path.sep)) throw Error('Invalid path');
      const body = await fs.readFile(target);
      res.writeHead(200, {'Content-Type': types[path.extname(target)] || 'application/octet-stream'});
      res.end(body);
    } catch { res.writeHead(404).end(); }
  });
  await new Promise((resolve, reject) => server.once('error', reject).listen(0, '127.0.0.1', resolve));
  return server;
}

async function check() {
  const browser = await chromium.launch({executablePath: process.env.CHROME_PATH || undefined});
  const server = deployment ? null : await serveLocalSite();
  const origin = deployment ? new URL(deployment).origin + '/' : 'http://127.0.0.1:' + server.address().port + '/';
  try {
    const page = await browser.newPage({locale: 'en-US', serviceWorkers: 'block'});
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.route('**/*', async route => {
      const request = route.request();
      const url = new URL(request.url());
      if (!['GET', 'HEAD'].includes(request.method()) || /^\/(api|v1)\//.test(url.pathname)) {
        errors.push(request.method() + ' ' + url.pathname);
        return route.abort();
      }
      if (url.origin + '/' !== origin) return route.abort();
      return route.continue();
    });
    await page.goto(origin + '#library');
    assert.equal(await page.locator('html').getAttribute('data-catalogue'), 'read-only');
    await page.locator('#ask-task').fill('audit-xls');
    await page.locator('#ask-form button').click();
    await page.locator('#ask-result a[href="#install/skill/audit-xls"]').click();
    await page.locator('#bridge-download').waitFor();
    assert.equal(await page.locator('#bridge-title').innerText(), 'audit-xls');
    assert.equal(await page.locator('#ask-edit-form, #draft-form, #project-import, #project-import-start').count(), 0);
    for (const item of require('../site/dist/bridge/index.json')) {
      await page.goto(origin + '#install/' + item.kind + '/' + item.id + '?import=project');
      await page.waitForFunction(id => document.getElementById('bridge-item').value === id, item.id);
      await page.locator('#bridge-platform').selectOption('codex');
      assert.equal(await page.locator('#bridge-download').getAttribute('href'), 'bridge/' + item.file);
      assert.equal(await page.locator('#project-import-start').count(), 0);
      if (!item.claude_upload) continue;
      const id = item.id;
      await page.locator('#bridge-platform').selectOption('claude-web');
      assert.equal(await page.locator('#project-import').isVisible(), false);
      assert.equal(await page.locator('#bridge-ready').isVisible(), false);
      assert.equal(await page.locator('#claude-upload-settings').getAttribute('href'), 'https://claude.ai/customize/skills');
      const prompt = page.locator('#claude-upload-prompt');
      assert.ok((await prompt.innerText()).includes(id));
      await page.locator('#reading-toggle').click();
      assert.ok((await prompt.innerText()).includes('請用 ' + id));
      await page.locator('#reading-toggle').click();
      const pending = page.waitForEvent('download');
      await page.locator('#claude-upload-download').click();
      const file = await pending;
      assert.equal(file.suggestedFilename(), 'claude-' + id + '.zip');
      assert.deepEqual(await fs.readFile(await file.path()), await fs.readFile(path.join(dist, 'bridge', file.suggestedFilename())));
    }
    await page.goto(origin + '#install/skill/frontend-slides?import=project');
    await page.locator('#bridge-upstream').waitFor();
    assert.equal(await page.locator('#project-import').count(), 0);
    assert.equal(await page.evaluate(() => localStorage.length), 0);
    assert.deepEqual(errors, []);
    console.log('Read-only catalogue, setup links and Claude.ai downloads passed at ' + origin);
  } finally {
    await browser.close();
    if (server) server.close();
  }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
