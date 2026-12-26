# Makes the English page beside every Arabic page (index.html -> index-en.html) and puts the language button on both.
# Runs at the end of pages.py. Words come from words-en.txt; a text with no translation stops the build.
import re,os
H=os.path.dirname(os.path.abspath(__file__));T={}
for l in open(f'{H}/words-en.txt',encoding='utf8'):
    if l.strip(): a,e=l.rstrip('\n').split('\t');T[a]=e
AR=re.compile('[\u0600-\u06ff]');gone=set()
def tr(s):
    if not AR.search(s): return s
    k=re.sub(r'\s+',' ',s).strip()
    if k not in T: gone.add(k);return s
    return s[:len(s)-len(s.lstrip())]+T[k].replace('&','&amp;')+s[len(s.rstrip()):]
for f in sorted(x for x in os.listdir(D) if x.endswith('.html') and not x.endswith('-en.html')):
    t=open(f'{D}/{f}',encoding='utf8').read();en=f[:-5]+'-en.html'
    if 'class="lang"' in t: raise SystemExit(f'{f} was not rebuilt')
    parts=re.split(r'(<script>.*?</script>|<!--.*?-->|<[^>]*>)',t,flags=re.S)
    e=''.join(re.sub(r'(\s(?:alt|aria-label|content|placeholder)=")([^"]*)(")',lambda m:m[1]+tr(m[2]).replace('"','&quot;')+m[3],p) if p.startswith('<') and not p.startswith('<!--') else tr(p) if not p.startswith('<') else '' if p.startswith('<!--') and AR.search(p) else p for p in parts)
    e=e.replace('<html lang="ar" dir="rtl">','<html lang="en" dir="ltr">').replace('fonts/lalezar-ar.woff2','fonts/lalezar-la.woff2')
    e=re.sub(r'href="([\w-]+)\.html(#[\w-]+)?"',lambda m:f'href="{m[1]}-en.html{m[2] or ""}"',e)
    h,b=e.split('<body',1);e=h+'<body'+re.sub(r'>([^<]+)<',lambda m:'>'+re.sub(r'\bAl-[A-Z]\w+',r'<span class="nb">\g<0></span>',m[1])+'<',b)  # names such as Al-Nahrain never break in two
    # the 2027 tab stays the farthest one on the right
    m=re.search(r'(<nav[^>]*>)(<a [^>]*>2027</a>)(<a [^>]*>[^<]*</a>)(.*?)(</nav>)',e);e=e[:m.start()]+f'<a class="lang" href="{f}" lang="ar" dir="rtl" hreflang="ar">العربية</a>\n  '+m[1]+m[4]+m[3]+m[2]+m[5]+e[m.end():]
    assert t.count('</nav>')==1
    wr(f,t.replace('</nav>',f'</nav>\n  <a class="lang" href="{en}" lang="en" dir="ltr" hreflang="en">English</a>'));wr(en,e)
if gone: raise SystemExit('NO ENGLISH FOR:\n'+'\n'.join(gone))
