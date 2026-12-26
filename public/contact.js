// The message form. It checks the three fields, then opens the visitor's own mail app with the message ready.
// Nothing is sent or stored by this page. With no address set, it says so honestly and keeps what was typed.
{
  const en = document.documentElement.lang === 'en', form = document.querySelector('.note-form'), said = form.querySelector('.said'), to = form.dataset.to;
  const T = en ? { name: 'Write your name', email: 'Write an email address like name@example.com', message: 'Write your message', off: 'The form is not connected to an email address yet, so nothing was sent. Message the festival on Instagram or LinkedIn.', open: 'Your mail app should open with the message ready. Press send there. If it does not open, use Instagram or LinkedIn.', subject: 'Message from the festival website: ' }
    : { name: 'اكتب اسمك', email: 'اكتب بريد مثل name@example.com', message: 'اكتب رسالتك', off: 'الاستمارة بعدها ما مربوطة ببريد، فالرسالة ما اندزّت. راسل المهرجان على إنستغرام أو لينكدإن.', open: 'المفروض ينفتح برنامج البريد والرسالة جاهزة. دوس إرسال هناك. إذا ما انفتح، راسل المهرجان على إنستغرام أو لينكدإن.', subject: 'رسالة من موقع المهرجان: ' };
  const fields = [...form.querySelectorAll('input, textarea')];
  const good = f => f.value.trim() && (f.type !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value.trim()));
  const check = f => { const ok = !!good(f); f.setAttribute('aria-invalid', !ok); document.getElementById(f.id + '-e').textContent = ok ? '' : T[f.name]; return ok; };
  for (const f of fields) f.addEventListener('input', () => { said.textContent = ''; if (f.getAttribute('aria-invalid') === 'true') check(f); });
  form.addEventListener('submit', e => {
    e.preventDefault(); const bad = fields.filter(f => !check(f)); said.textContent = '';
    if (bad.length) { bad[0].focus(); return; }
    if (!to) { said.textContent = T.off; return; }
    const [n, m, t] = fields.map(f => f.value.trim());
    said.textContent = T.open; location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(T.subject + n) + '&body=' + encodeURIComponent(t + '\n\n' + n + '\n' + m);
  });
}
