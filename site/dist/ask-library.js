(() => {
  'use strict';

  const panel = document.getElementById('ask-library');
  const get = id => document.getElementById(id);
  const byId = new Map(window.AI_SKILL_LIBRARY.skills.map(skill => [skill.id, skill]));
  const chinese = () => document.documentElement.hasAttribute('data-zh-notes');
  const task = get('ask-task'), result = get('ask-result'), example = get('ask-editor');
  const sample = {
    draft: 'Hi Sam,\n\nI just wanted to reach out and ask if you might be able to send over your comments on the proposal by Friday.\n\nThanks,\nAlex',
    revision: 'Hi Sam,\n\nCould you send your comments on the proposal by Friday?\n\nThanks,\nAlex'
  };
  function label(node, en, zh) {
    node.dataset.en = en;
    node.dataset.zh = zh;
    node.textContent = chinese() ? zh : en;
    node.lang = chinese() ? 'zh-Hant' : 'en';
  }
  function translate() {
    for (const node of panel.querySelectorAll('[data-zh]')) {
      label(node, node.dataset.en ?? node.textContent, node.dataset.zh);
    }
    for (const node of panel.querySelectorAll('[data-zh-placeholder]')) {
      node.dataset.enPlaceholder ??= node.placeholder;
      node.placeholder = chinese() ? node.dataset.zhPlaceholder : node.dataset.enPlaceholder;
    }
  }
  function status(id, en = '', zh = '') { label(get(id), en, zh); }
  function node(tag, text) {
    const element = document.createElement(tag);
    element.textContent = text;
    return element;
  }
  function action(tag, en, zh) {
    const element = node(tag, '');
    label(element, en, zh);
    element.className = 'button small';
    if (tag === 'button') element.type = 'button';
    return element;
  }

  function skillActions(skill, question) {
    const actions = node('div', '');
    actions.className = 'ask-actions';
    const setup = action('a', 'Open setup guide ↗', '查看設定 ↗');
    setup.href = '#install/skill/' + encodeURIComponent(skill.id);
    actions.append(setup);
    return actions;
  }

  function showCatalogueMatches(question) {
    const normalize = text => text.toLowerCase().replaceAll('-', ' ');
    const text = normalize(question);
    const stop = new Set('the and for with want need help please can could would you your how make this that from 想 可以 幫我 一個 如何 需要'.split(' '));
    const words = typeof Intl.Segmenter === 'function'
      ? Array.from(new Intl.Segmenter('zh-Hant', { granularity: 'word' }).segment(text), item => item.segment)
      : text.split(/[^\p{L}\p{N}]+/u);
    const terms = [...new Set(words.filter(word => word.length > 1 && /^[\p{L}\p{N}]+$/u.test(word) && !stop.has(word)))];
    const notes = window.AI_SKILL_LIBRARY.readingNotes.skills;
    const rows = [...byId.values()].map(skill => {
      const id = normalize(skill.id);
      const summary = normalize([skill.summary, skill.reason, notes[skill.id]].join(' '));
      return { skill, weights: terms.map(term => id.includes(term) ? 3 : Number(summary.includes(term))) };
    });
    // Give a specific term like “SwiftUI” more weight than a common one like “design”.
    const rarity = terms.map((_, i) => Math.log((rows.length + 1) / (1 + rows.filter(row => row.weights[i]).length)));
    for (const row of rows) row.score = row.weights.reduce((sum, weight, i) => sum + weight * rarity[i], 0);
    const matches = rows.filter(row => row.score > 0).sort((a, b) => b.score - a.score).slice(0, 3);
    const heading = node('h3', '');
    label(heading, 'Catalogue keyword matches', '目錄關鍵字搜尋結果');
    result.replaceChildren(heading);
    for (const { skill } of matches) {
      const item = node('article', '');
      const description = node('p', '');
      label(description, skill.summary, notes[skill.id] || skill.summary);
      item.append(node('h4', skill.id), description, skillActions(skill, question));
      result.append(item);
    }
    if (!matches.length) {
      const empty = node('p', '');
      label(empty, 'Try a skill name or a more specific keyword.', '請試用技能名稱或更具體的關鍵字。');
      result.append(empty);
    }
    result.hidden = false;
    get('ask-reset').hidden = false;
  }

  get('ask-form').addEventListener('submit', event => {
    event.preventDefault();
    const question = task.value.trim();
    if (!question) return;
    showCatalogueMatches(question);
    const count = result.querySelectorAll('article').length;
    status('ask-status', count + (count === 1 ? ' local match' : ' local matches'), '在此裝置找到 ' + count + ' 項結果');
  });
  get('ask-reset').addEventListener('click', () => {
    task.value = '';
    result.replaceChildren();
    result.hidden = true;
    get('ask-reset').hidden = true;
    status('ask-status');
    task.focus();
  });
  get('ask-original').textContent = sample.draft;
  get('ask-revision').textContent = sample.revision;
  function showExample(open) {
    example.hidden = !open;
    get('ask-example').setAttribute('aria-expanded', String(open));
    get(open ? 'ask-editor-title' : 'ask-example').focus();
  }
  get('ask-example').addEventListener('click', () => showExample(example.hidden));
  get('ask-close').addEventListener('click', () => showExample(false));
  translate();
  get('reading-toggle').addEventListener('click', translate);
})();
