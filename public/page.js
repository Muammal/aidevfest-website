// Short festival clips play only while they are on screen.
// With less motion or less data asked for, they wait for a press instead.
{
  const clips = [...document.querySelectorAll('main video')], seen = new Set();
  const run = () => clips.forEach(v => seen.has(v) ? v.play().catch(() => {}) : v.pause());
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData) { clips.forEach(v => { v.controls = true; }); }
  else {
    const io = new IntersectionObserver(l => { l.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)); run(); }, { threshold: .35 });
    clips.forEach(v => io.observe(v));
  }
}
