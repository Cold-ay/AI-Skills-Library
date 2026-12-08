/* Daily GitHub star readings for skill cards and catalogue sorting. */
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
      const date = skill.observed_at.slice(0, 10);
      if (!byRepo.has(key) || date > byRepo.get(key).date) {
        byRepo.set(key, {repo: skill.repo, date, stars: skill.stars, missed: true});
      }
    }
    for (const [key, reading] of byRepo) {
      const history = {...bundled.repositories[key], ...snapshot.repositories[key]};
      const date = Object.keys(history).sort().pop();
      if (date && date >= reading.date) {
        reading.date = date;
        reading.stars = history[date];
        reading.missed = !Object.hasOwn(snapshot.repositories[key] || {}, date) || snapshot.unavailable.includes(key);
      }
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
