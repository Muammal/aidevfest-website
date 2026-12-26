// Short festival clips play only while they are on screen, and a button stops them.
// With less motion or less data asked for, they wait for a press instead.
{
  const clips = [...document.querySelectorAll('main video')], button = document.querySelector('.quiet'), seen = new Set();
  let stopped = false;
  const run = () => clips.forEach(v => !stopped && seen.has(v) ? v.play().catch(() => {}) : v.pause());
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData) { clips.forEach(v => { v.controls = true; }); button.remove(); }
  else {
    const io = new IntersectionObserver(l => { l.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)); run(); }, { threshold: .35 });
    clips.forEach(v => io.observe(v));
    button.addEventListener('click', () => { stopped = !stopped; button.setAttribute('aria-pressed', stopped); button.textContent = document.documentElement.lang === 'en' ? (stopped ? 'Start motion' : 'Stop motion') : (stopped ? 'شغّل الحركة' : 'وقّف الحركة'); run(); });
  }
}
