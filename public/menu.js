// On phones the tabs open from one button. Escape, a link, or the button itself closes them again.
{
  const head = document.querySelector('header'), button = head.querySelector('.menu'), tabs = head.querySelector('nav'), en = document.documentElement.lang === 'en';
  const rest = [...document.querySelectorAll('main, footer')], wide = matchMedia('(min-width: 821px)');
  const set = open => {
    document.documentElement.classList.toggle('menu-open', open); button.setAttribute('aria-expanded', open); rest.forEach(e => { e.inert = open; });
    button.textContent = open ? (en ? 'Close' : 'سد') : (en ? 'Menu' : 'القائمة');
  };
  button.addEventListener('click', () => set(button.getAttribute('aria-expanded') !== 'true'));
  tabs.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  tabs.addEventListener('wheel', e => e.stopPropagation(), { passive: true });
  addEventListener('keydown', e => { if (e.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') { set(false); button.focus(); } });
  // the Arabic tab bar starts with 2027 so it stands farthest right. Read as a list, it belongs at the end
  const [last, before] = en ? [] : tabs.children;
  const order = () => { if (!last) return; wide.matches ? tabs.prepend(last, before) : tabs.append(before, last); };
  order(); wide.addEventListener('change', () => { set(false); order(); });
  addEventListener('pageshow', e => { if (e.persisted) set(false); });
}
