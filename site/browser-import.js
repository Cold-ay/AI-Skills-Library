/* Install the reviewed payload from the same ZIP offered for manual download. */
(function (root) {
  'use strict';
  const platforms = new Map([['codex', '.agents'], ['claude', '.claude'], ['cursor', '.cursor']]);
  const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
  const hash = /^[a-f0-9]{64}$/;

  function supported() {
    if (!root.isSecureContext || !root.showDirectoryPicker || !root.crypto?.subtle || !root.navigator?.locks) return false;
    try { new DecompressionStream('deflate-raw'); return true; } catch { return false; }
  }

  async function digest(bytes) {
    const result = await crypto.subtle.digest('SHA-256', bytes);
    return Array.from(new Uint8Array(result), byte => byte.toString(16).padStart(2, '0')).join('');
  }

  async function verifiedDownload(url, expected) {
    if (!hash.test(expected)) throw new Error('Missing package checksum.');
    const response = await fetch(url, {referrerPolicy: 'no-referrer', credentials: 'omit', redirect: 'error'});
    if (!response.ok) throw new Error('Could not download the package. Check your connection and try again.');
    const bytes = await response.arrayBuffer();
    if (await digest(bytes) !== expected) throw new Error('Checksum mismatch. Refresh the library and try again.');
    return bytes;
  }

  async function readPackage(pkg, indexHash) {
    if (!['skill', 'combination'].includes(pkg.kind) || !slug.test(pkg.id) || pkg.file !== pkg.kind + '-' + pkg.id + '.zip')
      throw new Error('Invalid package selection.');
    const [index, archive] = await Promise.all([
      verifiedDownload('bridge/browser-index.json?v=' + indexHash, indexHash),
      verifiedDownload('bridge/' + pkg.file + '?v=' + pkg.sha256, pkg.sha256)
    ]);
    if (archive.byteLength !== pkg.bytes) throw new Error('Incomplete package download.');
    const inventory = JSON.parse(new TextDecoder().decode(index))[pkg.sha256];
    if (!inventory || Object.keys(inventory).length !== pkg.files) throw new Error('Incomplete package inventory.');
    const folders = new Set(pkg.folders);
    if (!folders.size || [...folders].some(name => !slug.test(name))) throw new Error('Invalid skill folder.');
    const files = new Map();
    const dirs = new Set();
    const paths = new Set();
    let total = 0;
    for (const [path, [start, compressed, size, checksum]] of Object.entries(inventory)) {
      const parts = path.split('/');
      if (parts.length < 2 || !folders.has(parts[0]) || parts.some(part =>
        !/^[a-zA-Z0-9_. -]+$/.test(part) || /^[ .]+$|[. ]$/.test(part) ||
        /^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)/i.test(part))) throw new Error('Unsafe package path.');
      if (paths.has(path.toLowerCase())) throw new Error('Duplicate package path.');
      paths.add(path.toLowerCase());
      for (let i = 1; i < parts.length; i++) dirs.add(parts.slice(0, i).join('/'));
      total += size;
      if (![start, compressed, size].every(n => Number.isSafeInteger(n) && n >= 0) ||
          start + compressed > archive.byteLength || size > 5_000_000 || total > 25_000_000 || !hash.test(checksum))
        throw new Error('Invalid package inventory.');
      const stream = new Blob([new Uint8Array(archive, start, compressed)]).stream()
        .pipeThrough(new DecompressionStream('deflate-raw'));
      const bytes = await new Response(stream).arrayBuffer();
      if (bytes.byteLength !== size || await digest(bytes) !== checksum) throw new Error('Damaged package file: ' + path);
      files.set(path, {parts, bytes, checksum});
    }
    if ([...dirs].some(path => paths.has(path.toLowerCase())) || [...folders].some(name => !files.has(name + '/SKILL.md')))
      throw new Error('Incomplete skill folder.');
    return {files, dirs, folders};
  }

  async function existing(getHandle) {
    try { return await getHandle(); } catch (error) { if (error.name === 'NotFoundError') return null; throw error; }
  }

  function conflict(path) { return new Error('Existing content differs at ' + path + '. Choose a different project or review that path.'); }

  async function matches(handle, expected) {
    const file = await handle.getFile();
    return file.size === expected.bytes.byteLength && await digest(await file.arrayBuffer()) === expected.checksum;
  }

  async function inspectFolder(directory, prefix, payload) {
    for await (const [name, handle] of directory.entries()) {
      const path = prefix + '/' + name;
      if (handle.kind === 'directory' && payload.dirs.has(path)) {
        await inspectFolder(handle, path, payload);
      } else if (handle.kind !== 'file' || !payload.files.has(path) || !(await matches(handle, payload.files.get(path)))) {
        throw conflict(path);
      }
    }
  }

  async function install(project, platform, payload) {
    const host = platforms.get(platform);
    if (!host) throw new Error('Choose a supported agent.');
    const hostDir = await existing(() => project.getDirectoryHandle(host));
    const skills = hostDir && await existing(() => hostDir.getDirectoryHandle('skills'));
    if (skills) {
      for (const name of payload.folders) {
        const dir = await existing(() => skills.getDirectoryHandle(name));
        if (dir) await inspectFolder(dir, name, payload);
      }
    }

    const target = skills || await (await project.getDirectoryHandle(host, {create: true})).getDirectoryHandle('skills', {create: true});
    // Publish entry points after support files, with the combination wrapper last.
    const priority = ({parts}) => parts.length === 2 && parts[1] === 'SKILL.md' ? (parts[0].startsWith('combination-') ? 2 : 1) : 0;
    const ordered = [...payload.files].sort((a, b) => priority(a[1]) - priority(b[1]));
    let written = 0;
    for (const [path, file] of ordered) {
      try {
        let parent = target;
        for (const part of file.parts.slice(0, -1)) parent = await parent.getDirectoryHandle(part, {create: true});
        const name = file.parts.at(-1);
        const found = await existing(() => parent.getFileHandle(name));
        if (found) {
          if (await matches(found, file)) continue;
          throw conflict(path);
        }
        const handle = await parent.getFileHandle(name, {create: true});
        let writer;
        try {
          writer = await handle.createWritable({mode: 'exclusive', keepExistingData: true});
          if ((await handle.getFile()).size !== 0) throw conflict(path);
          await writer.write(file.bytes);
          await writer.close();
        } catch (error) {
          if (writer) await writer.abort().catch(() => {});
          // A failed first write can leave an empty file. Clean up only our
          // still-empty handle so a retry can safely fill this missing path.
          try {
            const current = await parent.getFileHandle(name);
            if (await current.isSameEntry(handle) && !(await current.getFile()).size)
              await parent.removeEntry(name);
          } catch { /* Permission may have been revoked. Report the path below. */ }
          throw error;
        }
        if (!(await matches(handle, file))) throw new Error('Saved file did not match the package.');
        written++;
      } catch (error) {
        throw new Error('Import stopped at ' + host + '/skills/' + path + ' after ' + written +
          (written === 1 ? ' new file. ' : ' new files. ') + 'Review this path before retrying. ' + error.message);
      }
    }
    return {written, reused: ordered.length - written};
  }

  const api = {supported, readPackage, install};
  root.AI_SKILL_IMPORT = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(globalThis);
