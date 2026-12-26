<div dir="rtl">

# مهرجان مطوري الذكاء الاصطناعي

موقع المهرجان، بالعربي والإنكليزي: السنوات، والمتحدثين، والشركاء، والمؤسسين، وصفحة التواصل.

</div>

# AI DevFest website

The website of the AI Developers Festival in Iraq. Arabic is the default language, and every page has an English version.

[Instagram](https://www.instagram.com/aidevfest/) · [LinkedIn](https://www.linkedin.com/company/aidevfest/) · [Telegram](https://t.me/AiDevFest)

## What is here

| Path | What it holds |
|---|---|
| `public/` | The finished website. This is the only folder that goes online |
| `source/pages.py` | Makes the Arabic pages, the styles and most of the scripts |
| `source/en.py` | Makes the English page beside every Arabic page |
| `source/words-en.txt` | The English for every Arabic text, one per line |
| `source/base/` | The starting home page and styles that `pages.py` builds on |
| `wrangler.jsonc` | Tells Cloudflare to publish `public/` |

It is plain HTML, CSS and small scripts. There is no framework, no tracking and nothing to install.

## See it on your computer

```
python -m http.server 8000 --directory public
```

Then open http://localhost:8000

## Change it

Edit the files in `source/`, not the pages in `public/`, because the next build writes over them. Then run this with Python 3.12 or newer:

```
python -X utf8 source/pages.py public
```

- If you change or add an Arabic text, add its English to `source/words-en.txt`, with a tab between the two. The build stops and lists any text that has no English.
- `public/opening.js` (the opening screens) and `public/tokens.css` (colours and fonts) are edited by hand.
- The contact form address is `MAIL` in `source/pages.py`. The form opens the visitor's own mail app. The site itself sends and stores nothing.
- The volunteers page is hidden until its names and photos are ready. Set `SHOW_VOLUNTEERS=True` in `source/pages.py` to bring it back.

## Put it online with Cloudflare

1. In the Cloudflare dashboard, create an app and choose to import a GitHub repository.
2. Pick this repository and keep the project name `aidevfest-website`.
3. Leave the build command empty. The deploy command is `npx wrangler deploy`.
4. Deploy. After that, every push to `main` updates the site.

If you use Cloudflare Pages instead, leave the build command empty and set the build output directory to `public`.

## Rights

© AI Developers Festival. All rights reserved. The photos, names and logos belong to the festival and to their owners, and may not be reused without permission.
