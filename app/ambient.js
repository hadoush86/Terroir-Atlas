// Ambient sound for the immersive view, made in the browser (Web Audio), so nothing is downloaded or copied:
//  - wind: filtered noise whose level and pitch drift slowly, with the odd gust
//  - by day: short bird-like chirps (sine sweeps) now and then, panned left or right
//  - at night: crickets (a high tone gated into quick pulses) instead of birds
// Off until the person turns it on (a tap starts the audio, as browsers require). Quiet by design.
let ctx = null, master = null, windG = null, windF = null, timers = [], phase = 'day', on = false;

function noiseBuffer(ac, sec = 4) {
  const b = ac.createBuffer(1, ac.sampleRate * sec, ac.sampleRate), d = b.getChannelData(0);
  let last = 0; // brown-ish noise: softer than white
  for (let i = 0; i < d.length; i++) { const w = Math.random() * 2 - 1; last = (last + 0.035 * w) / 1.035; d[i] = last * 3.2; }
  return b;
}
function wind() {
  const src = ctx.createBufferSource(); src.buffer = noiseBuffer(ctx); src.loop = true;
  windF = ctx.createBiquadFilter(); windF.type = 'lowpass'; windF.frequency.value = 520; windF.Q.value = 0.6;
  windG = ctx.createGain(); windG.gain.value = 0.0;
  src.connect(windF).connect(windG).connect(master); src.start();
  const drift = () => {
    if (!on) return;
    const t = ctx.currentTime, gust = Math.random() < 0.22, dur = 3 + Math.random() * 5;
    windG.gain.linearRampToValueAtTime((gust ? 0.55 : 0.22) + Math.random() * 0.12, t + dur * 0.5);
    windF.frequency.linearRampToValueAtTime((gust ? 900 : 380) + Math.random() * 260, t + dur * 0.5);
    windG.gain.linearRampToValueAtTime(0.18 + Math.random() * 0.1, t + dur);
    timers.push(setTimeout(drift, dur * 1000));
  };
  drift();
}
function chirp() {
  if (!on || phase !== 'day') return;
  const t = ctx.currentTime + 0.05, pan = ctx.createStereoPanner ? ctx.createStereoPanner() : null, n = 2 + (Math.random() * 4 | 0);
  const f0 = 2400 + Math.random() * 1800, g = ctx.createGain(); g.gain.value = 0;
  if (pan) { pan.pan.value = Math.random() * 1.6 - 0.8; g.connect(pan).connect(master); } else g.connect(master);
  for (let i = 0; i < n; i++) {
    const o = ctx.createOscillator(), s = t + i * (0.09 + Math.random() * 0.05), up = Math.random() < 0.6;
    o.type = 'sine'; o.frequency.setValueAtTime(up ? f0 : f0 * 1.35, s); o.frequency.exponentialRampToValueAtTime(up ? f0 * 1.4 : f0 * 0.9, s + 0.07);
    const e = ctx.createGain(); e.gain.setValueAtTime(0, s); e.gain.linearRampToValueAtTime(0.05, s + 0.012); e.gain.exponentialRampToValueAtTime(0.0008, s + 0.08);
    o.connect(e).connect(g); o.start(s); o.stop(s + 0.1);
  }
  g.gain.setValueAtTime(1, t);
  timers.push(setTimeout(chirp, 2500 + Math.random() * 7000));
}
function crickets() {
  if (!on || phase !== 'night') return;
  const t = ctx.currentTime + 0.05, o = ctx.createOscillator(), e = ctx.createGain(), pan = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
  o.type = 'sine'; o.frequency.value = 4300 + Math.random() * 500; e.gain.value = 0;
  for (let i = 0, n = 3 + (Math.random() * 4 | 0); i < n; i++) {
    const s = t + i * 0.055; e.gain.setValueAtTime(0, s); e.gain.linearRampToValueAtTime(0.022, s + 0.008); e.gain.linearRampToValueAtTime(0, s + 0.035);
  }
  if (pan) { pan.pan.value = Math.random() * 1.4 - 0.7; o.connect(e).connect(pan).connect(master); } else o.connect(e).connect(master);
  o.start(t); o.stop(t + 0.5);
  timers.push(setTimeout(crickets, 600 + Math.random() * 1600));
}

/** Start (must be called from a tap). */
export function start() {
  if (on) return;
  const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
  ctx ??= new AC(); ctx.resume?.();
  master = ctx.createGain(); master.gain.value = 0; master.connect(ctx.destination);
  master.gain.linearRampToValueAtTime(0.35, ctx.currentTime + 2.5);
  on = true; wind(); phase === 'day' ? chirp() : phase === 'night' && crickets();
}
export function stop() {
  if (!on) return;
  on = false; timers.forEach(clearTimeout); timers = [];
  const m = master; m.gain.cancelScheduledValues(ctx.currentTime); m.gain.setValueAtTime(m.gain.value, ctx.currentTime);
  m.gain.linearRampToValueAtTime(0, ctx.currentTime + 0.6); setTimeout(() => m.disconnect(), 800);
}
/** 'day' (birds), 'night' (crickets) or 'dusk' (wind only), from the sun's altitude in degrees. */
export function setSun(altDeg) {
  const p = altDeg > 2 ? 'day' : altDeg < -8 ? 'night' : 'dusk';
  if (p === phase) return; phase = p;
  if (on) { p === 'day' ? chirp() : p === 'night' && crickets(); }
}
export const playing = () => on;
// pause with the page (a phone in a pocket keeps quiet)
document.addEventListener('visibilitychange', () => { if (!ctx) return; document.hidden ? ctx.suspend?.() : on && ctx.resume?.(); });
