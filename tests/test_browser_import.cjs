'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {createHash} = require('node:crypto');
const {readPackage} = require('../site/dist/browser-import.js');
const {agentPromptLink} = require('../site/dist/library-ui.js');
const packages = require('../site/dist/bridge/index.json');
const dist = path.resolve(__dirname, '../site/dist');
const indexBytes = fs.readFileSync(path.join(dist, 'bridge/browser-index.json'));
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const micro = packages.find(pkg => pkg.id === 'microinteractions');

function mockDownloads(t, replacement = {}) {
  t.mock.method(globalThis, 'fetch', async url => {
    const file = url.split('?')[0];
    return new Response(replacement[file] ?? fs.readFileSync(path.join(dist, file)));
  });
}

test('every browser payload matches all reviewed source and license bytes', async t => {
  mockDownloads(t);
  const exported = path.resolve(dist, '../../installables/codex/skills');
  for (const pkg of packages) {
    const payload = await readPackage(pkg, sha(indexBytes));
    assert.equal(payload.files.size, pkg.files);
    for (const [relative, {bytes}] of payload.files)
      assert.deepEqual(Buffer.from(bytes), fs.readFileSync(path.join(exported, relative)));
    for (const folder of pkg.folders) assert.ok(payload.files.has(folder + '/SKILL.md'));
  }
});

test('a damaged archive or inventory cannot be imported', async t => {
  mockDownloads(t, {['bridge/' + micro.file]: Buffer.from('damaged')});
  await assert.rejects(readPackage(micro, sha(indexBytes)), /Checksum mismatch/);
  await assert.rejects(readPackage(micro, 'f'.repeat(64)), /Checksum mismatch/);
  await assert.rejects(readPackage({...micro, file: '../different.zip'}, sha(indexBytes)), /selection/);
});

for (const bad of ['microinteractions/../escape', 'microinteractions/NUL.txt', 'outside/SKILL.md', 'microinteractions/a\\b']) {
  test('invalid payload destination is rejected: ' + bad, async t => {
    const index = JSON.parse(indexBytes);
    const entries = index[micro.sha256];
    entries[bad] = entries['microinteractions/SKILL.md'];
    delete entries['microinteractions/SKILL.md'];
    const bytes = Buffer.from(JSON.stringify(index));
    mockDownloads(t, {'bridge/browser-index.json': bytes});
    await assert.rejects(readPackage(micro, sha(bytes)), /Unsafe package path/);
  });
}

test('chat handoffs encode only the chosen prompt', () => {
  const prompt = '$example review & improve this #1';
  const codex = new URL(agentPromptLink('codex', prompt));
  assert.equal(codex.protocol, 'codex:');
  assert.equal(codex.hostname, 'new');
  assert.deepEqual([...codex.searchParams], [['prompt', prompt]]);
  const cursor = new URL(agentPromptLink('cursor', prompt));
  assert.equal(cursor.origin + cursor.pathname, 'https://cursor.com/link/prompt');
  assert.deepEqual([...cursor.searchParams], [['text', prompt]]);
  assert.equal(agentPromptLink('claude', prompt), null);
});
