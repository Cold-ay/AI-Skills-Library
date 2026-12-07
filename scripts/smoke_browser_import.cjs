/* Optional Playwright check. The picker returns an isolated browser directory.
   Only checked-in site assets are served. No connection to a real agent is needed. */
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const {chromium} = require('playwright');
const dist = path.resolve(__dirname, '../site/dist');
const origin = 'https://library.test/';

async function check() {
  const browser = await chromium.launch({executablePath: process.env.CHROME_PATH || undefined});
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.route('**/*', async route => {
      const url = new URL(route.request().url());
      if (url.origin + '/' !== origin) return route.abort();
      const target = path.resolve(dist, '.' + (url.pathname === '/' ? '/index.html' : url.pathname));
      if (!target.startsWith(dist + path.sep)) return route.abort();
      await route.fulfill({path: target});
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
    console.log('Browser import passed for Codex, Claude Code and Cursor using isolated directory handles.');
  } finally { await browser.close(); }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
