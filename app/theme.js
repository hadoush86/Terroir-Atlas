// Appearance: System (follows the device), Light or Dark. The choice is stored on the device only.
// index.html applies the stored theme before first paint (no flash); this module keeps it in sync afterwards.
const KEY = 'ta-theme';
const mq = matchMedia('(prefers-color-scheme: dark)');
const listeners = new Set();

export function themePref() {
  try { return localStorage.getItem(KEY) || 'system'; } catch { return 'system'; }
}
export function resolvedTheme(pref = themePref()) {
  return pref === 'system' ? (mq.matches ? 'dark' : 'light') : pref;
}
export const isDark = () => document.documentElement.dataset.theme !== 'light';

function apply() {
  const t = resolvedTheme();
  document.documentElement.dataset.theme = t;
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.content = t === 'dark' ? '#07080c' : '#f2eee7';
  listeners.forEach(f => f(t));
}
export function setTheme(pref) {
  try { if (pref === 'system') localStorage.removeItem(KEY); else localStorage.setItem(KEY, pref); } catch {}
  apply();
}
export function onTheme(f) { listeners.add(f); }
// System: follow the device. Safari does not always send the change event to a page in the background or restored
// from its back-forward cache (review: the app stayed light under System), so check again whenever the page shows.
const follow = () => { if (themePref() === 'system' && document.documentElement.dataset.theme !== resolvedTheme()) apply(); };
if (mq.addEventListener) mq.addEventListener('change', follow); else mq.addListener?.(follow);
addEventListener('pageshow', follow); addEventListener('focus', follow);
document.addEventListener('visibilitychange', () => { if (!document.hidden) follow(); });
apply();

/** Scene colours per appearance (the 3D background behind the globe and the terrain). */
export const sceneBg = () => (isDark() ? 0x07080c : 0xe4ddd2);
