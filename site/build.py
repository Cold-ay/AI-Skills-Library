"""Generate the static AI Skill Library website from reviewed repository content."""
from html import escape
import io
import json
import struct
import zipfile
from pathlib import Path
import re
import hashlib
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bundles import combinations
from codex_export import EXPORT, validate_registry
from bridge_runtime import relative
from urllib.parse import urlparse

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent

def inline(text):
    text=escape(text)
    def link(m):
        label,url=m.groups()
        if urlparse(url).scheme not in ('https','http'):return label
        return '<a href="'+url+'" target="_blank" rel="noopener noreferrer">'+label+'</a>'
    text=re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)',link,text)
    text=re.sub(r'`([^`]+)`',r'<code>\1</code>',text)
    return re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',text)

def markdown(source):
    """Small escaped Markdown subset; raw HTML and unsafe URL schemes are never allowed."""
    lines=source.splitlines();out=[];i=0
    while i<len(lines):
        line=lines[i]
        if line.startswith('```'):
            code=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):code.append(lines[i]);i+=1
            out.append('<pre><code>'+escape('\n'.join(code))+'</code></pre>');i+=1;continue
        if line.startswith('|') and i+1<len(lines) and re.match(r'^\|[\s:|\-]+$',lines[i+1]):
            headers=[inline(c.strip()) for c in line.strip('|').split('|')];i+=2;rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                rows.append('<tr>'+''.join('<td>'+inline(c.strip())+'</td>' for c in lines[i].strip('|').split('|'))+'</tr>');i+=1
            out.append('<div class="table-scroll" tabindex="0" role="region" aria-label="Scrollable comparison table"><table><thead><tr>'+''.join('<th scope="col">'+h+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>');continue
        if not line.strip():i+=1;continue
        match=re.match(r'^(#{1,6}) (.*)',line)
        if match:
            level=max(2,min(len(match[1]),6));out.append(f'<h{level}>'+inline(match[2])+f'</h{level}>');i+=1;continue
        if line.startswith('- '):
            items=[]
            while i<len(lines) and lines[i].startswith('- '):items.append('<li>'+inline(lines[i][2:])+'</li>');i+=1
            out.append('<ul>'+''.join(items)+'</ul>');continue
        paragraph=[line];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||```|- )',lines[i]):paragraph.append(lines[i]);i+=1
        out.append('<p>'+inline(' '.join(paragraph))+'</p>')
    return '\n'.join(out)

def browser_payload_index(archive, package, pinned_files):
    """Index only reviewed payload streams inside our existing deterministic ZIPs."""
    prefix = package['root'] + '/payload/'
    files = {}
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        for member in bundle.infolist():
            if not member.filename.startswith(prefix):
                continue
            path = member.filename[len(prefix):]
            parts = relative(path).parts
            if len(parts) < 2 or parts[0] not in package['folders'] or path in files:
                raise ValueError('Unexpected browser import path')
            digest = hashlib.sha256(bundle.read(member)).hexdigest()
            if pinned_files.get('skills/' + path) != digest or member.compress_type != zipfile.ZIP_DEFLATED:
                raise ValueError('Browser payload differs from reviewed export')
            # A ZIP local header has 30 fixed bytes followed by its name and extra fields.
            name_bytes, extra_bytes = struct.unpack_from('<HH', archive, member.header_offset + 26)
            start = member.header_offset + 30 + name_bytes + extra_bytes
            files[path] = [start, member.compress_size, member.file_size, digest]
    expected = {path[len('skills/'):] for path in pinned_files
                if path.startswith('skills/') and path.split('/')[1] in package['folders']}
    if set(files) != expected or len(files) != package['files']:
        raise ValueError('Incomplete browser import inventory')
    return files


def build():
    dest=HERE/'dist';dest.mkdir(exist_ok=True)
    skills=json.loads((ROOT/'catalog/skills.json').read_text())
    posts=[]
    for file in sorted((ROOT/'reports').glob('*.md'),key=lambda p:(p.stem[:10], 'video-review' in p.stem, p.stem),reverse=True):
        source=file.read_text();title=source.splitlines()[0].lstrip('# ')
        video='video-review' in file.stem
        combo='combinations' in file.stem
        editorial='radar' in file.stem or file.stem.endswith('-weekly')
        first_paragraph=next((line.strip() for line in source.splitlines()[1:] if line.strip() and not line.startswith(('#','|','-','```'))),'Read the findings, sources and limitations in this report.')
        if combo:
            excerpt='Seven new skills, six workflow combinations and a reusable primary-source research method.'
        elif video:
            excerpt='Ten recommendations, nine additions, and the evidence behind each decision.'
        elif file.stem=='2026-10-21':
            excerpt='The preserved discovery snapshot: real repository stars, candidate projects and collection limits.'
        elif file.stem=='2026-10-21-weekly':
            excerpt='Eleven candidates reviewed: humanizer and context-engineering included, seven deferred, two rejected. No runtime test was run.'
        elif editorial:
            excerpt=first_paragraph[:240]
        else:
            excerpt=first_paragraph[:240]
        posts.append(dict(slug=file.stem,title=title,date=file.stem[:10],category='Discovery' if editorial or not video else 'Source review',readTime=max(1,len(source.split())//200),excerpt=excerpt,html=markdown('\n'.join(source.splitlines()[1:])),source=f'https://github.com/Cold-ay/AI-Skills-Library/blob/main/reports/{file.name}',markdown=source))
        translation = ROOT / 'reports/translations/zh-Hant' / file.name
        if translation.is_file():
            localized = translation.read_text()
            posts[-1]['zhMarkdown'] = localized
            posts[-1]['zhHtml'] = markdown('\n'.join(localized.splitlines()[1:]))
    packs=combinations()
    artifacts=json.loads((dest/'downloads/index.json').read_text())
    for a in artifacts:
        path=dest/'downloads'/a['file']
        if hashlib.sha256(path.read_bytes()).hexdigest()!=a['sha256']:raise ValueError('Bundle archive integrity mismatch')
    bridge_packages=json.loads((dest/'bridge/index.json').read_text())
    registry = validate_registry()
    pinned_files = json.loads((EXPORT / 'index.json').read_bytes())['files']
    native_entries = {(entry['kind'], entry['id']): entry for entry in registry['entries']}
    browser_index = {}
    for package in bridge_packages:
        if not re.fullmatch(r'(?:skill|combination)-[a-z0-9-]+\.zip',package['file']):raise ValueError('Invalid bridge artifact')
        entry = native_entries[(package['kind'], package['id'])]
        if sorted(entry['folders']) != sorted(package['folders']) or entry['invocation'] != package['invocation']:
            raise ValueError('Browser import differs from the reviewed selection')
        archive = (dest / 'bridge' / package['file']).read_bytes()
        if hashlib.sha256(archive).hexdigest() != package['sha256']:
            raise ValueError('Bridge archive integrity mismatch')
        upload = package.get('claude_upload')
        if upload:
            if package['kind'] != 'skill' or upload['file'] != 'claude-' + package['id'] + '.zip':
                raise ValueError('Invalid Claude upload artifact')
            if hashlib.sha256((dest / 'bridge' / upload['file']).read_bytes()).hexdigest() != upload['sha256']:
                raise ValueError('Claude upload integrity mismatch')
        browser_index[package['sha256']] = browser_payload_index(archive, package, pinned_files)
    index_bytes = (json.dumps(browser_index, sort_keys=True, separators=(',', ':')) + '\n').encode()
    (dest / 'bridge/browser-index.json').write_bytes(index_bytes)
    index_hash = hashlib.sha256(index_bytes).hexdigest()
    reading_notes = json.loads((ROOT / 'catalog/zh-Hant.json').read_text())
    star_history = json.loads((ROOT / 'catalog/star-history.json').read_text())
    payload=json.dumps(dict(starHistory=star_history,readingNotes=reading_notes,skills=skills,posts=posts,combinations=packs,downloads=artifacts,bridgePackages=bridge_packages,codexInstaller=registry,browserIndexHash=index_hash,mcpGuide=markdown((ROOT/'docs/MCP.md').read_text())),ensure_ascii=True)
    (dest/'data.js').write_text('window.AI_SKILL_LIBRARY = '+payload+';\n')
    # Version each asset so cached styles/scripts cannot mask a published UI change.
    index=dest/'index.html';html=index.read_text()
    for filename in ('style.css','data.js','library-ui.js','browser-import.js','star-tracker.js','app.js'):
        digest=hashlib.sha256((dest/filename).read_bytes()).hexdigest()[:12]
        html=re.sub(r'((?:src|href)=")'+re.escape(filename)+r'(?:\?[^"]*)?"',lambda m:m[1]+filename+'?v='+digest+'"',html)
    index.write_text(html)
    print(f'Built {len(posts)} articles and {len(skills)} skill records in {dest}')
    return posts

if __name__=='__main__':build()
