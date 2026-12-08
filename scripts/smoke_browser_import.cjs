/* The picker returns an isolated browser directory. Supply a deployment URL
   to check published assets, or omit it to serve the checked-in site. */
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
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.route('**/*', async route => {
      const url = new URL(route.request().url());
      if (url.origin + '/' !== origin) return route.abort();
      return route.continue();
    });
    await page.addInitScript(() => {
      window.showDirectoryPicker = async options => {
        if (!navigator.userActivation.isActive || options.mode !== 'readwrite') throw Error('Invalid picker request');
        return (await navigator.storage.getDirectory()).getDirectoryHandle('demo', {create: true});
      };
    });
    const status = page.locator('#project-import-status');
    async function importAndExpect(text) {
      await page.locator('#project-import-start').click();
      await status.filter({hasText: text}).waitFor();
    }
    await page.goto(origin + '#library?q=microinteractions');
    await page.locator('#skills').getByRole('link', {name: 'Import to project…'}).click();
    // Interrupt the second write. A retry must reuse the first file and
    // finish the same package without publishing a premature skill entry.
    await page.evaluate(() => {
      const prototype = FileSystemFileHandle.prototype;
      const original = prototype.createWritable;
      let calls = 0;
      prototype.createWritable = function (options) {
        if (++calls === 2) {
          prototype.createWritable = original;
          throw new Error('simulated write interruption');
        }
        return original.call(this, options);
      };
    });
    await importAndExpect('after 1 new file.');
    assert.equal(await page.locator('#project-import-use').isVisible(), false);
    assert.equal(await page.evaluate(async () => {
      const project = await (await navigator.storage.getDirectory()).getDirectoryHandle('demo');
      const skills = await (await project.getDirectoryHandle('.agents')).getDirectoryHandle('skills');
      const folder = await skills.getDirectoryHandle('microinteractions');
      return (await Array.fromAsync(folder.keys())).includes('SKILL.md');
    }), false);
    await importAndExpect('7 new files, 1 already present');
    assert.match(await page.locator('#project-import-open').getAttribute('href'), /^codex:\/\/new\?prompt=%24microinteractions/);
    await page.goto(origin + '#combinations');
    await page.locator('#combinations a[href^="#install/combination/clear-website-interactions?"]').click();
    await importAndExpect('13 new files, 8 already present');
    await importAndExpect('0 new files, 21 already present');
    for (const platform of ['claude', 'cursor']) {
      await page.locator('#bridge-platform').selectOption(platform);
      await importAndExpect('21 new files, 0 already present');
      assert.equal(await page.locator('#project-import-invocation').textContent(), '/combination-clear-website-interactions <your task>');
      assert.equal(await page.locator('#project-import-open').isVisible(), platform === 'cursor');
    }
    // A conflict in the last member must stop the import before filling a missing file.
    await page.evaluate(async () => {
      const project = await (await navigator.storage.getDirectory()).getDirectoryHandle('demo');
      const skills = await (await project.getDirectoryHandle('.cursor')).getDirectoryHandle('skills');
      const wrapper = await skills.getDirectoryHandle('combination-clear-website-interactions');
      await wrapper.removeEntry('SKILL.md');
      const edit = await (await (await skills.getDirectoryHandle('microinteractions')).getFileHandle('SKILL.md')).createWritable();
      await edit.write('preserve local edits');
      await edit.close();
    });
    await importAndExpect('Existing content differs');
    assert.equal(await page.locator('#project-import-use').isVisible(), false);
    assert.equal(await page.evaluate(async () => {
      const project = await (await navigator.storage.getDirectory()).getDirectoryHandle('demo');
      const skills = await (await project.getDirectoryHandle('.cursor')).getDirectoryHandle('skills');
      const folder = await skills.getDirectoryHandle('combination-clear-website-interactions');
      for await (const name of folder.keys()) if (name === 'SKILL.md') return false;
      const micro = await skills.getDirectoryHandle('microinteractions');
      return await (await (await micro.getFileHandle('SKILL.md')).getFile()).text() === 'preserve local edits';
    }), true);
    for (const [id, count] of [['copy-editing', 6], ['audit-xls', 2]]) {
      await page.goto(origin + '#library?q=' + id);
      await page.locator('#skills a[href="#install/skill/' + id + '?import=project"]').click();
      for (const [platform, folder, prefix] of [['codex', '.agents', '$'], ['claude', '.claude', '/']]) {
        await page.locator('#bridge-platform').selectOption(platform);
        await importAndExpect(count + ' new files, 0 already present');
        const chat = prefix + id + ' <your task>';
        assert.equal(await page.locator('#project-import-invocation').innerText(), chat);
        assert.equal(await page.locator('#project-import-copy').isVisible(), true);
        if (platform === 'codex') {
          const url = new URL(await page.locator('#project-import-open').getAttribute('href'));
          assert.equal(url.protocol, 'codex:');
          assert.equal(url.searchParams.get('prompt'), chat);
        }
        const [skill, license] = await page.evaluate(async ({folder, id}) => {
          let dir = await navigator.storage.getDirectory();
          for (const segment of ['demo', folder, 'skills', id]) dir = await dir.getDirectoryHandle(segment);
          const read = async (dir, name) => (await (await dir.getFileHandle(name)).getFile()).text();
          const upstream = await (await dir.getDirectoryHandle('LICENSES')).getDirectoryHandle('upstream');
          return [await read(dir, 'SKILL.md'), await read(upstream, 'LICENSE')];
        }, {folder, id});
        assert.ok(skill.includes('name: ' + id + '\n'));
        assert.match(license, id === 'copy-editing' ? /MIT License/i : /Apache License/i);
      }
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
    await page.goto(origin + '#install/skill/gsap-core?import=project');
    await page.locator('#project-import-start').waitFor();
    assert.equal(await page.locator('#bridge-platform').inputValue(), 'claude');
    assert.equal(await page.locator('#claude-upload').isVisible(), false);
    await page.evaluate(() => { window.showDirectoryPicker = () => Promise.reject(new DOMException('cancelled', 'AbortError')); });
    await importAndExpect('Folder selection cancelled');
    await page.evaluate(() => { window.showDirectoryPicker = () => Promise.reject(new DOMException('denied', 'NotAllowedError')); });
    await importAndExpect('Folder access was blocked');
    assert.equal(await page.locator('#project-import-zip').isVisible(), true);
    await page.evaluate(() => { window.showDirectoryPicker = undefined; });
    await page.locator('#bridge-platform').selectOption('codex');
    assert.equal(await page.locator('#project-import-start').isVisible(), false);
    assert.equal(await page.locator('#project-import-zip').isVisible(), true);
    await page.locator('#bridge-scope').selectOption('user');
    assert.equal(await page.locator('#project-import').isVisible(), false);
    await page.goto(origin + '#install/skill/frontend-slides?import=project');
    await page.locator('#bridge-upstream').waitFor();
    assert.equal(await page.locator('#project-import').isVisible(), false);
    assert.deepEqual(errors, []);
    console.log('Browser project imports, chat invocations and both Claude.ai ZIP downloads passed at ' + origin);
  } finally {
    await browser.close();
    if (server) server.close();
  }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
