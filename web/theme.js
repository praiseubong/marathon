/* Set the theme before the page paints; preferences also work from an offline ZIP. */
(() => {
  'use strict';
  const key = 'java-marathon-theme';
  const media = window.matchMedia('(prefers-color-scheme: dark)');
  let preference;
  try { preference = localStorage.getItem(key); } catch { /* The theme still works in memory. */ }
  function apply(dark) {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    const button = document.getElementById('theme-toggle');
    if (button) {
      button.textContent = dark ? 'Light theme' : 'Dark theme';
      button.setAttribute('aria-pressed', String(dark));
      button.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    }
  }
  apply(preference === 'dark' || (preference !== 'light' && media.matches));
  media.addEventListener('change', event => { if (preference !== 'dark' && preference !== 'light') apply(event.matches); });
  document.addEventListener('DOMContentLoaded', () => {
    apply(document.documentElement.dataset.theme === 'dark');
    document.getElementById('theme-toggle').addEventListener('click', () => {
      preference = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, preference); } catch { /* No progress storage is required. */ }
      apply(preference === 'dark');
    });
  });
})();
