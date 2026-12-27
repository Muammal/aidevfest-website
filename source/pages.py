import re,sys
D=sys.argv[1]
rd=lambda f:open(f'{D}/{f}',encoding='utf8').read()
import os
base=lambda f:open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base',f),encoding='utf8').read()
SHOW_UNIVERSITIES=False # True brings back the participating universities at the end of the partners page (their logos, photos/uni-*.webp, must be put back in the public folder too)
SHOW_VOLUNTEERS=False # True brings back the button on the founders page (the page itself is always built, but only uploaded when True)
def wr(f,s):
    if '<!--universities-->' in s: s=s.replace('<!--universities-->',universities() if SHOW_UNIVERSITIES else '')
    if f.endswith('.html'): s=s.replace('<!--volunteers-->','<a class="btn small" href="volunteers.html">تعرّف على المتطوعين</a>' if SHOW_VOLUNTEERS else '')
    if f.endswith('.html'):
        if 'menu.js' not in s: s=s.replace('</head>','<script src="menu.js" defer></script>\n</head>',1)
        if TG not in s: s=re.sub(r'(<a[^>]*href="'+re.escape(LI)+r'"[^>]*>.*?</a>)',lambda m:m[1]+f'<a href="{TG}">تيليگرام</a>',s,flags=re.S)
        for u,g in SOC.items(): s=re.sub(r'<a[^>]*href="'+re.escape(u)+r'"[^>]*>(?!<svg).*?</a>',lambda m:f'<a class="soc" href="{u}" aria-label="{g[0]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{g[1]}"/></svg></a>',s,flags=re.S)
        # logos beside a button stay together as one group, so none is left alone on a line
        s=re.sub(r'(<a class="btn"[^>]*>[^<]*</a>)((?:<a class="soc".*?</a>)+)',r'\1<div class="socs">\2</div>',s)
        s=re.sub(r'\.\s*(</h[1-6]>)',r'\1',s)
    open(f'{D}/{f}','w',encoding='utf8',newline='\n').write(s)
IG='https://www.instagram.com/aidevfest/';LI='https://www.linkedin.com/company/aidevfest/';TG='https://t.me/AiDevFest'
SOC={IG:('إنستغرام','M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06zm0 3.678a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm7.846-10.405a1.44 1.44 0 11-2.88 0 1.44 1.44 0 012.88 0z'),
 LI:('لينكدإن','M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z'),
 TG:('تيليگرام','M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z')}
NAV=[('2027.html','2027'),('contact.html','تواصل'),('years.html','السنوات'),('speakers.html','المتحدثين'),('partners.html','الشركاء'),('founders.html','المؤسسين')]
def header(cur=''):
    a=''.join(f'<a href="{u}"{" aria-current=\"true\"" if u==cur else ""}>{t}</a>' for u,t in NAV)
    return f'''<header>
  <a href="index.html"><img src="logo/mark_paper_transparent.svg" width="62" height="62" alt="مهرجان مطوري الذكاء الاصطناعي، الصفحة الرئيسية"></a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="tabs">القائمة</button>
  <nav id="tabs" aria-label="صفحات الموقع">{a}</nav>
</header>'''
FOOT=f'''<footer>
  <a href="index.html"><img src="logo/mark_paper_transparent.svg" alt="مهرجان مطوري الذكاء الاصطناعي، الصفحة الرئيسية" width="88" height="88" loading="lazy"></a>
  <ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u,t in NAV[2:]+NAV[1::-1])}</ul>
  <div class="socs"><a href="{IG}">إنستغرام</a><a href="{LI}">لينكدإن</a></div>
  <p class="rights">© مهرجان مطوري الذكاء الاصطناعي. كل الحقوق محفوظة.</p>
</footer>'''
DIM={'robots':(720,1280,720),'hall-wide':(1080,2560,1920),'everyone':(800,1280,853)}
def pic(n,alt,sizes,first=False):
    ws={'panel-hall':(720,1280,1920,2880),'front-guests':(720,1280,2100),'team':(720,1280),'on-stage':(720,1130),'chip-close':(720,1280,1920,2560,3840),'robots':(720,1280),'hall-wide':(1080,1600,2560),'everyone':(800,1280)}.get(n,(720,1280));w,h={'panel-hall':(2880,1616),'front-guests':(2100,2240),'panel-wide':(1280,853),'speaker-and-network':(1280,838),'team':(1280,853),'on-stage':(1130, 635),'chip-close':(3840,1646),'hall-wide':(2560,1920),'everyone':(1280,853)}.get(n,(1280,720))
    src=lambda e:', '.join(f'photos/{n}-{x}.{e} {x}w' for x in ws)
    load='fetchpriority="high"' if first else 'loading="lazy" decoding="async"'
    return f'<picture><source type="image/avif" srcset="{src("avif")}" sizes="{sizes}"><source type="image/webp" srcset="{src("webp")}" sizes="{sizes}"><img src="photos/{n}-{ws[-1]}.webp" alt="{alt}" {load} width="{w}" height="{h}"></picture>'
def clip(n,label,cap,w=608,h=1080):
    return f'<figure><video src="photos/{n}.mp4" poster="photos/{n}.webp" width="{w}" height="{h}" muted loop playsinline preload="none" aria-label="{label}"></video><figcaption>{cap}</figcaption></figure>'
def page(f,title,desc,body,script=False,cur=None):
    wr(f,f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} | مهرجان مطوري الذكاء الاصطناعي</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#070A16">
<script>document.documentElement.classList.add('js')</script>
<link rel="icon" href="logo/mark_paper_transparent.svg" type="image/svg+xml">
<link rel="preload" href="fonts/lalezar-ar.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="styles.css">{'''
<script src="page.js" defer></script>''' if script else ''}
</head>
<body class="inner">
<a class="skip" href="#main">روح للمحتوى</a>
{header(cur or f)}
<main id="main">
{body}
</main>
{FOOT}
</body>
</html>
''')

# ---------- the yearly record. A new year is one more entry in YEARS and one more year page.
en=lambda t:f'<bdi lang="en" dir="ltr">{t}</bdi>'
D26='<time datetime="2026-04-04">4/4/2026</time>'
SES=[('2026-llm-intro.html','ورشة','مقدمة إلى النماذج اللغوية الضخمة','9:30','10:30'),
     ('2026-education.html','جلسة حوارية','الذكاء الاصطناعي في التعليم','10:30','11:30'),
     ('2026-llm-production.html','ورشة','النماذج اللغوية الضخمة في الإنتاج','12:00','1:00'),
     ('2026-private-sector.html','جلسة حوارية','الذكاء الاصطناعي في القطاع الخاص','1:00','2:00')]
YEARS=[('2026','2026.html','أول مهرجان لمطوري الذكاء الاصطناعي بالعراق، بقاعة المؤتمرات بجامعة الفارابي ببغداد.',D26,SES)]
def when(i): return f'<p class="when">{SES[i][1]} <a href="2026.html">بمهرجان 2026</a>، {D26}، من {SES[i][3]} إلى {SES[i][4]} {"الصبح" if i<2 else "الظهر"}.</p>'
def after(i):
    if i<3: return f'<section class="next"><p>وراها چانت {SES[i+1][1]}.</p><a class="btn" href="{SES[i+1][0]}">{SES[i+1][2]}</a></section>'
    return f'<section class="next"><p>وبعدها انفتح معرض المشاريع.</p><a class="btn" href="2026.html">ارجع لمهرجان 2026</a></section>'
def tall(n,label,stop=False,w=720,h=1280): return f'<figure class="tall"><video src="photos/{n}.mp4" poster="photos/{n}.webp" width="{w}" height="{h}" muted loop playsinline preload="none" aria-label="{label}"></video></figure>'
def face(k,n,sizes):
    # no photo yet: a quiet tile with the festival mark, not a stand-in face
    if not k: return '<span class="card none"><img src="logo/mark_paper_transparent.svg" alt="" width="62" height="62" loading="lazy"></span>'
    q=lambda e:', '.join(f'photos/speaker-{k}-{w}.{e} {w}w' for w in (480,960))
    return f'<picture class="card"><source type="image/avif" srcset="{q("avif")}" sizes="{sizes}"><source type="image/webp" srcset="{q("webp")}" sizes="{sizes}"><img src="photos/speaker-{k}-480.webp" alt="{n}" width="960" height="1200" loading="lazy" decoding="async"></picture>'
FW={'muammal':853,'ayham':512,'mohammed':420}
def founder(k,n):
    q=lambda e:', '.join(f'photos/founder-{k}-{w}.{e} {w}w' for w in (360,FW[k]));z='(max-width: 820px) 37vw, 30vw'
    return f'<li><picture class="shot"><source type="image/avif" srcset="{q("avif")}" sizes="{z}"><source type="image/webp" srcset="{q("webp")}" sizes="{z}"><img src="photos/founder-{k}-360.webp" alt="{n}" width="{FW[k]}" height="{FW[k]*5//4}" loading="lazy" decoding="async"></picture><div><h3>{n}</h3><p>مؤسس ومنظّم</p></div></li>'
def took(i): return f'<p class="took">{D26} <bdi dir="ltr">{SES[i][3]} - {SES[i][4]}</bdi></p>'
def faces(l,i=None): return '<ul class="faces">'+''.join(f'<li>{face(k,n,"(max-width: 820px) 46vw, 18vw")}<div><h3>{n}</h3><p>{r}</p>{"" if i is None else took(i)}</div></li>' for k,n,r in l)+'</ul>'
def solo(i,p,ground):
    k,n,r=p;return f'''<section class="flat {ground} solo" id="s{i+1}"><div class="words"><h2><a href="{SES[i][0]}">{SES[i][2]}</a></h2><p>{slot(i)}</p><div class="who"><h3>{n}</h3><p>{r}</p>{took(i)}</div></div>{face(k,n,"(max-width: 820px) 92vw, 34vw")}</section>'''
def panel(i,l,ground): return f'''<section class="flat {ground}" id="s{i+1}"><h2><a href="{SES[i][0]}">{SES[i][2]}</a></h2><p class="slot">{slot(i)}</p>{faces(l,i)}</section>'''
def slot(i): return f'{SES[i][1]}، من {SES[i][3]} إلى {SES[i][4]} {"الصبح" if i<2 else "الظهر"}.'
def people(l): return '<ul class="names on">'+''.join(f'<li><h3>{n}</h3><p>{r}</p></li>' for n,r in l)+'</ul>'

W1=('abdulbaqi','عبدالباقي ضياء',en('Data Scientist and AI Specialist'))
W2=('yousif','يوسف الصفار',en('Senior Data Scientist, NBI'))
EDU=[('raghad','د. رغد الشابندر','رئيسة المركز الوطني للذكاء الاصطناعي'),('dhiaa','د. ضياء جاسم','عميد كلية الذكاء الاصطناعي، جامعة بغداد'),('ayad','د. أياد مراد الطخاخ','عميد كلية الهندسة، جامعة النهرين'),('wajdi','د. وجدي صادق','رئيس قسم هندسة الذكاء الاصطناعي والإنسان الآلي، جامعة النهرين'),('mazin','د. مازن الحكيم','محاور الجلسة، ومساعد رئيس جامعة الفارابي للشؤون العلمية')]
PRV=[('azzawi','محمد العزاوي',en('CEO, IoT Kids')),('hankawi','أحمد الحنكاوي',f'مؤسس منصة حنكة {en("(Hinka.Ai)")}، ومقرر اللجنة الوطنية للتحكيم في {en("ICC Iraq")}'),('kareem','أحمد كريم',en('Software/AI Solutions Architect, CEO of ON-TICKET')),('taha','طه زيد البياتي',en('Senior AI Specialist')),('abdulrahman','عبدالرحمن فيصل',f'محاور الجلسة، {en("CEO, Nabu Academy")}')]
# 2027: nothing is decided, so the page says only that. No date, no hint of one.
def bg27(k,ws,media=''):
    return ''.join(f'<source type="image/{e}" {media} srcset="'+', '.join(f'media/rover-{k}-{w}.{e} {w}w' for w in ws)+'" sizes="'+('max(100vw, 57svh)' if k=='tall' else 'max(100vw, 178svh)')+'">' for e in ('avif','webp'))
def rover(load): return f'''<picture>{bg27('tall',(720,1080,1440),'media="(max-aspect-ratio: 1/1)"')}{bg27('wide',(1280,1920,2560,3840))}<img src="media/rover-wide-1920.jpg" alt="روبوت من روبوتات الفضاء يباوع حواليه، ووراه سما مليانة نجوم" width="3840" height="2160" {load}></picture>'''
NEXT27=f'<section class="later">{rover('loading="lazy" decoding="async"')}<div class="words"><h2><a href="2027.html">2027</a></h2><p lang="en" dir="ltr">TO BE DECIDED</p><a class="btn" href="2027.html">افتح صفحة 2027</a></div></section>'
# ---- contact page. Put the festival's address between the quotes and the form starts working ----
MAIL='aidevfest.iraq@gmail.com'
_pic=lambda k,ws,m='':''.join(f'<source type="image/{t}" {m}{" " if m else ""}srcset="{", ".join(f"media/orion-{k}-{w}.{t} {w}w" for w in ws if __import__("os").path.exists(f"{D}/media/orion-{k}-{w}.{t}"))}" sizes="max(100vw, {"56.25vh" if k=="tall" else "177.8vh"})">' for t in('avif','webp'))
page('contact.html','تواصل','طرق التواصل ويا مهرجان مطوري الذكاء الاصطناعي.',f'''<section class="later reach">
  <picture>{_pic('tall',(720,1080,1440),'media="(max-aspect-ratio: 1/1)"')}{_pic('wide',(1280,1920,2560,3840))}<img src="media/orion-wide-1920.jpg" alt="صحن اتصالات كبير يباوع على سما مليانة نجوم" width="3840" height="2160" fetchpriority="high"></picture>
  <div class="words"><h1>تواصل ويا المهرجان</h1><p>عندك سؤال أو فكرة أو تحب تشارك؟ اكتب رسالة، أو راسل المهرجان على صفحاته.</p>
  <div class="socs"><a href="{IG}">إنستغرام</a><a href="{LI}">لينكدإن</a></div><a class="btn" href="#write">اكتب رسالة</a></div>
</section>
<section class="flat paper" id="write">
  <h2>اكتب رسالة</h2>
  <noscript><p class="under">الاستمارة تحتاج JavaScript. راسل المهرجان على إنستغرام أو لينكدإن.</p></noscript>
  <form class="note-form" novalidate data-to="{MAIL}">
    <div><label for="n">الاسم الكامل</label><input id="n" name="name" autocomplete="name" required aria-describedby="n-e"><p class="err" id="n-e"></p></div>
    <div><label for="e">البريد الإلكتروني</label><input id="e" name="email" type="email" dir="ltr" autocomplete="email" required aria-describedby="e-e"><p class="err" id="e-e"></p></div>
    <div class="full"><label for="m">الرسالة</label><textarea id="m" name="message" rows="6" required aria-describedby="m-e"></textarea><p class="err" id="m-e"></p></div>
    <div class="full"><button class="btn" type="submit">دز الرسالة</button><p class="said" role="status"></p></div>
  </form>
</section>
<script src="contact.js" defer></script>''',False,'contact.html')
wr('contact.js','''// The message form. It checks the three fields, then opens the visitor's own mail app with the message ready.
// Nothing is sent or stored by this page. With no address set, it says so honestly and keeps what was typed.
{
  const en = document.documentElement.lang === 'en', form = document.querySelector('.note-form'), said = form.querySelector('.said'), to = form.dataset.to;
  const T = en ? { name: 'Write your name', email: 'Write an email address like name@example.com', message: 'Write your message', off: 'The form is not connected to an email address yet, so nothing was sent. Message the festival on Instagram or LinkedIn.', open: 'Your mail app should open with the message ready. Press send there. If it does not open, use Instagram or LinkedIn.', subject: 'Message from the festival website: ' }
    : { name: 'اكتب اسمك', email: 'اكتب بريد مثل name@example.com', message: 'اكتب رسالتك', off: 'الاستمارة بعدها ما مربوطة ببريد، فالرسالة ما اندزّت. راسل المهرجان على إنستغرام أو لينكدإن.', open: 'المفروض ينفتح برنامج البريد والرسالة جاهزة. دوس إرسال هناك. إذا ما انفتح، راسل المهرجان على إنستغرام أو لينكدإن.', subject: 'رسالة من موقع المهرجان: ' };
  const fields = [...form.querySelectorAll('input, textarea')];
  const good = f => f.value.trim() && (f.type !== 'email' || /^[^\\\\s@]+@[^\\\\s@]+\\\\.[^\\\\s@]+$/.test(f.value.trim()));
  const check = f => { const ok = !!good(f); f.setAttribute('aria-invalid', !ok); document.getElementById(f.id + '-e').textContent = ok ? '' : T[f.name]; return ok; };
  for (const f of fields) f.addEventListener('input', () => { said.textContent = ''; if (f.getAttribute('aria-invalid') === 'true') check(f); });
  form.addEventListener('submit', e => {
    e.preventDefault(); const bad = fields.filter(f => !check(f)); said.textContent = '';
    if (bad.length) { bad[0].focus(); return; }
    if (!to) { said.textContent = T.off; return; }
    const [n, m, t] = fields.map(f => f.value.trim());
    said.textContent = T.open; location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(T.subject + n) + '&body=' + encodeURIComponent(t + '\\\\n\\\\n' + n + '\\\\n' + m);
  });
}
'''.replace('\\\\','\\'))
page('2027.html','مهرجان 2027','مهرجان مطوري الذكاء الاصطناعي 2027.',f'''<section class="tbd">
  <div class="scape">{rover('fetchpriority="high"')}</div>
  <div class="lamp" aria-hidden="true"></div>
  <div class="words"><h1>مهرجان 2027</h1><p class="flap" lang="en" dir="ltr">TO BE<br>DECIDED</p><a class="btn" href="2026.html">شوف مهرجان 2026</a></div>
</section>
<script src="later.js" defer></script>''',False,'2027.html')

page('speakers.html','المتحدثين','المتحدثين والمحاورين بمهرجان مطوري الذكاء الاصطناعي 2026.',f'''<section class="hero talk">
  {pic('on-stage','متحدث واگف على مسرح مهرجان 2026','(max-aspect-ratio: 16/9) 178vh, 100vw',True)}
  <div class="words"><h1>اللي حچوا على المسرح.</h1><p>كل متحدث ومحاور، ويا السنة واليوم والساعة اللي شارك بيها.</p></div>
</section>
<section class="flat inkflat spoke" id="y2026">
  <h2>2026</h2>
  <div class="on"><p class="date">{D26}</p><p>قاعة المؤتمرات بجامعة الفارابي ببغداد</p></div>
  <ol>{''.join(f'<li><span class="t" dir="ltr">{SES[i][3]} - {SES[i][4]}</span><a href="#s{i+1}">{SES[i][2]}</a><span class="n">{"، ".join(p[1] for p in l)}</span></li>' for i,l in enumerate(([W1],EDU,[W2],PRV)))}</ol>
</section>
{solo(0,W1,'paper')}
{panel(1,EDU,'dusk')}
{solo(2,W2,'sky')}
{panel(3,PRV,'paper')}
{NEXT27}''')

page('years.html','السنوات','سجل مهرجان مطوري الذكاء الاصطناعي، سنة بسنة: شنو صار، ومنو حچى، وشنو انشرح.',f'''<section class="hero">
  {pic('everyone','كل اللي بقوا لنهاية مهرجان 2026، واگفين سوا على المسرح','(max-aspect-ratio: 3/2) 150vh, 100vw',True)}
  <div class="words"><h1>كل سنة وسالفتها.</h1><p>هنا محفوظ شنو صار بكل مهرجان: الورشات، والجلسات، والناس اللي حچوا.</p></div>
</section>
'''+NEXT27+'''
<section class="flat paper">
'''+'\n'.join(f'''  <article class="year">
    <h2><a href="{u}">{y}</a></h2>
    <div><p>{t}</p><p class="date">{d}</p></div>
    <ul>{''.join(f'<li><a href="{s[0]}">{s[2]}</a><span>{s[1]}</span></li>' for s in ss)}</ul>
    <a class="btn" href="{u}">شوف سنة {y} كلها</a>
  </article>''' for y,u,t,d,ss in YEARS)+'''
</section>''')

row=lambda i:f'<li><a href="{SES[i][0]}"><span class="t">{SES[i][3]}</span><span class="h">{SES[i][2]}</span><span class="k">{SES[i][1]}</span></a></li>'
small=lambda t,h:f'<li class="small"><span class="t">{t}</span><span class="h">{h}</span></li>'
page('2026.html','مهرجان 2026','أول مهرجان لمطوري الذكاء الاصطناعي بالعراق، 4/4/2026 بجامعة الفارابي: ورشتين وجلستين حواريتين ومعرض مشاريع.',f'''<section class="hero">
  {pic('hall-from-the-aisle','الجمهور بقاعة جامعة الفارابي، يباوع على المسرح بمهرجان 2026','(max-aspect-ratio: 16/9) 178vh, 100vw',True)}
  <div class="words"><h1>مهرجان 2026</h1><p>{D26}، قاعة المؤتمرات بجامعة الفارابي ببغداد. أول مهرجان لمطوري الذكاء الاصطناعي بالعراق.</p></div>
</section>
<section class="flat paper split">
  <div class="words"><h2>من 25 جامعة، لقاعة وحدة.</h2><p>أساتذة وطلاب ومختصين اجوا من 25 جامعة عراقية. نظّموه المؤسسين ويا 29 متطوع، بالتنسيق ويا المركز الوطني للذكاء الاصطناعي.</p><p>بدا الصبح بالنشيد الوطني، وقراءة الفاتحة على أرواح الشهداء، وكلمة رئيس جامعة الفارابي.</p><a href="founders.html">تعرّف على اللي نظّموه</a></div>
  <figure>{pic('robots','روبوتين گدام مسرح مهرجان 2026، واحد يمشي على رجلين وواحد على أربعة','(max-width: 820px) 142vw, 60vw')}</figure>
</section>
<section class="flat dusk" id="day">
  <h2>ورشتين، وجلستين، ومعرض.</h2>
  <p class="under">جدول اليوم مثل ما انّشر. افتح أي وحدة وشوف منو حچى.</p>
  <ol class="day">{small('9:00','تسجيل الحضور')}{row(0)}{row(1)}{small('11:30','استراحة الفطور والگهوة')}{row(2)}{row(3)}{small('2:00','المساحة المفتوحة: معرض مشاريع، وفعاليات، وهدايا')}</ol>
</section>
<section class="was">
  <figure class="hall">{pic('hall-wide','القاعة مليانة بمهرجان 2026، والمسرح على اليمين','(max-width: 820px) 104svh, 100vw')}</figure>
  <h2>هيچ چانت القاعة.</h2>
  <div class="clips">
    {clip('hall-from-behind','الجمهور من ورا، يباوع على المسرح','الكل يباوع على المسرح.')}
    {clip('workshop-text','متحدث يمشي گدام شاشة مكتوب عليها: نصوص هواية','ورشة: منين يتعلّم النموذج؟',720,1280)}
    {clip('robot-dog','كلب آلي يتمشى بالقاعة','وواحد من الضيوف.')}
  </div>
</section>
<section class="flat sky split theme">
  <div class="words"><h2>موضوع السنة: النماذج اللغوية.</h2><p>المهرجان حچى عنها من عين المطوّر: شلون تنبني؟ شلون تتدرّب؟ وشلون يصير بيها منتج يشتغل؟</p><p>الكلام النظري أقل، والبناء أكثر.</p></div>
  <div class="fair"><h2>وبالأخير، المعرض.</h2><p>طلاب عرضوا مشاريعهم بالذكاء الاصطناعي والروبوتات على الأساتذة وناس الشركات.</p></div>
</section>
<section class="end" aria-label="صورة الختام">{pic('everyone','كل اللي بقوا لنهاية مهرجان 2026، واگفين سوا على المسرح','(max-width: 820px) 700px, 100vw')}
  <div class="next"><p>هاليوم ما صار وحده.</p><a class="btn" href="partners.html">شوف منو وگف ويا المهرجان</a></div>
</section>''',True,'years.html')

# workshop 1
ODDS=[('تفاحة','88.5'),('شاورمة','80.2'),('هوت دوگ','55.5'),('پيتزا','50.1'),('دونات','22.2')]
page('2026-llm-intro.html','ورشة: مقدمة إلى النماذج اللغوية الضخمة','ورشة عبدالباقي ضياء بمهرجان 2026: شلون النموذج اللغوي يتوقّع الكلمة الجاية، ومنين يتعلّم.',f'''<section class="flat split lead">
  <div class="words"><h1>مقدمة إلى النماذج اللغوية الضخمة</h1>{when(0)}<div class="by face">{face(W1[0],W1[1],"9rem")}<div><h2>عبدالباقي ضياء</h2><p>{en('Data Scientist and AI Specialist')}</p></div></div></div>
  {tall('workshop-rnn','المتحدث من ورا، يشرح شريحة عن قراءة الجملة كلمة كلمة',True)}
</section>
<section class="flat paper">
  <h2>علي راح ياكل شنو؟</h2>
  <p class="under">عقلك كمّل الجملة وحده، والنموذج يسوي نفس الشي. هاي الكلمات والنسب من شريحة الورشة: كل ما تكبر النسبة، تزيد فرصة الكلمة.</p>
  <ol class="odds">{''.join(f'<li style="--p:{p}"><b>{w}</b><span>{p}%</span></li>' for w,p in ODDS)}</ol>
  <p>النموذج ما عنده خبرة حياتية. شاف جمل هواية ناقصة، وتدرّب يخمّن الكلمة المفقودة، لحد ما صار شاطر بيها.</p>
</section>
<section class="flat dusk">
  <h2>ليش النماذج القديمة تتعثّر؟</h2>
  <p class="under">قبل النماذج الحالية، چانت الشبكات المتكررة {en('(RNN)')} تقرأ الجملة كلمة كلمة. الورشة وگفت على مشاكلها:</p>
  <ul class="points"><li><h3>تنسى</h3><p>من تطول الجملة، يضيع أولها.</p></li><li><h3>تتعب بالتعلّم</h3><p>إشارة التصحيح تضعف كل ما ترجع لورا.</p></li><li><h3>بطيئة</h3><p>لازم تخلّص كلمة حتى تبدي باللي بعدها.</p></li><li><h3>ما تفهم السياق</h3><p>«علي يلعب كرة القدم» تشوفها أربع كلمات، وحدة ورا وحدة.</p></li></ul>
</section>
<section class="flat sky split">
  <div class="words"><h2>ومنين يتعلّم؟</h2><p>من نصوص هواية: الإنترنت، والكتب، وكتابات الناس. ومن الأمثلة اللي انعرضت مشروع غوتنبرغ، مكتبة كتب مجانية.</p><h3>بس الكمبيوتر ما يقرأ.</h3><p>أول شي يتقطّع النص لأجزاء صغيرة اسمها {en('Tokens')}، وبعدها كل جزء ياخذ رقم يمثّله. هيچ جملة مثل هاي تصير أربع أجزاء:</p><ul class="cut"><li>مهرجان</li><li>مطوري</li><li>الذكاء</li><li>الاصطناعي</li></ul></div>
  {tall('workshop-text','المتحدث يمشي گدام شاشة مكتوب عليها: نصوص هواية')}
</section>
{after(0)}''',True,'years.html')

page('2026-education.html','جلسة: الذكاء الاصطناعي في التعليم','جلسة حوارية بمهرجان 2026: الذكاء الاصطناعي في التعليم، ومنو چان على المسرح.',f'''<section class="hero">
  {pic('front-rows-side','الصفوف الأولى بقاعة جامعة الفارابي، والمسرح بصفّها','(max-aspect-ratio: 16/9) 178vh, 100vw',True)}
  <div class="words"><h1>الذكاء الاصطناعي في التعليم</h1>{when(1)}</div>
</section>
<section class="flat paper">
  <h2>منو چان على المسرح؟</h2>
  {faces(EDU)}
</section>
{after(1)}''',False,'years.html')

STEPS=[('السؤال يصير أرقام','نموذج يحوّل الكلام إلى قائمة أرقام تمثّل معناه.'),('الأرقام تتقارن','النظام يقيس شگد السؤال قريب من كل مقطع مخزون عنده.'),('الأقرب يطلع أول','ياخذ المقاطع اللي معناها أقرب للسؤال.'),('النموذج يجاوب منها','فيعتمد على معلوماتك، مو بس على اللي تعلّمه قبل.')]
page('2026-llm-production.html','ورشة: النماذج اللغوية الضخمة في الإنتاج','ورشة يوسف الصفار بمهرجان 2026: من نموذج يحچي إلى تطبيق حقيقي يشتغل.',f'''<section class="flat split lead">
  <div class="words"><h1>النماذج اللغوية الضخمة في الإنتاج</h1>{when(2)}<div class="by face">{face(W2[0],W2[1],"9rem")}<div><h2>يوسف الصفار</h2><p>{en('Senior Data Scientist, NBI')}</p></div></div></div>
  {tall('speaker-silhouette','المتحدث گدام شاشة عنوانها: شنو هي المتجهات، وليش مهمة؟',True,608,1080)}
</section>
<section class="flat paper split">
  <div class="words"><h2>شلون يعرف معلومات شركتك؟</h2><p>الطريقة اسمها {en('Retrieval Augmented Generation')}: قبل لا يجاوب، يدوّر.</p><ol class="steps">{''.join(f'<li><h3>{a}</h3><p>{b_}</p></li>' for a,b_ in STEPS)}</ol></div>
  {tall('workshop-rag','المتحدث من ورا، يشرح رسم البحث بين المتجهات')}
</section>
<figure class="close">{pic('chip-close','صورة قريبة لمعالج، تبيّن آلاف الدوائر الصغيرة','(max-width: 820px) 130vw, 100vw')}<figcaption>صورة حقيقية من قريب لمعالج {en('Tesla P100')}، واحد من المعالجات اللي تتدرّب وتشتغل عليها النماذج.</figcaption></figure>
<section class="flat dusk">
  <h2>من نموذج يحچي، لنموذج يشتغل.</h2>
  <ul class="points"><li><h3>أكثر من نموذج</h3><p>بدل نموذج واحد لكل شي، عدة نماذج تتعاون.</p></li><li><h3>يستخدم أدوات</h3><p>يتصل بخدمات خارجية، مثلاً يفتح طلب شغل بـ{en('Jira')} أو يوصل لخدمة دفع.</p></li><li><h3>جوابه ينفحص</h3><p>يتدرّب على أجوبة تنفحص، وياخذ مكافأة على الصحيح منها.</p></li></ul>
</section>
<section class="flat sky">
  <h2>أدوات انشرحت قبل المهرجان</h2>
  <div class="ways"><div><h3>{en('LangChain')}</h3><p>مكتبة مفتوحة المصدر تربط النموذج ويا بياناتك وقواعدها وخدماتها. كل خطوة تسلّم اللي بعدها، وتگدر تبني بيها وكيل يقرر شنو يسوي وأي أداة يستخدم.</p></div><div><h3>{en('Hugging Face')}</h3><p>منصة يتشارك بيها المطورين النماذج والبيانات. تجرّب النموذج من المتصفح، وتنزّله، وتستخدمه بتطبيقك.</p></div></div>
</section>
{after(2)}''',True,'years.html')

page('2026-private-sector.html','جلسة: الذكاء الاصطناعي في القطاع الخاص','جلسة حوارية بمهرجان 2026: الذكاء الاصطناعي في القطاع الخاص، ومنو چان على المسرح.',f'''<section class="hero">
  {pic('hall-wide','القاعة مليانة بمهرجان 2026، والمسرح على اليمين','(max-aspect-ratio: 4/3) 134vh, 100vw',True)}
  <div class="words"><h1>الذكاء الاصطناعي في القطاع الخاص</h1>{when(3)}</div>
</section>
<section class="flat paper">
  <h2>منو چان على المسرح؟</h2>
  {faces(PRV)}
</section>
{after(3)}''',False,'years.html')

# ---------- partners
UNIS=[('mustansiriyah', 'الجامعة المستنصرية', 420, 419), ('baghdad', 'جامعة بغداد', 420, 420), ('nahrain', 'جامعة النهرين', 249, 294), ('technology', 'الجامعة التكنولوجية', 210, 210), ('iraqia', 'الجامعة العراقية', 281, 308), ('mtu', 'الجامعة التقنية الوسطى', 420, 414), ('karkh', 'جامعة الكرخ للعلوم', 219, 202), ('karbala', 'جامعة كربلاء', 325, 420), ('farabi', 'جامعة الفارابي', 420, 420), ('auib', 'الجامعة الأمريكية في العراق - بغداد', 320, 320), ('bayan', 'جامعة البيان', 310, 310), ('uruk', 'جامعة أوروك', 420, 377), ('esraa', 'جامعة الإسراء', 420, 417), ('ashur', 'جامعة آشور', 247, 247), ('shaab', 'جامعة الشعب', 257, 238), ('sadiq', 'جامعة الإمام جعفر الصادق', 420, 420), ('mamoon', 'جامعة المأمون', 420, 419), ('nukhba', 'جامعة النخبة', 420, 273), ('kadhum', 'كلية الإمام الكاظم', 344, 394), ('mansour', 'كلية المنصور الجامعة', 268, 344), ('khaldun', 'كلية ابن خلدون الجامعة', 420, 416), ('toosi', 'جامعة الشيخ الطوسي', 154, 156), ('osool', 'كلية أصول العلم الجامعة', 152, 154)]
def unis(): return '<ul class="unis">'+''.join(f'<li><img src="photos/uni-{k}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"><p>{n}</p></li>' for k,n,w,h in UNIS)+'</ul>'
def universities(): return f'''
<section class="flat paper">
  <h2>الجامعات المشاركة</h2>
  {unis()}
</section>'''
def org(n,name,role,w,h,lang=''):
    nm=f'<bdi lang="en">{name}</bdi>' if lang else name
    return f'''    <li><div class="logo"><img src="photos/partner-{n}.webp" alt="" width="{w}" height="{h}" loading="lazy"></div><div><h3><a href="{ORG[n]}">{nm}</a></h3>{f"<p>{role}</p>" if role else ""}</div></li>'''
# each organisation's own page. The national centre's site and Sippar's site did not work when checked, so those two use their Facebook pages
ORG={'farabi':'https://alfarabiuc.edu.iq/','sippar':'https://www.facebook.com/sipparngoiq/','hinka':'https://www.linkedin.com/company/hinkaai/','national-center':'https://www.facebook.com/natinoal.ai.center/','makers':'https://www.linkedin.com/company/makersofbaghdad/','iot-kids':'https://www.linkedin.com/company/iotkids/'}
page('partners.html','الرعاة والشركاء','الجهات اللي رعت مهرجان 2026 واللي اشتغلت حتى يصير.',f'''<section class="hero screen">
  {pic('stage-from-seats','متحدث على المسرح، وشعارات الرعاة على الشاشة وراه','(max-aspect-ratio: 16/9) 178vh, 100vw',True)}
  <div class="words"><h1>منو وگف ويا المهرجان؟</h1><p>الجهات اللي رعت مهرجان 2026، واللي اشتغلت حتى يصير.</p></div>
</section>
<section class="flat paper">
  <h2>الرعاة</h2>
  <ul class="orgs">
{org('farabi','جامعة الفارابي','رعت المهرجان، واستضافته بقاعتها.',640,622)}
{org('sippar','سيپار','منظمة لتطوير الاقتصاد الرقمي والتنمية المستدامة.',307,302)}
{org('hinka','Hinka','منصة عراقية تجاوب على أسئلة القانون بالذكاء الاصطناعي.',658,202,'en')}
  </ul>
</section>
<section class="flat sky">
  <h2>الشركاء</h2>
  <ul class="orgs three">
{org('national-center','المركز الوطني للذكاء الاصطناعي','تابع لمكتب رئيس مجلس الوزراء.',266,249)}
{org('makers','Makers of Baghdad','',195,227,'en')}
{org('iot-kids','IoT Kids','',227,258,'en')}
  </ul>
</section>
<section class="flat dusk ask">
  <h2>تحب توگف ويا المهرجان؟</h2>
  <p>إذا عندك شركة أو جامعة أو فريق، راسل المهرجان وگول شنو تحب تقدّم للمطورين.</p>
  <div class="go"><a class="btn" href="contact.html">تواصل ويا المهرجان</a><a href="{IG}">إنستغرام</a><a href="{LI}">لينكدإن</a></div>
</section><!--universities-->''')

# ---------- founders
F=[('muammal','مؤمل عباس فاضل','مؤسس ومنظّم'),('mohammed','محمد نافع ناظم','مؤسس ومنظّم'),('ayham','أيهم حامد نافع','مؤسس ومنظّم')]
EARTH=re.search(r'data-clip="earth">\s*(<picture>.*?</picture>)',base('index.html'),re.S).group(1).replace('loading="lazy" decoding="async"','fetchpriority="high"').replace('alt=""','alt="الأرض بالليل، وأضوية الشرق الأوسط ظاهرة عليها"')
page('founders.html','المؤسسين','ثلاثة أسّسوا مهرجان مطوري الذكاء الاصطناعي.',f'''<section class="hero night">
  {EARTH}
  <div class="words"><h1>ثلاثة بدوها.</h1></div>
</section>
<section class="flat paper">
  <h2>المؤسسين</h2>
  <ul class="faces three">{''.join(founder(k,n) for k,n,_ in F)}</ul>
</section>
<section class="flat dusk split team">
  <div class="words"><h2>29 متطوع.</h2><p>اشتغلوا حتى يصير المهرجان.</p><div class="go"><!--volunteers--><a href="2026.html">شوف شلون چان اليوم</a></div></div>
  <figure>{pic('team','صورة جماعية لمنظمين ومتطوعين بقاعة مهرجان 2026','(max-width: 1100px) 100vw, 64vw')}</figure>
</section>''')

wr('later.js','''// 2027. Nothing is decided yet, so the letters cannot make up their mind, the robot keeps looking around,
// and a light follows the pointer or the finger. People who ask their device for less motion get a still page.
{
  const box = document.querySelector('.tbd'), sky = box.querySelector('.scape'), lamp = box.querySelector('.lamp'), flap = box.querySelector('.flap');
  const calm = matchMedia('(prefers-reduced-motion: reduce)'), tall = matchMedia('(max-aspect-ratio: 1/1)');
  if (calm.matches) {}
  else document.fonts.ready.then(start);

  function start() {
    let seen = true, video = null, frame = 0, timer = 0;
    const on = () => seen && !document.hidden;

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
    const spin = (i, n, wait) => { let k = 0; const step = () => { put(i, k++ < n ? other() : i.dataset.c); if (k <= n) setTimeout(step, 75 + k * 9); }; setTimeout(step, wait); };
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
      const px = Math.max(innerWidth, innerHeight * (tall.matches ? 9 / 16 : 16 / 9)) * devicePixelRatio, still = performance.getEntriesByType('resource').filter(e => /media\\/rover/.test(e.name) && e.encodedBodySize > 6e4),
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
    document.readyState === 'complete' ? robot() : addEventListener('load', robot, { once: true }); run();
  }
}
''')

wr('find.js','''// Finds a volunteer by any part of the name. Different ways of writing the same letter count as the same.
{
  const list = document.querySelector('.crowd'), box = document.querySelector('#who'), out = document.querySelector('#found'), all = [...list.children];
  const plain = t => t.toLowerCase().normalize('NFKD').replace(/[\\u064B-\\u065F\\u0670\\u0640\\u0300-\\u036f]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/\\s+/g, ' ').trim();
  const names = all.map(li => plain(li.querySelector('h3').textContent));
  const say = document.documentElement.lang === 'en' ? n => n === 0 ? 'No volunteer with this name' : n === 1 ? '1 volunteer' : n + ' volunteers' : n => n === 0 ? 'ماكو متطوع بهذا الاسم' : n === 1 ? 'متطوع واحد' : n === 2 ? 'متطوعين اثنين' : n < 11 ? n + ' متطوعين' : n + ' متطوع';
  box.addEventListener('input', () => {
    const words = plain(box.value).split(' ').filter(Boolean), hit = all.filter((li, i) => words.every(w => names[i].includes(w)));
    list.replaceChildren(...hit); out.textContent = say(hit.length);
  });
}
''')

# ---------- volunteers: fill as (photo key, name). An empty one shows the festival mark and a blank name.
VOL=[('','')]*29
page('volunteers.html','المتطوعين','متطوعين مهرجان مطوري الذكاء الاصطناعي 2026.',f'''<section class="hero screen">
  {pic('everyone','كل اللي بقوا لنهاية مهرجان 2026، واگفين سوا على المسرح','(max-aspect-ratio: 16/9) 178vh, 100vw',True)}
  <div class="words"><h1>{len(VOL)} متطوع</h1><p>اشتغلوا حتى يصير مهرجان 2026.</p></div>
</section>
<section class="flat paper">
  <h2>المتطوعين</h2>
  <form class="find" role="search" onsubmit="return false"><label for="who">دوّر على متطوع</label><input id="who" type="search" autocomplete="off" placeholder="اكتب الاسم" aria-describedby="found"><p id="found" role="status">{len(VOL)} متطوع</p></form>
  <ul class="faces crowd">{''.join(f'<li>{face(k,n,"(max-width: 820px) 46vw, 18vw")}<div><h3>{n or "الاسم"}</h3></div></li>' for k,n in VOL)}</ul>
  <p class="back"><a href="founders.html">ارجع للمؤسسين</a></p>
</section>
<script src="find.js" defer></script>''',False,'founders.html')

# ---------- home
s=base('index.html')
def scr(i,h,p,link,note=''):
    global s
    m=re.search(rf'(<section class="space-screen" id="{i}">\s*).*?(\s*</section>)',s,re.S);assert m
    s=s[:m.start()]+m.group(1)+f'<div class="words"><h2>{h}</h2><p>{p}</p>{note}{link}</div>'+m.group(2)+s[m.end():]
b=lambda u,t:f'<a class="btn" href="{u}">{t}</a>'
for x in ('saturn','andromeda','earth'):  # fewer 3D screens: the astronaut, the chip and the big dish stay
    s,n1=re.subn(rf'\s*<div class="scene" data-clip="{x}">.*?</picture>\s*</div>','',s,flags=re.S);s,n2=re.subn(rf'\s*<section class="space-screen" id="{x}">.*?</section>','',s,flags=re.S);assert (n1,n2)==(1,1),(x,n1,n2)
scr('pillars','يوم كامل<br>للذكاء الاصطناعي.','مهرجان 2026 جمع ناس من 25 جامعة، بورشتين، وجلستين حواريتين، ومعرض مشاريع.',f'<div class="go">{b("2026.html","شوف مهرجان 2026")}{b("speakers.html","تعرّف على المتحدثين")}</div>')
scr('home','أخبار المهرجان أول بأول.','صور من المهرجان، وتعريف بالمتحدثين والشركاء، وشرح أفكار الذكاء الاصطناعي، كلها على إنستغرام ولينكدإن.',f'<div class="go">{b(IG,"إنستغرام")}{b(LI,"لينكدإن")}</div>')
s=re.sub(r'<header>.*?</header>',lambda m:header(),s,flags=re.S)
# numbers of the 2026 festival: registered, governorates, universities, attended (approximately)
REG,GOV,UNI,CAME=969,17,25,870
FACTS=f'<p class="yr" id="yr">بمهرجان 2026:</p><ul class="facts" aria-labelledby="yr"><li><b>{REG}</b> سجّلوا</li><li>حوالي <b>{CAME}</b> حضروا</li><li><b>{GOV}</b> محافظة</li><li><b>{UNI}</b> جامعة</li></ul>'
s,n=re.subn(r'(id="cliffs">\s*<div class="words"><h1>.*?</h1><p>.*?</p>)',lambda m:m.group(1)+FACTS,s,flags=re.S);assert n==1
a=s.index('<div class="after-space">');z=s.index('</main>')
s=s[:a]+f'''<div class="after-space">
<section class="flat paper count">
  <h2>مهرجان 2026 بالأرقام</h2>
  <dl>
    <div class="big"><dt>شخص سجّلوا</dt><dd>{REG}</dd></div>
    <div class="big{'' if CAME else ' wait'}"><dt>حضروا يوم المهرجان تقريباً</dt><dd>{CAME or '؟'}</dd></div>
    <div><dt>محافظة</dt><dd>{GOV}</dd></div>
    <div><dt>جامعة</dt><dd>{UNI}</dd></div>
    <div><dt>متحدث ومحاور</dt><dd>{len(EDU)+len(PRV)+2}</dd></div>
    <div><dt>متطوع</dt><dd>{len(VOL)}</dd></div>
  </dl>
</section>
<section class="flat dusk split info">
  <div class="words"><h2>شنو صار بمهرجان 2026؟</h2><p>{D26}، قاعة المؤتمرات بجامعة الفارابي ببغداد.</p>
    <ol>{''.join(f'<li><span>{x[3]} - {x[4]}</span><a href="{x[0]}">{x[2]}</a><small>{x[1]}</small></li>' for x in SES)}<li><span>2:00</span><a href="2026.html">معرض المشاريع</a></li></ol></div>
  <figure>{pic('front-guests','الجمهور والضيوف بالصفوف الأولى بمهرجان 2026','(max-width: 1100px) 100vw, 50vw')}</figure>
</section>
<section class="flat ink shots">
  <h2>من داخل القاعة</h2>
  <div class="wall">
    {pic('panel-hall','خمس متحدثين بجلسة الذكاء الاصطناعي في القطاع الخاص، والجمهور گدامهم','(max-width: 820px) 100vw, 67vw')}
    {pic('speaker-and-network','متحدث يأشّر على رسمة شبكة على الشاشة','(max-width: 820px) 50vw, 34vw')}
    {pic('stage-over-shoulders','متحدث على المنصة، من بين الجمهور','(max-width: 820px) 50vw, 34vw')}
    {pic('audience-and-phone','الجمهور بالقاعة، ووحدة تصوّر المسرح بموبايلها','(max-width: 820px) 100vw, 50vw')}
    {pic('stage-from-seats','المسرح والشاشة الچبيرة من نص القاعة','(max-width: 820px) 100vw, 48vw')}
  </div>
</section>
<section class="flat paper split" id="what">
  <div class="words"><h2>تجي بسؤال، وترجع بفكرة.</h2><p>بمهرجان 2026، الطلاب گعدوا يمّ المهندسين، والروبوتات وگفت گدام المسرح. وأحلى السوالف صارت بين المحاضرات.</p><a href="2026.html">شوف مهرجان 2026</a></div>
  <figure>{pic('robots','روبوتين گدام مسرح مهرجان 2026، واحد يمشي على رجلين وواحد على أربعة','(max-width: 820px) 142vw, 60vw')}</figure>
</section>
<section class="end" aria-label="صورة من المهرجان">{pic('everyone','كل اللي بقوا لنهاية مهرجان 2026، واگفين سوا على المسرح','(max-width: 820px) 700px, 100vw')}</section>
{FOOT}
</div>
'''+s[z:]
s=s.replace('<script src="page.js" defer></script>\n','')
REN=[('andromeda','lagoon'),('saturn','m31'),('cliffs','horsehead'),('pillars','chip')]
for a_,b_ in REN: s=s.replace(f'media/{a_}-',f'media/{b_}-').replace(f'data-clip="{a_}"',f'data-clip="{b_}"').replace(f'id="{a_}"',f'id="{b_}"').replace(f'#{a_}"',f'#{b_}"')
s=s.replace('media/home-','media/orion-').replace('data-clip="home"','data-clip="orion"').replace('id="home"','id="orion"').replace('#home"','#orion"')
wr('index.html',re.sub(r'\s*<button class="btn (?:still|quiet)".*?</button>','',s,flags=re.S).replace('انزل ويانا','انزل وشوف').replace('href="#m31"','href="#chip"'))

# ---------- page.js
wr('menu.js','''// On phones the tabs open from one button. Escape, a link, or the button itself closes them again.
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
''')
wr('page.js','''// Short festival clips play only while they are on screen.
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
''')

# ---------- styles
c=base('styles.css')
i=c.index('/* choices */');j=c.index('/* close */');c=c[:i]+c[j:]
c=re.sub(r"\.end \.words \{.*?\}\n",'',c);c=re.sub(r"\.end \.mark \{.*?\}\n",'',c);c=re.sub(r"  \.pair \{ gap.*?\n",'',c)
c=c.replace('header nav { display: none; } header .btn { margin-inline-start: auto; min-height: 48px; padding-inline: 24px; } ','header { gap: 12px; } header nav { gap: clamp(12px, 4.4vw, 24px); } header nav a { font-size: clamp(.92rem, 4vw, 1.05rem); white-space: nowrap; } ')
c=c.replace(".thanks { scroll-snap-type: none; } html:has(.thanks) { scroll-snap-type: none; }\n.thanks header .btn { margin-inline-start: auto; }\n",'')
c=c.replace("header .btn { padding-block: 0; }\n",'header nav a[aria-current] { text-decoration: underline; }\n')
k=c.index('/* credits page */')
c=c[:k]+'''/* the other pages: one real photo from the festival, then flat sections */
html:has(.inner) { scroll-snap-type: none; }
.hero { position: relative; isolation: isolate; min-height: min(100svh, 62vw); display: grid; align-items: end; padding: 10rem var(--gutter) clamp(3rem, 6vw, 6rem); background: var(--ink); overflow: clip; }
.hero picture { display: contents; } .hero img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: -2; }
.hero::before { content: ""; position: absolute; inset: 0; z-index: -1; mix-blend-mode: multiply; background: linear-gradient(to bottom, color-mix(in srgb, var(--deep) 88%, white) 0 5rem, transparent 13rem), linear-gradient(to top, var(--deep) 0 20%, color-mix(in srgb, var(--deep) 88%, white) 44%, white 78%); }
.hero .words { display: grid; gap: clamp(.9rem, 1.6vw, 1.6rem); } .hero h1 { font-size: clamp(3.1rem, 8vw, 8.4rem); }
.go { display: flex; flex-wrap: wrap; align-items: center; gap: .9rem 1.75rem; }
.space-screen .go { gap: .75rem; }
.clips.second { grid-template-columns: 3fr 4fr 5fr; padding-inline: 0 var(--gutter); margin-block-start: clamp(2.5rem, 6vw, 6rem); }
.clips.second figure:nth-child(1) { margin-block-start: clamp(1.875rem, 6vw, 6.25rem); } .clips.second figure:nth-child(1) figcaption { padding-inline-start: 1rem; } .clips.second figure:nth-child(1) video { aspect-ratio: 9/16; } .clips.second figure:nth-child(2) { margin-block-start: 0; } .clips.second figure:nth-child(3) { margin-block-start: clamp(3.75rem, 10vw, 10rem); } .clips.second figure:nth-child(3) video { aspect-ratio: 4/5; }
.next { padding: clamp(3rem, 6vw, 6rem) var(--gutter); display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 1.5rem; } .next p { font: 400 clamp(1.9rem, 3.8vw, 3.8rem)/1.2 var(--font-head); }
/* this picture is already dark: only the menu and the words get a little shade */
.hero.night::before { background: linear-gradient(to bottom, color-mix(in srgb, var(--deep) 88%, white) 0 5rem, transparent 10rem), linear-gradient(to top, var(--deep) 0 12%, color-mix(in srgb, var(--deep) 45%, white) 34%, white 60%); }
/* partners: a wide row for each sponsor, then three partners side by side */
.unis { --n: 6; --g: clamp(1.25rem, 3vw, 3.5rem); list-style: none; margin: clamp(2.5rem, 5vw, 5rem) 0 0; padding: 0; display: flex; flex-wrap: wrap; justify-content: center; gap: clamp(2.5rem, 4vw, 4.5rem) var(--g); }
.unis li { width: calc((100% - (var(--n) - 1) * var(--g)) / var(--n) - .1px); text-align: center; } .unis img { display: block; margin-inline: auto; width: auto; max-width: 100%; height: clamp(5.5rem, 8vw, 9rem); object-fit: contain; mix-blend-mode: multiply; } .unis p { margin: 1rem 0 0; font-size: 1rem; line-height: 1.5; }
@media (max-width: 1000px) { .unis { --n: 4; } } @media (max-width: 620px) { .unis { --n: 3; --g: 1rem; } .unis p { font-size: .875rem; } }
.orgs { list-style: none; margin: clamp(2.5rem, 5vw, 5rem) 0 0; padding: 0; } .orgs h3 { font-size: clamp(1.9rem, 4vw, 4rem); } .orgs li { position: relative; } .orgs h3 a { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .22em; border: 0; color: inherit; } .orgs h3 a::after { content: ""; position: absolute; inset: 0; } .orgs h3 a:focus-visible { outline: none; } .orgs h3 a:focus-visible::after { outline: 3px solid currentColor; outline-offset: 4px; } .orgs .logo { transition: transform .18s ease-out; } @media (hover: hover) { .orgs li:hover h3 a { text-decoration-thickness: 4px; } .orgs li:hover .logo { transform: scale(1.04); } } @media (prefers-reduced-motion: reduce) { .orgs .logo { transition: none; } .orgs li:hover .logo { transform: none; } }
.orgs:not(.three) li { display: grid; grid-template-columns: clamp(7.5rem, 22vw, 20rem) 1fr; gap: clamp(1.25rem, 5vw, 6rem); align-items: center; padding-block: clamp(1.5rem, 3vw, 3rem); border-block-start: 2px solid color-mix(in srgb, var(--ink) 22%, transparent); }
.orgs .logo { position: relative; height: clamp(6.5rem, 12vw, 11rem); } .orgs img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }
.three { display: grid; grid-template-columns: 2fr 1fr 1fr; gap: clamp(2rem, 5vw, 5rem); align-items: start; } .three .logo { margin-block-end: 1.5rem; } .three img { object-position: right center; } .three h3 { font-size: clamp(1.7rem, 2.6vw, 2.7rem); }
.ask { display: grid; gap: 1.75rem; justify-items: start; }
/* founders */
.names { list-style: none; margin: clamp(2.5rem, 5vw, 5rem) 0 0; padding: 0; }
.names li { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: .25rem 2rem; padding-block: clamp(1.1rem, 2.2vw, 2.2rem); border-block-start: 2px solid color-mix(in srgb, var(--ink) 22%, transparent); }
.names h3 { font-size: clamp(2.5rem, 7.2vw, 7.4rem); } .names p { font-weight: 600; } .same { margin-block-start: 1.5rem; }
.crew .tall { position: relative; } .crew video { display: block; width: 100%; height: 100%; max-height: 52rem; object-fit: cover; object-position: 50% 20%; }
.rows summary { gap: 1.25rem; }
@media (max-width: 360px) { header img { height: 46px; } header nav { gap: 10px; } header nav a { font-size: .86rem; } }
/* the yearly record */
.year { display: grid; grid-template-columns: 7fr 5fr; gap: 1.5rem clamp(2rem, 6vw, 6.875rem); align-items: end; }
.year h2 { font-size: clamp(7.5rem, 30vw, 31rem); line-height: .8; } .year h2 a { text-decoration: none; } .year h2 a:hover { color: var(--dusk); }
.year > div { display: grid; gap: .75rem; } .date { font: 400 clamp(1.9rem, 3.4vw, 3.4rem)/1.2 var(--font-head); }
.year ul { list-style: none; margin: clamp(1.5rem, 3vw, 3rem) 0; padding: 0; grid-column: 1 / -1; }
.year li { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 0 2rem; border-block-start: 2px solid color-mix(in srgb, var(--ink) 22%, transparent); padding-block: clamp(.75rem, 1.4vw, 1.4rem); } .year li a { font: 400 clamp(1.6rem, 3.2vw, 3.2rem)/1.35 var(--font-head); text-decoration: none; } .year li a:hover { text-decoration: underline; } .year li span { font-weight: 600; }
.year .btn { justify-self: start; background: var(--dusk); color: var(--paper); } .year .btn:hover { background: var(--ink); }
.under { margin-block-start: 1.5rem; }
.day { list-style: none; margin: clamp(2.5rem, 5vw, 5rem) 0 0; padding: 0; }
.day li > a, .day .small { display: grid; grid-template-columns: clamp(4rem, 9vw, 9rem) 1fr auto; align-items: baseline; gap: .25rem clamp(.75rem, 2vw, 2rem); margin-inline: calc(var(--gutter) * -1); padding: clamp(1rem, 1.8vw, 1.8rem) var(--gutter); border-block-start: 2px solid color-mix(in srgb, var(--paper) 34%, transparent); text-decoration: none; transition: background-color .18s ease-out, color .18s ease-out; }
.day a .h { font: 400 clamp(1.8rem, 4.2vw, 4.2rem)/1.2 var(--font-head); } .day a .t { font: 400 clamp(1.5rem, 2.8vw, 2.8rem)/1 var(--font-head); } .day .k { font-weight: 600; }
.day a:hover, .day a:focus-visible { background: var(--paper); color: var(--ink); } .day .small { padding-block: .9rem; color: var(--sky); } .day .t { font-variant-numeric: tabular-nums; }
.theme { align-items: start; padding-inline-end: var(--gutter); } .fair { background: var(--paper); align-self: stretch; margin-inline-end: calc(var(--gutter) * -1); padding: var(--section) clamp(1.5rem, 4vw, 4.5rem); display: grid; gap: 1.5rem; align-content: end; } .fair h2 { font-size: clamp(2.2rem, 4.2vw, 4.2rem); }
/* one session */
.lead { background: var(--ink); align-items: end; } .lead h1 { font-size: clamp(3rem, 6.6vw, 7rem); } .lead .words { padding-block: 10rem clamp(3rem, 6vw, 6rem); } .by { display: grid; gap: .25rem; } .by h2 { font-size: clamp(2rem, 3.4vw, 3.4rem); color: var(--sky); }
.split .tall { position: relative; } .split .tall video { display: block; width: 100%; height: 100%; max-height: none; object-fit: cover; object-position: 50% 30%; } .lead .tall { height: 100svh; min-height: 38rem; } .lead .tall::before { content: ""; position: absolute; inset: 0 0 auto; height: 13rem; z-index: 1; mix-blend-mode: multiply; background: linear-gradient(to bottom, color-mix(in srgb, var(--deep) 92%, white) 0 6rem, white); } .lead .tall { isolation: isolate; } .split:not(.lead) > .tall { min-height: 40rem; } .split:not(.lead):not(.crew) > .tall video { position: absolute; inset: 0; } .tall .quiet { position: absolute; margin: 0; inset-block-end: 1.5rem; inset-inline-end: 1.5rem; background: color-mix(in srgb, var(--ink) 82%, transparent); }
.split h3 { font-size: clamp(1.7rem, 2.8vw, 2.8rem); }
.names.on h3 { font-size: clamp(2.1rem, 5vw, 5.2rem); } .names.on li { display: grid; grid-template-columns: 6fr 5fr; } .names.on p { max-width: none; }
.odds { list-style: none; margin: clamp(2rem, 4vw, 4rem) 0; padding: 0; } .odds li { display: flex; align-items: baseline; gap: clamp(1rem, 2.5vw, 2.5rem); } .odds b { font: 400 calc(var(--p) * clamp(.06rem, .125vw, .125rem) + .6rem)/1.22 var(--font-head); } .odds li:first-child b { color: var(--dusk); } .odds span { font-weight: 600; }
.points { list-style: none; margin: clamp(2.5rem, 5vw, 5rem) 0 0; padding: 0; } .points li { display: grid; grid-template-columns: 5fr 7fr; gap: .25rem 2rem; align-items: baseline; padding-block: clamp(1rem, 2vw, 2rem); border-block-start: 2px solid color-mix(in srgb, currentColor 34%, transparent); } .points h3 { font-size: clamp(1.9rem, 3.8vw, 3.8rem); }
.cut { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: .75rem clamp(1rem, 2vw, 2rem); } .cut li { font: 400 clamp(1.7rem, 3vw, 3rem)/1.4 var(--font-head); border-block-end: 4px solid var(--dusk); }
.steps { list-style: none; counter-reset: s; margin: 0; padding: 0; display: grid; gap: 1.5rem; } .steps li { counter-increment: s; display: grid; grid-template-columns: clamp(3rem, 5vw, 5rem) 1fr; } .steps li::before { content: counter(s); grid-row: 1 / 3; font: 400 clamp(3rem, 5vw, 5rem)/1 var(--font-head); color: var(--dusk); }
.two { display: grid; grid-template-columns: 7fr 5fr; gap: 1.5rem clamp(2rem, 6vw, 6.875rem); align-items: end; }
.ways { display: grid; grid-template-columns: 5fr 7fr; gap: clamp(2rem, 6vw, 6.875rem); margin-block-start: clamp(2.5rem, 5vw, 5rem); } .ways h3 { font-size: clamp(1.9rem, 3.4vw, 3.4rem); margin-block-end: .75rem; }
.jobs { list-style: none; margin: clamp(2.5rem, 5vw, 5rem) 0 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: clamp(1.75rem, 3.4vw, 3.4rem) clamp(2rem, 6vw, 6.875rem); } .jobs h3 { font-size: clamp(1.6rem, 2.6vw, 2.6rem); }
@media (max-width: 820px) {
  .year, .two, .ways, .jobs, .points li, .names.on li { grid-template-columns: 1fr; } .day li > a { grid-template-columns: 4.2rem 1fr; } .day .k { grid-column: 2; } .day .small { grid-template-columns: 4.2rem 1fr; }
  .theme { padding-inline: 0; } .fair { margin: 0; padding: 56px var(--gutter); } .lead .words { padding-block: 8.5rem 2.5rem; } .lead .tall { height: auto; min-height: 0; } .lead .tall::before { content: none; } .split:not(.lead) > .tall { min-height: 0; }
}
/* footer */
footer { background: var(--ink); padding: clamp(2.25rem, 5vw, 4.5rem) var(--gutter); display: flex; justify-content: space-between; align-items: center; gap: 1.75rem; }
footer ul { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: .5rem clamp(1.5rem, 4vw, 4rem); } footer a { display: inline-block; padding-block: .6rem; } footer img { height: 5.5rem; width: auto; flex: none; }
@media (max-width: 820px) {
  .hero { min-height: 86svh; } .hero.screen img { object-position: 74% 50%; } .three { grid-template-columns: 1fr 1fr; } .three li:first-child { grid-column: 1 / -1; }
  .clips.second { grid-template-columns: 1fr 1fr; padding-inline: 0; } .clips.second figure:nth-child(1) { grid-column: auto; margin-inline-start: 0; margin-block-start: 56px; } .clips.second figure:nth-child(3) { grid-column: 1 / -1; margin-inline: 0 18%; margin-block-start: 0; }
  footer ul { flex-direction: column; } .crew video { max-height: none; }
}
'''+c[k:]
c=c.replace('.scene[data-clip="saturn"], .scene[data-clip="earth"] { --shade: 25%; --shade-tall: 45%; }','.scene[data-clip="saturn"], .scene[data-clip="earth"] { --shade: 25%; --shade-tall: 78%; }').replace('--shade: 76%; --shade-tall: 62%;','--shade: 76%; --shade-tall: 88%;')
assert '78%; }' in c and '--shade-tall: 88%' in c
for a_,b_ in REN: c=c.replace(f'data-clip="{a_}"',f'data-clip="{b_}"').replace(f'#{a_} h2',f'#{b_} h2')
c=c.replace('data-clip="home"','data-clip="orion"')
c+=""".scene[data-clip="m31"] { --shade: 86%; } .scene[data-clip="chip"] { --shade: 45%; --shade-tall: 80%; } .scene[data-clip="orion"] { --shade-tall: 92%; }
.close { margin: 0; background: var(--ink); } .close img { display: block; width: 100%; height: auto; aspect-ratio: 21 / 9; object-fit: cover; object-position: 85% 50%; } .close figcaption { padding: 1.25rem var(--gutter); color: var(--mist); text-wrap: balance; }
@media (max-width: 820px) { .close img { aspect-ratio: 5 / 4; } }
.faces { list-style: none; margin: clamp(2.5rem, 4vw, 4rem) 0 0; padding: 0; display: grid; grid-template-columns: repeat(5, 1fr); gap: clamp(1rem, 1.5vw, 1.75rem); }
.faces img, .solo > picture img { display: block; width: 100%; height: auto; aspect-ratio: 4 / 5; object-fit: cover; }
.faces h3 { font-size: clamp(1.45rem, 1.9vw, 2.1rem); margin-block: 1rem .35rem; } .faces p { font-size: 1rem; line-height: 1.6; }
.faces.three { grid-template-columns: repeat(3, 1fr); } .faces.three h3 { font-size: clamp(1.6rem, 2.6vw, 2.8rem); }
.split.team { grid-template-columns: 4fr 8fr; align-items: center; } .split.team figure { min-height: 0; } .split.team figure img { height: auto; aspect-ratio: 1280 / 853; } @media (min-width: 1101px) { .split.team .words { padding-block: 2.5rem; } }
@media (max-width: 1100px) { .split.team { grid-template-columns: 1fr; } .split.team figure { aspect-ratio: auto; } .split.team .words { padding: var(--section) var(--gutter) 56px; } .split.team { padding-inline: 0; gap: 0; } }
.card { --card: var(--dusk); position: relative; display: block; overflow: hidden; aspect-ratio: 4 / 5; border-radius: 0 0 7% 7% / 0 0 5.6% 5.6%; }
.card::before { content: ""; position: absolute; inset: 0; background: var(--card); -webkit-mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 236 Q0 208 28 208 H104 Q132 208 132 180 V160 Q132 132 160 132 H372 Q400 132 400 160 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E") 0 0 / 100% 100%; mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 236 Q0 208 28 208 H104 Q132 208 132 180 V160 Q132 132 160 132 H372 Q400 132 400 160 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E") 0 0 / 100% 100%; }
.space-screen .yr { margin-block-end: -.6rem; } .facts { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; align-items: baseline; gap: .25rem clamp(1.1rem, 2vw, 2.25rem); font-size: clamp(1rem, 1.25vw, 1.35rem); max-width: 21em; } .facts b { font: 400 clamp(1.7rem, 2.8vw, 3.2rem)/1.15 var(--font-head); }
@media (max-height: 520px) and (min-aspect-ratio: 1/1) { .space-screen .words:has(.facts) { max-width: 46vw; gap: 8px; } .space-screen .words:has(.facts) h1 { font-size: 1.9rem; } .space-screen .yr { margin-block-end: -8px; } .space-screen .words:has(.facts) > p:not(.yr) { max-width: 19em; } .facts { max-width: 20em; font-size: .95rem; gap: 0 1rem; } .facts b { font-size: 1.4rem; } }
/* the first screen carries more lines on a phone, so its shade reaches higher */
@media (max-width: 820px), (max-aspect-ratio: 1/1) { .scene[data-clip="horsehead"]::after { background: linear-gradient(to top, color-mix(in srgb, var(--deep) 94%, white) 0 40%, color-mix(in srgb, var(--deep) 90%, white) 57%, color-mix(in srgb, var(--deep) 30%, white) 70%, white 80%); } }
@media (max-width: 430px) { html:not(.js) header { flex-wrap: wrap; } header { background: linear-gradient(to bottom, color-mix(in srgb, var(--deep) 90%, transparent) 0 78%, transparent); } html:not(.js) header nav { flex-basis: 100%; flex-wrap: wrap; order: 1; } }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; } .took { font-weight: 600; } .faces .took { margin-block-start: .35rem; font-size: 1rem; } .took time { margin-inline-end: .6em; }
.spoke { display: grid; grid-template-columns: 7fr 5fr; gap: 1.5rem clamp(2rem, 6vw, 6.875rem); align-items: end; } .spoke h2 { font-size: clamp(7.5rem, 26vw, 27rem); line-height: .85; } .spoke .on { display: grid; gap: .5rem; } .spoke p { margin: 0; }
.spoke ol { grid-column: 1 / -1; list-style: none; margin: clamp(1.5rem, 3vw, 3rem) 0 0; padding: 0; } .spoke li { display: grid; grid-template-columns: 8.5rem 1fr 1fr; gap: .25rem 2rem; align-items: baseline; border-block-start: 1px solid color-mix(in srgb, var(--paper) 35%, transparent); padding-block: clamp(.9rem, 1.4vw, 1.4rem); } .spoke .t { text-align: end; font-weight: 600; } .spoke li a { font: 400 clamp(1.4rem, 2.2vw, 2.3rem)/1.4 var(--font-head); color: inherit; }
.later { position: relative; isolation: isolate; overflow: clip; min-height: min(100svh, 56vw); display: grid; align-items: center; padding: clamp(3rem, 6vw, 6rem) var(--gutter); background: var(--ink); color: var(--paper); } .later picture { display: contents; } .later img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: -2; }
.later::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(to left, color-mix(in srgb, var(--ink) 72%, transparent) 0 30%, transparent 58%); } .later .words { display: grid; justify-items: start; gap: clamp(.75rem, 1.4vw, 1.5rem); } .later h2 { font-size: clamp(5rem, 15vw, 17rem); line-height: .9; } .later h2 a { text-decoration: none; } .later h2 a:hover { color: var(--sky); } .later p { margin: 0; font: 400 clamp(2.1rem, 5.2vw, 6rem)/1.1 var(--font-head); color: var(--sky); }
@media (max-aspect-ratio: 1/1) { .later { min-height: 88svh; align-items: end; padding-block-end: 3.5rem; } .later img { height: 78%; } .later::before { background: linear-gradient(to top, var(--ink) 0 18%, color-mix(in srgb, var(--ink) 86%, transparent) 42%, transparent 66%); } }
@media (max-width: 820px) { .spoke { grid-template-columns: 1fr; } .spoke h2 { font-size: 43vw; } .spoke li { grid-template-columns: 1fr; } .spoke .t { text-align: right; } }
.tbd { position: relative; isolation: isolate; overflow: clip; height: 100vh; height: 100svh; min-height: 34rem; display: grid; align-items: center; padding: 6rem var(--gutter) 3rem; background: var(--ink); color: var(--paper); }
.scape { position: absolute; inset: -2%; z-index: -3; } .scape img, .scape video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; } .scape video { opacity: 0; } .scape video.live { opacity: 1; }
.lamp { position: absolute; z-index: -2; inset: 50% auto auto 50%; width: 300vmax; height: 300vmax; margin: -150vmax 0 0 -150vmax; background: radial-gradient(circle, transparent 0 16vmax, color-mix(in srgb, var(--ink) 46%, transparent) 40vmax); transform: translate(-24vw, -4vh); }
.tbd::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(to bottom, color-mix(in srgb, var(--ink) 80%, transparent) 0 3rem, transparent 9rem), linear-gradient(to left, color-mix(in srgb, var(--ink) 72%, transparent) 0 30%, transparent 58%); }
.tbd .words { display: grid; justify-items: start; gap: clamp(1rem, 2vw, 2rem); } .tbd h1 { font-size: clamp(2.2rem, 4.4vw, 5.2rem); } .flap { margin: 0; font: 400 clamp(4.6rem, 11.4vw, 15rem)/.95 var(--font-head); text-align: right; perspective: 6em; }
.flap i { display: inline-block; font-style: normal; text-align: center; white-space: nowrap; } .flap i.turn { animation: turn .16s ease-out; } @keyframes turn { from { transform: rotateX(-82deg); opacity: .35; } }
@media (max-aspect-ratio: 1/1) { .tbd { align-items: end; padding-block-end: 6.5rem; } .tbd::before { background: linear-gradient(to bottom, color-mix(in srgb, var(--ink) 84%, transparent) 0 7.25rem, transparent 11rem), linear-gradient(to top, var(--ink) 0 22%, color-mix(in srgb, var(--ink) 86%, transparent) 46%, transparent 68%); } .flap { font-size: min(23vw, 12svh); } .scape { inset: -2% -2% 24%; } .lamp { transform: translate(0, -16vh); } }
@media (max-height: 520px) and (min-aspect-ratio: 1/1) { .tbd { min-height: 0; padding-block: 4.5rem 1rem; } .tbd .words { gap: .5rem; } .tbd h1 { font-size: 1.8rem; } .flap { font-size: min(10vw, 22vh); } }
.count dl { margin: clamp(2rem, 4vw, 4rem) 0 0; display: grid; grid-template-columns: repeat(4, 1fr); gap: clamp(2rem, 4vw, 4rem) clamp(1rem, 3vw, 3rem); } .count dl > div { display: flex; flex-direction: column-reverse; justify-content: flex-end; border-block-start: 2px solid color-mix(in srgb, var(--ink) 22%, transparent); padding-block-start: 1rem; } .count .big { grid-column: span 2; }
.count dd { margin: 0; font: 400 clamp(3rem, 6vw, 6.5rem)/1.1 var(--font-head); } .count .big dd { font-size: clamp(5rem, 14vw, 15rem); line-height: 1; color: var(--dusk); } .count dt { font-size: clamp(1rem, 1.3vw, 1.35rem); }
.info { align-items: center; grid-template-columns: 1fr 1fr; } .info .words { gap: 1.5rem; padding-block: clamp(3rem, 5vw, 6rem); } .info ol { list-style: none; margin: .5rem 0 0; padding: 0; width: 100%; } .info li { display: grid; grid-template-columns: 7.5rem 1fr; gap: .1rem 1rem; padding-block: .9rem; border-block-start: 1px solid color-mix(in srgb, var(--paper) 35%, transparent); } .info li span { direction: ltr; text-align: end; font-size: 1rem; line-height: 1.7; } .info li small { grid-column: 2; font-size: .95rem; }
@media (max-width: 1100px) { .info { grid-template-columns: 1fr; padding-inline: 0; gap: 0; } .info .words { padding: var(--section) var(--gutter) 56px; } .info figure { min-height: 0; aspect-ratio: 16 / 9; } }
.shots { padding-inline: 0; background: var(--ink); color: var(--paper); } .shots h2 { padding-inline: var(--gutter); } .wall { margin-block-start: clamp(2rem, 4vw, 4rem); display: grid; grid-template-columns: repeat(12, 1fr); grid-template-rows: 17vw 17vw 27vw; gap: clamp(.4rem, .6vw, .75rem); } .wall picture { display: contents; } .wall img { display: block; width: 100%; height: 100%; object-fit: cover; }
.wall picture:nth-child(1) img { grid-area: 1 / 1 / 3 / 9; } .wall picture:nth-child(2) img { grid-area: 1 / 9 / 2 / 13; object-position: 50% 30%; } .wall picture:nth-child(3) img { grid-area: 2 / 9 / 3 / 13; } .wall picture:nth-child(4) img { grid-area: 3 / 1 / 4 / 7; } .wall picture:nth-child(5) img { grid-area: 3 / 7 / 4 / 13; }
@media (max-width: 820px) { .count dl { grid-template-columns: 1fr 1fr; } .count .big dd { font-size: clamp(6rem, 34vw, 11rem); } .info li { grid-template-columns: 6.5rem 1fr; } .wall { grid-template-rows: 56vw 32vw 66vw 56vw; } .wall picture:nth-child(1) img { grid-area: 1 / 1 / 2 / 13; } .wall picture:nth-child(2) img { grid-area: 2 / 1 / 3 / 7; } .wall picture:nth-child(3) img { grid-area: 2 / 7 / 3 / 13; } .wall picture:nth-child(4) img { grid-area: 3 / 1 / 4 / 13; } .wall picture:nth-child(5) img { grid-area: 4 / 1 / 5 / 13; } }
html:not(.js) .find { display: none; } .find { display: grid; justify-items: start; gap: .6rem; margin-block-start: clamp(1.75rem, 3vw, 3rem); } .find label { font-weight: 600; } .find input { font: inherit; font-size: 1.125rem; width: min(100%, 30rem); min-height: 56px; padding: 0 1.5rem; color: var(--ink); background: #0000; border: 2px solid var(--ink); border-radius: 999px; } .find input::placeholder { color: color-mix(in srgb, var(--ink) 68%, transparent); opacity: 1; } .find input:focus-visible { outline: 3px solid var(--dusk); outline-offset: 3px; } .find p { margin: 0; font-size: 1rem; }
.crowd { min-height: 24rem; align-content: start; } .btn.small { min-height: 44px; padding: .5rem 1.25rem; font-size: 1rem; } .crowd { row-gap: clamp(2rem, 3.5vw, 3.5rem); } .crowd h3 { font-size: clamp(1.2rem, 1.5vw, 1.6rem); } .crowd li:last-child:nth-child(odd) { grid-column: auto; display: block; } .back { margin-block-start: clamp(2.5rem, 4vw, 4rem); }
.shot { display: block; }
.faces { --cf: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 160 Q0 132 28 132 H372 Q400 132 400 160 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --cl: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 236 Q0 208 28 208 H84 Q112 208 112 180 V160 Q112 132 140 132 H372 Q400 132 400 160 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --cr: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 160 Q0 132 28 132 H260 Q288 132 288 160 V180 Q288 208 316 208 H372 Q400 208 400 236 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --cb: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 236 Q0 208 28 208 H84 Q112 208 112 180 V160 Q112 132 140 132 H260 Q288 132 288 160 V180 Q288 208 316 208 H372 Q400 208 400 236 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --sf: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 28 Q0 0 28 0 H372 Q400 0 400 28 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --sl: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 110 Q0 82 28 82 H84 Q112 82 112 54 V28 Q112 0 140 0 H372 Q400 0 400 28 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --sr: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 28 Q0 0 28 0 H260 Q288 0 288 28 V54 Q288 82 316 82 H372 Q400 82 400 110 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); --sb: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500' preserveAspectRatio='none'%3E%3Cpath d='M0 110 Q0 82 28 82 H84 Q112 82 112 54 V28 Q112 0 140 0 H260 Q288 0 288 28 V54 Q288 82 316 82 H372 Q400 82 400 110 V472 Q400 500 372 500 H28 Q0 500 0 472 Z'/%3E%3C/svg%3E"); } .faces li { --c: var(--cf); --s: var(--sf); } .faces li .card::before { -webkit-mask-image: var(--c); mask-image: var(--c); } .faces .shot img { -webkit-mask: var(--s) 0 0 / 100% 100%; mask: var(--s) 0 0 / 100% 100%; }
@media (min-width: 821px) { .faces li:nth-child(5n+1) { --c: var(--cr); --s: var(--sr); } .faces li:nth-child(5n), .faces li:last-child { --c: var(--cl); --s: var(--sl); } .faces li:last-child:nth-child(5n+1) { --c: var(--cb); --s: var(--sb); } }
@media (max-width: 820px) { .faces li:nth-child(odd) { --c: var(--cr); --s: var(--sr); } .faces li:nth-child(even) { --c: var(--cl); --s: var(--sl); } .faces li:last-child:nth-child(odd) { --c: var(--cb); --s: var(--sb); } .faces.three li:nth-child(n) { --c: var(--cl); --s: var(--sl); } }
.card img { position: relative; } .dusk .card { --card: var(--sky); } .sky .card { --card: var(--paper); }
.card.none { display: grid; place-items: center; } .faces .card.none img { width: 30%; aspect-ratio: auto; margin-block-start: 26%; }
.by.face .card img { background: var(--sky); border-radius: 14px; flex: none; } .by.face .card::before { content: none; }
.inkflat { background: var(--ink); color: var(--paper); } .flat h2 a, .solo h2 a { color: inherit; text-decoration-thickness: .06em; text-underline-offset: .22em; } .slot { margin-block-start: 1.25rem; }
.solo { display: grid; grid-template-columns: 7fr 4fr; gap: clamp(2rem, 6vw, 6.875rem); align-items: end; } .solo .words { display: grid; gap: 1.5rem; } .who h3 { font-size: clamp(2rem, 3.4vw, 3.4rem); } .who { margin-block-start: clamp(1rem, 3vw, 3rem); }
.by.face source { display: none; } .by.face { display: flex; align-items: end; gap: 1.25rem; } .by.face img { display: block; width: clamp(6rem, 9vw, 9rem); height: auto; aspect-ratio: 4 / 5; object-fit: cover; }
@media (max-width: 820px) { .faces, .faces.three { grid-template-columns: 1fr 1fr; gap: 1.75rem 1rem; } .faces li:last-child:nth-child(odd) { grid-column: 1 / -1; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; align-items: end; } .solo { grid-template-columns: 1fr; } }
@media (max-width: 820px) { .faces.three { grid-template-columns: 1fr; } .faces.three li, .faces.three li:last-child:nth-child(odd) { grid-column: auto; display: grid; grid-template-columns: 2fr 3fr; gap: 1.25rem; align-items: end; } }
@media (max-width: 820px) { .hero.talk img { object-position: 52% 50%; } }
@media (max-width: 420px) { header nav { gap: clamp(8px, 2.6vw, 14px); } header nav a { font-size: clamp(.8rem, 3.6vw, .95rem); } }
@media (max-width: 360px) { header { gap: 8px; } header nav { gap: 7px; } header nav a { font-size: .76rem; } }
.btn { line-height: 1.5; padding-block: .75rem; }
@media (max-width: 820px) { .year h2 { font-size: 43vw; } }
"""
c+="""
/* the language button */
.lang { display: inline-flex; align-items: center; min-height: 2.75rem; padding: 0 1.125rem !important; border-radius: 999px; box-shadow: inset 0 0 0 2px var(--haze); font-size: .98rem; line-height: 1; white-space: nowrap; background: color-mix(in srgb, var(--ink) 45%, transparent); } .lang:hover { background: var(--dusk); }
html[lang="en"] .lang { margin-inline-start: auto; } html[lang="en"] header nav { margin-inline-start: 0; }
@media (max-width: 360px) { footer { column-gap: 1rem; } footer .socs { gap: .5rem; } footer .soc { width: 3rem; height: 3rem; } }
/* phones: the tabs open from one button and fill the screen */
.menu { display: none; font: 600 .98rem/1 var(--font-body); color: var(--paper); border: 0; cursor: pointer; min-height: 2.75rem; padding: 0 1.125rem; border-radius: 999px; box-shadow: inset 0 0 0 2px var(--haze); background: color-mix(in srgb, var(--ink) 45%, transparent); align-items: center; gap: .6rem; }
.menu::before { content: ""; width: 1.05rem; height: .7rem; background: linear-gradient(currentColor 0 0) top / 100% 2px no-repeat, linear-gradient(currentColor 0 0) center / 100% 2px no-repeat, linear-gradient(currentColor 0 0) bottom / 100% 2px no-repeat; }
.menu[aria-expanded="true"]::before { height: 1.05rem; background: linear-gradient(45deg, transparent calc(50% - 1px), currentColor 0 calc(50% + 1px), transparent 0), linear-gradient(-45deg, transparent calc(50% - 1px), currentColor 0 calc(50% + 1px), transparent 0); }
@media (max-width: 820px) {
  header .lang { margin-inline-start: auto; order: 1; } .js .menu { display: inline-flex; order: 2; } .js header nav { display: none; }
  .menu-open, .menu-open body { overflow: hidden; } .menu-open header { z-index: 30; background: none; } .menu-open header > :not(nav) { position: relative; z-index: 1; }
  .js.menu-open header nav { position: fixed; inset: 0; margin: 0; display: grid; align-content: safe center; gap: 0; padding: 6.5rem var(--gutter) 2rem; background: var(--ink); overflow-y: auto; overscroll-behavior: contain; animation: tabs .2s ease-out; } @keyframes tabs { from { opacity: 0; } }
  .js.menu-open header nav a { font: 400 clamp(1.9rem, 9vw, 3.2rem)/1.3 var(--font-head); padding-block: .55rem; border-block-end: 2px solid color-mix(in srgb, var(--paper) 22%, transparent); } .js.menu-open header nav a:last-child { border: 0; } .js.menu-open header nav a[aria-current] { color: var(--sky); }
}
@media (max-width: 820px) and (max-height: 520px) { .js.menu-open header nav { grid-template-columns: 1fr 1fr; column-gap: 2.5rem; padding-block: 5.5rem 1rem; } .js.menu-open header nav a { font-size: 1.6rem; } }
@media (prefers-reduced-motion: reduce) { .js.menu-open header nav { animation: none; } }
.soc { display: inline-grid !important; place-items: center; width: 3.5rem; height: 3.5rem; padding: 0 !important; border-radius: 999px; color: inherit; box-shadow: inset 0 0 0 2px currentColor; transition: background-color .18s ease-out, color .18s ease-out; } .soc svg { width: 1.5rem; height: 1.5rem; fill: currentColor; } .soc:hover { background: var(--sky); color: var(--ink); box-shadow: none; } .socs { display: flex; gap: .875rem; }
footer { display: grid; grid-template-columns: auto 1fr auto; gap: 1.75rem clamp(1.75rem, 4vw, 4rem); } footer ul { flex-direction: row; gap: .25rem clamp(1.1rem, 2.4vw, 2.5rem); } .rights { grid-column: 1 / -1; margin: 0; max-width: none; padding-block-start: 1.5rem; border-block-start: 2px solid color-mix(in srgb, var(--paper) 24%, transparent); font-size: 1rem; }
@media (max-width: 820px) { footer { grid-template-columns: 1fr auto; } footer ul { grid-row: 2; grid-column: 1 / -1; display: grid; grid-template-columns: 1fr 1fr 1fr; } }
.reach { min-height: min(100svh, 56vw); padding-block-start: 9rem; } .reach h1 { font-size: clamp(2.9rem, 6.2vw, 7rem); } .later.reach .words > p { font: 400 clamp(1.1rem, 1.45vw, 1.5rem)/1.75 var(--font-body); color: var(--paper); max-width: 24em; } .reach .words { max-width: 46vw; }
.reach::before { background: linear-gradient(to bottom, color-mix(in srgb, var(--ink) 80%, transparent) 0 3rem, transparent 9rem), linear-gradient(to left, color-mix(in srgb, var(--ink) 80%, transparent) 0 42%, transparent 68%); }
.note-form { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem clamp(1.25rem, 2.5vw, 2.5rem); max-width: 62rem; margin-block-start: clamp(2rem, 3.5vw, 3.5rem); } html:not(.js) .note-form { display: none; } .note-form .full { grid-column: 1 / -1; } .note-form label { display: block; font-weight: 600; margin-block-end: .5rem; }
.note-form :is(input, textarea) { font: inherit; font-size: 1.125rem; width: 100%; min-height: 56px; padding: .75rem 1.375rem; color: var(--ink); background: transparent; border: 2px solid var(--ink); border-radius: 1.75rem; } .note-form textarea { display: block; resize: vertical; min-height: 11rem; } .note-form :is(input, textarea):focus-visible { outline: 3px solid var(--dusk); outline-offset: 3px; } .note-form [aria-invalid="true"] { border-width: 4px; }
html[dir="rtl"] .note-form input[type="email"] { text-align: right; } .note-form p { margin: .5rem 0 0; font-size: 1rem; font-weight: 600; } .note-form p:empty { display: none; } .note-form .said { margin-block-start: 1.25rem; max-width: 36em; } .note-form .btn { background: var(--dusk); color: var(--paper); } .note-form .btn:hover { background: var(--ink); }
@media (max-width: 820px), (max-aspect-ratio: 1/1) { .reach { min-height: 92svh; } .reach .words { max-width: none; } .reach::before { background: linear-gradient(to bottom, color-mix(in srgb, var(--ink) 84%, transparent) 0 7.25rem, transparent 11rem), linear-gradient(to top, var(--ink) 0 30%, color-mix(in srgb, var(--ink) 88%, transparent) 52%, transparent 74%); } }
@media (max-width: 700px) { .note-form { grid-template-columns: 1fr; } }
@media (max-width: 430px) { header { padding-inline: clamp(12px, 4vw, 20px); } .lead .words { padding-block-start: 8.5rem; } }
@media (max-width: 430px) and (max-height: 700px) { .scene[data-clip="horsehead"]::after { background: linear-gradient(to top, color-mix(in srgb, var(--deep) 96%, white) 0 62%, color-mix(in srgb, var(--deep) 88%, white) 78%, color-mix(in srgb, var(--deep) 60%, white)); } }
@media (min-width: 821px) and (min-aspect-ratio: 1/1), (max-height: 520px) and (min-aspect-ratio: 1/1) { html[lang="en"] .scene::after { background: linear-gradient(to left, color-mix(in srgb, var(--deep) max(var(--shade, 82%), 84%), white) 0 53%, white 78%); } }
.nb { white-space: nowrap; } @media (max-width: 820px) { html[lang="en"] .odds b { font-size: calc(var(--p) * .155vw + .4rem); } } @media (max-width: 340px) { html[lang="en"] .space-screen .words:has(.facts) h1 { font-size: 1.8rem; } } html[lang="en"] .three img { object-position: left center; }
@media (min-width: 1101px) { html[lang="en"] .space-screen .facts { width: 25em; max-width: 100%; } html[lang="en"] .space-screen h1 { font-size: clamp(3.1rem, 6.4vw, 7.6rem); } }
@media (max-width: 430px) and (max-height: 700px) { .space-screen { padding-block-end: 5.25rem; } .space-screen .words:has(.facts) { gap: 8px; } .space-screen .words:has(.facts) h1 { font-size: 2.1rem; line-height: 1.2; } .space-screen .words:has(.facts) p { font-size: .98rem; line-height: 1.5; } .space-screen .facts { font-size: .92rem; } .space-screen .words:has(.facts) .btn { min-height: 3rem; } }
/* English reads from the left. The big pictures keep their subject on the left, so on wide screens the words stay over the dark side */
html[lang="en"] .flap, html[lang="en"] .spoke .t { text-align: left; }
@media (min-width: 821px) and (min-aspect-ratio: 1/1), (max-height: 520px) and (min-aspect-ratio: 1/1) {
  html[lang="en"] :is(.space-screen, .tbd, .later) .words { margin-inline-start: auto;  width: min(46vw, 56rem); }
}
"""
# the frames of a row join into one shape, so in English its two ends change places
import re as _r
def _sw(x): return _r.sub(r'var\(--([cs])([lr])\)',lambda m:f"var(--{m[1]}{'r' if m[2]=='l' else 'l'})",x)
def _en(m):
    out=m[1]
    for sel,body in _r.findall(r'([^{}]+)\{([^{}]*)\}',m[2]): out+=' '+', '.join('html[lang="en"] '+q.strip() for q in sel.split(','))+' {'+_sw(body)+'}'
    return out+' }'
_l=[x for x in c.split('\n') if x.startswith('@media') and _r.search(r'var\(--c[lr]\)',x)];print('mirrored frame rules',len(_l),file=__import__('sys').stderr)
c+='\n'.join(_r.sub(r'^(@media[^{]*\{)(.*)\}\s*$',_en,x) for x in _l)+'\n'
wr('styles.css',c)
exec(compile(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/en.py',encoding='utf8').read(),'en.py','exec'))
if not SHOW_VOLUNTEERS:
    for f in('volunteers.html','volunteers-en.html','find.js'): os.path.exists(f'{D}/{f}') and os.remove(f'{D}/{f}')
