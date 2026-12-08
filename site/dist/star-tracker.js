/* Daily repository observations shared by the tracker and catalogue cards. */
(function (root) {
  'use strict';
  const feed = 'https://raw.githubusercontent.com/Cold-ay/AI-Skills-Library/star-history/stars.json';

  function validSnapshot(data) {
    return data && Number.isFinite(Date.parse(data.updated_at)) && Array.isArray(data.unavailable)
      && data.repositories && typeof data.repositories === 'object' && !Array.isArray(data.repositories)
      && Object.keys(data.repositories).length > 0
      && Object.values(data.repositories).every(history => history && typeof history === 'object'
        && !Array.isArray(history) && Object.entries(history).every(([date, stars]) =>
          /^\d{4}-\d{2}-\d{2}$/.test(date) && Number.isSafeInteger(stars) && stars >= 0));
  }

  function readings(skills, snapshot, bundled = snapshot) {
    const byRepo = new Map();
    for (const skill of skills) {
      const key = skill.repo.toLowerCase();
      const current = byRepo.get(key);
      if (current && (current.dates.length || current.date >= skill.observed_at.slice(0, 10))) continue;
      const history = snapshot.repositories[key];
      const dates = Object.entries(history || bundled.repositories[key] || {}).sort(([a], [b]) => b.localeCompare(a));
      const [date, stars] = dates[0] || [skill.observed_at.slice(0, 10), skill.stars];
      const previous = dates[1];
      byRepo.set(key, {
        repo: skill.repo, stars, date, dates,
        previousDate: previous?.[0], change: previous ? stars - previous[1] : null,
        missed: !history || !dates.length || snapshot.unavailable.includes(key)
      });
    }
    return byRepo;
  }

  // Use the newest saved snapshot while offline or before the data branch exists.
  function watch(bundled, notify) {
    const key = 'ai-skill-library-star-history-v1';
    let latest = bundled;
    function newer(data) {
      return validSnapshot(data) && Date.parse(data.updated_at) > Date.parse(latest.updated_at);
    }
    try {
      const cached = JSON.parse(localStorage.getItem(key));
      if (newer(cached)) latest = cached;
    } catch { /* Storage is optional. */ }
    notify(latest, false);
    let busy = false;
    let lastAttempt = 0;
    const interval = 15 * 60 * 1000;
    async function refresh() {
      if (busy || document.hidden || Date.now() - lastAttempt < interval) return;
      busy = true;
      lastAttempt = Date.now();
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 12000);
      try {
        const response = await fetch(feed, {signal: controller.signal, cache: 'no-cache', credentials: 'omit'});
        if (!response.ok) throw new Error('Feed unavailable');
        const data = await response.json();
        if (!validSnapshot(data)) throw new Error('Invalid feed');
        if (newer(data)) {
          latest = data;
          try { localStorage.setItem(key, JSON.stringify(data)); } catch { /* Keep in memory. */ }
        }
        notify(latest, false);
      } catch {
        notify(latest, true);
      } finally {
        clearTimeout(timeout);
        busy = false;
      }
    }
    refresh();
    setInterval(refresh, interval);
    document.addEventListener('visibilitychange', refresh);
  }

  const api = {readings, validSnapshot, watch};
  root.AI_SKILL_STARS = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(globalThis);
