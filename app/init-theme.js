/* Appearance before first paint: stored choice, else the device setting. */
(function () {
  var p = 'system';
  try { p = localStorage.getItem('ta-theme') || 'system'; } catch (e) {}
  var t = p === 'system' ? (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light') : p;
  document.documentElement.dataset.theme = t;
  var m = document.querySelector('meta[name=theme-color]');
  if (m) m.content = t === 'dark' ? '#07080c' : '#f2eee7';
})();
