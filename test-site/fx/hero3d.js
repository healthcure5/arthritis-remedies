// Test site: 3D look on the ORIGINAL hero photo (charles-hero-effects ladder, MIT). The man is cut out with a mask
// (img/hero-man-mask.png) and laid over the photo. Steps, smallest first: the word "mornings" appears behind him,
// then he lifts forward and turns gently with the pointer while the room stays put. Slow; reduced motion shows the end.
import { createHero, ready, follower, loop, ease, lerp } from './hero.js';
const root = document.documentElement;
const hero = document.querySelector('.hero.full');
const photo = hero && hero.querySelector('.heroimg');
if (hero && photo && root.classList.contains('t-hero3d')) {
  const word = document.createElement('div'); word.className = 'h3d-word'; word.setAttribute('aria-hidden', 'true'); word.textContent = 'mornings';
  const man = photo.cloneNode(); man.className = 'heroimg h3d-man'; man.alt = ''; man.removeAttribute('fetchpriority');
  photo.after(word, man);
  const place = () => {
    const r = photo.getBoundingClientRect(), h = hero.getBoundingClientRect();
    Object.assign(man.style, { left: (r.left - h.left) + 'px', top: (r.top - h.top) + 'px', width: r.width + 'px', height: r.height + 'px' });
    // the word sits in the bright ceiling, just behind his head
    word.style.left = (r.left - h.left + r.width * 0.47) + 'px';
    word.style.top = (r.top - h.top + r.height * 0.13) + 'px';
  };
  place(); addEventListener('resize', place);
  const ptr = follower(hero, { lag: 5, sway: 0.2, period: 12 });
  let lift = 0;
  loop((now) => {
    ptr.tick(now);
    const w = hero.clientWidth;
    man.style.transform = `translate3d(${-ptr.x * lift * 0.014 * w}px, ${-ptr.y * lift * 0.006 * w}px,0) scale(${1 + 0.035 * lift})`;
    word.style.transform = `translate3d(${ptr.x * lift * 0.006 * w}px,0,0)`;
  });
  const ladder = createHero([
    { name: 'Word behind', dur: 1.1, ease: ease.soft, apply(p) { word.style.opacity = 0.92 * p; } },
    { name: '3D lift', dur: 1.2, ease: ease.swift, apply(p) { lift = p; man.style.filter = `drop-shadow(0 ${lerp(0, 18, p)}px ${lerp(0, 26, p)}px rgb(11 40 46 / ${lerp(0, .28, p)}))`; } },
  ], { keys: false });
  ready().then(() => { place(); ladder.play({ delay: 0.6, gap: 0.5 }); });
}
