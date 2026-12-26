// The opening. Scrolling is the browser's own: this file only notices which screen is in the middle,
// fades its picture in, and keeps the right clips ready. It never listens to the wheel or to touch.
(() => {
  const trip = document.querySelector('.trip');
  const screens = [...trip.querySelectorAll('.space-screen')], scenes = [...trip.querySelectorAll('.scene')];
  const button = trip.querySelector('.still'), calm = matchMedia('(prefers-reduced-motion: reduce)');
  const net = navigator.connection || {}, portrait = matchMedia('(max-aspect-ratio: 1/1)');
  const mayMove = () => !calm.matches && !net.saveData && !/2g|3g/.test(net.effectiveType || '');
  let now = 0, stopped = false, near = new Set([0]), codec = null, started = false;

  function show(i) {
    now = i; document.documentElement.classList.add('moving');
    if (i) scenes.forEach((s, k) => { if (k <= i + 1) s.classList.add('wanted'); });
    scenes.forEach((s, k) => {
      s.classList.toggle('in', k <= i); s.classList.toggle('gone', k < i);
      s.classList.toggle('show', k === i); // the others stay visible until their fade is over, then rest
    });
    screens[i].classList.add('seen');
    play(); ready();
  }

  // the sharpest clip this screen can show, not one huge file for everyone
  function file(name) {
    const px = Math.max(innerWidth, innerHeight * (portrait.matches ? 9 / 16 : 16 / 9)) * devicePixelRatio;
    const slow = speed() < 25;
    const size = portrait.matches ? 'tall-1080' : px > 2700 && !slow ? 'wide-2160' : px > 2000 ? 'wide-1440' : 'wide-1080';
    return `media/${name}-${size}.${codec}.mp4`;
  }
  // how fast pictures really arrived on this visit, in megabits a second. A saved copy counts as fast
  function speed() {
    const big = performance.getEntriesByType('resource').filter(e => /media\/.*(avif|webp|jpg)$/.test(e.name) && e.encodedBodySize > 6e4);
    if (!big.length) return 0;
    return Math.max(...big.map(e => e.transferSize ? e.encodedBodySize * 8 / 1000 / Math.max(1, e.responseEnd - e.responseStart) : 1e3));
  }
  async function pickCodec() {
    const [w, h] = portrait.matches ? [1080, 1920] : innerWidth * devicePixelRatio > 2700 ? [3840, 2160] : [2560, 1440];
    try {
      const r = await navigator.mediaCapabilities.decodingInfo({ type: 'file', video: { contentType: 'video/mp4; codecs="av01.0.12M.10"', width: w, height: h, bitrate: 14e6, framerate: 30 } });
      return r.supported && r.smooth && r.powerEfficient ? 'av1' : 'h264';
    } catch { return 'h264'; }
  }
  function clip(i) {
    const s = scenes[i]; if (!s || !codec || !mayMove()) return null;
    let v = s.querySelector('video'); if (v) return v;
    v = document.createElement('video');
    Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'auto', tabIndex: -1, disablePictureInPicture: true });
    v.setAttribute('muted', ''); v.setAttribute('playsinline', '');
    // the clip starts on exactly the same frame as the still under it, so the swap cannot be seen
    const live = () => v.classList.add('live');
    v.requestVideoFrameCallback ? v.requestVideoFrameCallback(live) : v.addEventListener('playing', live, { once: true });
    v.addEventListener('canplaythrough', ready, { once: true });
    v.src = file(s.dataset.clip); s.append(v);
    return v;
  }
  // the clip in the middle, and any clip whose screen has started to come in, are moving. The rest wait
  function play() {
    scenes.forEach((s, k) => {
      const want = !stopped && started && !document.hidden && trip.dataset.on !== '0' && (k === now || near.has(k));
      const v = want ? clip(k) : s.querySelector('video'); if (!v) return;
      if (want) v.paused && v.play().catch(() => {}); else if (!v.paused) v.pause();
    });
  }
  // fetch the next screen's clip, then the one before, each after the current one can play through
  function ready() {
    if (!started || stopped) return;
    for (const k of [now, now + 1, now - 1, now + 2]) { const v = clip(k); if (v && v.readyState < 4) return; }
  }

  // One turn of a mouse wheel, or one push on a trackpad, is often too short for the browser to settle on
  // the next screen: it would spring back. So a push starts the browser's own smooth scroll to the next
  // screen. The event is only listened to, never stopped or delayed. Touch and keys are left alone.
  // A push is everything that arrives without a pause, with its fading tail, so it counts once.
  const root = document.documentElement, rest = document.querySelector('.after-space');
  const last = () => screens.length - (rest ? 0 : 1);
  let stay = 0; // where the page was resting before this push, in screens
  let goal = -1, push = 0, lastAt = 0, lastSize = 0, begun = 0, done;
  addEventListener('wheel', e => {
    if (e.ctrlKey || !e.deltaY || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
    const h = screens[0].offsetHeight, at = scrollY / h, end = last(), t = e.timeStamp;
    const size = Math.abs(e.deltaY) * (e.deltaMode ? 33 : 1), dir = Math.sign(e.deltaY);
    const there = goal >= 0 && (at - goal) * push > -.06 * Math.abs(push);
    const again = t - lastAt > 160 || dir !== Math.sign(push) || (there && size > 20 && (size > lastSize * 1.6 || (size >= lastSize && t - begun > 380)));
    if (again) { push = 0; begun = 0; }
    lastAt = t; lastSize = size; push += dir * size;
    if (!begun && Math.abs(push) > 12) {
      begun = t;
      const from = goal >= 0 ? goal : Math.round(at), next = from + dir;
      goal = at > end + .02 || next > end || next < 0 ? -1 : dir < 0 && stay > end + .02 ? end : next;
    }
    // a push that began further down the page and comes back up stops at the top of that part, never past it
    if (goal < 0 && dir < 0 && at < end - .002 && at > end - 1) goal = end;
    if (goal < 0) return;
    hand(true);
    scrollTo({ top: goal * h, behavior: calm.matches ? 'instant' : 'smooth' });
    clearTimeout(done); done = setTimeout(settle, 200);
  }, { passive: true });
  function settle() {
    if (goal < 0) return;
    if (Math.abs(scrollY - goal * screens[0].offsetHeight) > 2 && performance.now() - lastAt < 1500) { done = setTimeout(settle, 80); return; }
    goal = -1; stay = scrollY / screens[0].offsetHeight;
  }
  // The browser's snapping and the smooth scroll above must never pull against each other. With a mouse or
  // trackpad in hand, snapping is off and the push does the moving. With a finger or a key, snapping does it.
  function hand(mouse) { if (!mouse) goal = -1; root.classList.toggle('mouse', mouse); }
  hand(matchMedia('(hover: hover) and (pointer: fine)').matches);
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse' && e.isTrusted) hand2(); }, { passive: true });
  const hand2 = () => { if (!root.classList.contains('mouse') && !keying) hand(true); };
  let keying = 0;
  addEventListener('touchstart', () => hand(false), { passive: true });
  addEventListener('keydown', e => { if (/^(Arrow|Page|Home|End| $)/.test(e.key)) { goal = -1; hand(/^(Home|End)$/.test(e.key)); /* these two go all the way */ clearTimeout(keying); keying = setTimeout(() => { keying = 0; }, 1200); } });
  // someone who drags the scroll bar and lets go between two screens is brought to the nearer one
  addEventListener('scrollend', () => {
    const at = scrollY / screens[0].offsetHeight, to = Math.round(at); stay = at;
    if (goal < 0 && root.classList.contains('mouse') && at < last() && Math.abs(at - to) > .01) scrollTo({ top: to * screens[0].offsetHeight, behavior: calm.matches ? 'instant' : 'smooth' });
  });

  const middle = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) show(screens.indexOf(e.target)); }), { rootMargin: '-50% 0px -50% 0px' });
  const edge = new IntersectionObserver(es => { es.forEach(e => { const i = screens.indexOf(e.target); e.isIntersecting ? near.add(i) : near.delete(i); }); play(); }, { threshold: 0 });
  screens.forEach(s => { middle.observe(s); edge.observe(s); });
  new IntersectionObserver(([e]) => { trip.dataset.on = e.isIntersecting ? '1' : '0'; play(); }).observe(trip);
  document.addEventListener('visibilitychange', play);

  addEventListener('motion', e => { if (e.detail !== stopped) button.click(); });
  button.addEventListener('click', () => {
    stopped = !stopped; dispatchEvent(new CustomEvent('motion', { detail: stopped })); button.setAttribute('aria-pressed', stopped); button.textContent = document.documentElement.lang === 'en' ? (stopped ? 'Start motion' : 'Stop motion') : (stopped ? 'شغّل الحركة' : 'وقّف الحركة');
    play(); ready();
  });
  function begin() {
    // all stills first, then the clips
    scenes.forEach(s => { s.classList.add('wanted'); s.querySelector('img').loading = 'eager'; });
    if (!mayMove()) return;
    pickCodec().then(c => { codec = c; started = true; document.documentElement.classList.add('can-move'); play(); ready(); warm(); });
  }
  // the first change of picture makes the graphics card prepare its work, which can take a quarter of a
  // second. Do that once now, unseen, so the first swipe is as smooth as the rest
  function warm() {
    const s = scenes[1], v = s.querySelector('video'); if (now !== 0 || !v) return;
    const go = () => { if (now !== 0) return; trip.classList.add('warming'); setTimeout(() => trip.classList.remove('warming'), 900); };
    v.readyState > 1 ? go() : v.addEventListener('loadeddata', go, { once: true });
  }
  const wait = () => setTimeout(begin, 200);
  document.readyState === 'complete' ? wait() : addEventListener('load', wait);
  calm.addEventListener('change', () => { if (calm.matches) { document.documentElement.classList.remove('can-move'); started = false; scenes.forEach(s => s.querySelector('video')?.remove()); } else begin(); });
  // turning the phone: change to the clip made for that shape
  portrait.addEventListener('change', () => { scenes.forEach(s => s.querySelector('video')?.remove()); play(); ready(); });
})();
