// Test site: 3D hero (charles-hero-effects ladder, MIT). Three steps, smallest first: warm grainy backdrop,
// the word behind the couple, then the couple lifting forward and turning gently with the pointer.
import { createHero, ready, follower, loop, ease, lerp } from './hero.js';
import { grain } from './grain.js';
const root = document.documentElement;
const hero = document.querySelector('.h3d');
if (hero && root.classList.contains('t-hero3d')) {
  grain(hero.querySelector('.h3d-grain'), { amount: 0.55, blend: 'soft-light', size: 260, scale: 1.2 });
  const back = hero.querySelector('.h3d-back'), word = hero.querySelector('.h3d-word'), subj = hero.querySelector('.h3d-subj');
  const ptr = follower(hero, { lag: 5, sway: 0.25, period: 11 });
  let lift = 0;
  const hd = document.querySelector('.hd.over');
  loop((now) => {
    if (hd && !hd.classList.contains('solid')) hd.classList.add('solid');
    ptr.tick(now);
    const w = hero.clientWidth;
    subj.style.transform = `translate3d(${-ptr.x * lift * 0.018 * w}px, ${-ptr.y * lift * 0.008 * w}px,0) scale(${1 + 0.05 * lift}) rotateY(${ptr.x * lift * 4}deg)`;
    word.style.transform = `translate3d(${ptr.x * lift * 0.008 * w}px,0,0)`;
  });
  const ladder = createHero([
    { name: 'Warm backdrop', dur: 1.2, ease: ease.soft, apply(p) { back.style.opacity = p; } },
    { name: 'Word behind', dur: 1.0, ease: ease.soft, apply(p) { word.style.opacity = p; word.style.letterSpacing = lerp(0.04, -0.02, p) + 'em'; } },
    { name: '3D lift', dur: 1.1, ease: ease.swift, apply(p) { lift = p; subj.style.filter = `drop-shadow(0 ${lerp(0, 24, p)}px ${lerp(0, 28, p)}px rgb(11 40 46 / ${lerp(0, .22, p)}))`; } },
  ], { keys: false });
  ready().then(() => ladder.play({ delay: 0.5, gap: 0.5 }));
}
