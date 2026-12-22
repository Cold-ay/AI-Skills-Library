(() => {
  'use strict';

  const get = id => document.getElementById(id);
  const byId = new Map(window.AI_SKILL_LIBRARY.skills.map(skill => [skill.id, skill]));
  const task = get('ask-task'), result = get('ask-result'), example = get('ask-editor');
  const sample = {
    draft: 'Hi Sam,\n\nI just wanted to reach out and ask if you might be able to send over your comments on the proposal by Friday.\n\nThanks,\nAlex',
    revision: 'Hi Sam,\n\nCould you send your comments on the proposal by Friday?\n\nThanks,\nAlex'
  };
  function node(tag, text) {
    const element = document.createElement(tag);
    element.textContent = text;
    return element;
  }
  function showCatalogueMatches(question) {
    const normalize = text => text.toLowerCase().replaceAll('-', ' ');
    const text = normalize(question);
    const stop = new Set('the and for with want need help please can could would you your how make this that from'.split(' '));
    const words = typeof Intl.Segmenter === 'function'
      ? Array.from(new Intl.Segmenter('en', { granularity: 'word' }).segment(text), item => item.segment)
      : text.split(/[^\p{L}\p{N}]+/u);
    const terms = [...new Set(words.filter(word => word.length > 1 && /^[\p{L}\p{N}]+$/u.test(word) && !stop.has(word)))];
    const rows = [...byId.values()].map(skill => {
      const id = normalize(skill.id);
      const summary = normalize([skill.summary, skill.reason].join(' '));
      return { skill, weights: terms.map(term => id.includes(term) ? 3 : Number(summary.includes(term))) };
    });
    // Give a specific term like “SwiftUI” more weight than a common one like “design”.
    const rarity = terms.map((_, i) => Math.log((rows.length + 1) / (1 + rows.filter(row => row.weights[i]).length)));
    for (const row of rows) row.score = row.weights.reduce((sum, weight, i) => sum + weight * rarity[i], 0);
    const matches = rows.filter(row => row.score > 0).sort((a, b) => b.score - a.score).slice(0, 3);
    result.replaceChildren(node('h3', 'Catalogue keyword matches'));
    for (const { skill } of matches) {
      const item = node('article', '');
      const actions = node('div', '');
      actions.className = 'ask-actions';
      const setup = node('a', 'Open setup guide ↗');
      setup.className = 'button small';
      setup.href = '#install/skill/' + encodeURIComponent(skill.id);
      actions.append(setup);
      item.append(node('h4', skill.id), node('p', skill.summary), actions);
      result.append(item);
    }
    if (!matches.length) result.append(node('p', 'Try a skill name or a more specific keyword.'));
    result.hidden = false;
    get('ask-reset').hidden = false;
  }

  get('ask-form').addEventListener('submit', event => {
    event.preventDefault();
    const question = task.value.trim();
    if (!question) return;
    showCatalogueMatches(question);
    const count = result.querySelectorAll('article').length;
    get('ask-status').textContent = count + (count === 1 ? ' local match' : ' local matches');
  });
  get('ask-reset').addEventListener('click', () => {
    task.value = '';
    result.replaceChildren();
    result.hidden = true;
    get('ask-reset').hidden = true;
    get('ask-status').textContent = '';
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
})();
