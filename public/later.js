// 2027. Nothing is decided yet, so the letters cannot make up their mind, the robot keeps looking around,
// and a light follows the pointer or the finger. One button stops everything.
{
  const box = document.querySelector('.tbd'), sky = box.querySelector('.scape'), lamp = box.querySelector('.lamp'), flap = box.querySelector('.flap'), button = box.querySelector('.quiet');
  const calm = matchMedia('(prefers-reduced-motion: reduce)'), tall = matchMedia('(max-aspect-ratio: 1/1)');
  if (calm.matches) button.remove();
  else document.fonts.ready.then(start);

  function start() {
    let stopped = false, seen = true, video = null, frame = 0, timer = 0;
    const on = () => !stopped && seen && !document.hidden;

    // ---- letters. Each keeps its own width, so nothing around it moves. Screen readers get the plain words
    const words = document.createElement('span'); words.textContent = 'TO BE DECIDED'; words.className = 'sr';
    const show = document.createElement('span'); show.setAttribute('aria-hidden', 'true');
    for (const n of flap.childNodes) {
      if (n.nodeName === 'BR') { show.append(document.createElement('br')); continue; }
      for (const c of n.textContent.trim()) { if (c === ' ') { show.append(' '); continue; } const i = document.createElement('i'); i.textContent = i.dataset.c = c; show.append(i); }
    }
    flap.replaceChildren(words, show);
    const cells = [...show.querySelectorAll('i')], size = () => parseFloat(getComputedStyle(flap).fontSize);
    { const f = size(), w = cells.map(i => i.getBoundingClientRect().width / f); cells.forEach((i, k) => { i.style.width = w[k].toFixed(3) + 'em'; }); }
    const other = () => 'ABCDEFGHJKLNOPRSTUVXYZ0123456789?'[Math.random() * 33 | 0];
    const put = (i, c) => { i.textContent = c; i.classList.remove('turn'); void i.offsetWidth; i.classList.add('turn'); };
    const spin = (i, n, wait) => { let k = 0; const step = () => { if (stopped) { i.textContent = i.dataset.c; return; } put(i, k++ < n ? other() : i.dataset.c); if (k <= n) setTimeout(step, 75 + k * 9); }; setTimeout(step, wait); };
    cells.forEach((i, k) => spin(i, 6 + k, 120 + k * 45));
    // later, now and then, one letter changes its mind and comes back
    const doubt = () => { timer = setTimeout(() => { if (on()) spin(cells[Math.random() * cells.length | 0], 5, 0); doubt(); }, 1500 + Math.random() * 1700); };
    setTimeout(doubt, 2200);

    // ---- light and depth: only transforms, so the graphics card does the work
    const home = () => tall.matches ? [.5, .34] : [.26, .46];
    let [x, y] = home(), tx = x, ty = y, last = -1e9;
    const aim = e => { const r = box.getBoundingClientRect(); tx = (e.clientX - r.left) / r.width; ty = (e.clientY - r.top) / r.height; last = performance.now(); };
    addEventListener('pointermove', aim, { passive: true }); addEventListener('pointerdown', aim, { passive: true });
    const draw = t => {
      frame = 0; if (!on()) return;
      if (t - last > 4000) { const [hx, hy] = home(); tx = hx + .13 * Math.sin(t / 2600); ty = hy + .1 * Math.sin(t / 1900 + 1); }
      x += (tx - x) * .07; y += (ty - y) * .07;
      lamp.style.transform = `translate(${((x - .5) * box.clientWidth).toFixed(1)}px, ${((y - .5) * box.clientHeight).toFixed(1)}px)`;
      sky.style.transform = `translate(${((.5 - x) * 1.6).toFixed(3)}%, ${((.5 - y) * 1.6).toFixed(3)}%)`;
      frame = requestAnimationFrame(draw);
    };

    // ---- the robot: the sharpest clip this screen can show
    async function robot() {
      if (navigator.connection?.saveData) return;
      const px = Math.max(innerWidth, innerHeight * (tall.matches ? 9 / 16 : 16 / 9)) * devicePixelRatio, still = performance.getEntriesByType('resource').filter(e => /media\/rover/.test(e.name) && e.encodedBodySize > 6e4),
        mb = still.length ? Math.max(...still.map(e => e.transferSize ? e.encodedBodySize * 8 / 1000 / Math.max(1, e.responseEnd - e.responseStart) : 1e3)) : 0; // how fast the picture really came, in megabits a second
      const f = tall.matches ? 'tall-1080' : px > 2700 && mb >= 25 ? 'wide-2160' : px > 2000 ? 'wide-1440' : 'wide-1080';
      let codec = 'h264';
      try { const [w, h] = f === 'tall-1080' ? [1080, 1920] : f === 'wide-2160' ? [3840, 2160] : [2560, 1440]; const c = await navigator.mediaCapabilities.decodingInfo({ type: 'file', video: { contentType: 'video/mp4; codecs="av01.0.12M.10"', width: w, height: h, bitrate: 14e6, framerate: 30 } }); if (c.supported && c.smooth && c.powerEfficient) codec = 'av1'; } catch {}
      video = document.createElement('video'); Object.assign(video, { muted: true, loop: true, playsInline: true, preload: 'auto', tabIndex: -1, disablePictureInPicture: true });
      video.setAttribute('muted', ''); video.setAttribute('playsinline', ''); video.setAttribute('aria-hidden', 'true');
      const live = () => video.classList.add('live');
      video.requestVideoFrameCallback ? video.requestVideoFrameCallback(live) : video.addEventListener('playing', live, { once: true });
      video.src = `media/rover-${f}.${codec}.mp4`; sky.append(video); run();
    }
    function run() { if (video) on() ? video.play().catch(() => {}) : video.pause(); if (on() && !frame) frame = requestAnimationFrame(draw); }
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }).observe(box);
    document.addEventListener('visibilitychange', run);
    button.addEventListener('click', () => { stopped = !stopped; button.setAttribute('aria-pressed', stopped); button.textContent = document.documentElement.lang === 'en' ? (stopped ? 'Start motion' : 'Stop motion') : (stopped ? 'شغّل الحركة' : 'وقّف الحركة'); run(); });
    document.readyState === 'complete' ? robot() : addEventListener('load', robot, { once: true }); run();
  }
}
