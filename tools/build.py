"""Rebuild every language from the English pages: python3 tools/build.py
Edit index.html and privacy/index.html (English) and tools/languages.py, never the generated pages."""
import re, pathlib
from languages import *
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://emotifs.com"
CSS = """/* Language menu */
footer .lang{margin-left:auto;padding:0;position:relative}.lang summary{list-style:none;cursor:pointer;padding:10px 0;display:flex;align-items:center;gap:7px}.lang summary::-webkit-details-marker{display:none}
.lang summary::after{content:"";width:6px;height:6px;border:solid currentColor;border-width:1.3px 0 0 1.3px;transform:translateY(2px) rotate(45deg)}.lang summary:hover,.lang[open] summary{color:var(--ivory)}
footer .lang nav{position:absolute;right:0;bottom:100%;display:grid;gap:0;margin:0;padding:8px;min-width:150px;border-radius:14px;background:rgb(22,25,48);box-shadow:0 10px 40px rgba(6,8,18,.5);font-size:16px;z-index:5}
footer .lang nav>*{padding:9px 14px;border-radius:8px;color:var(--mist)}footer .lang nav a:hover{text-decoration:none;color:var(--ivory);background:rgba(251,246,235,.1)}footer .lang nav [aria-current]{color:var(--ivory)}
"""
JP = """:root:lang(ja) body{font-family:Jost,"Hiragino Sans","Yu Gothic Medium","Noto Sans JP",sans-serif;line-height:1.75}
:root:lang(ja) :is(.about h2,.end strong,main>h1){font-family:Italiana,"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Noto Serif CJK JP",serif;line-height:1.35;word-break:auto-phrase}:root:lang(ja) .about h2{font-size:clamp(32px,4.2vw,60px)}:root:lang(ja) main>h1{font-size:clamp(36px,6vw,64px)}
"""
GREEK = """@font-face{font-family:EmoGreekTitle;src:url(/emotifs/greek-title.woff2) format("woff2");font-display:swap;unicode-range:U+0370-03FF}
@font-face{font-family:EmoGreek;src:url(/emotifs/greek-text.woff2) format("woff2");font-display:swap;unicode-range:U+0370-03FF}
:root:lang(el) body{font-family:Jost,EmoGreek,system-ui,sans-serif}:root:lang(el) :is(.about h2,.end strong,main>h1){font-family:Italiana,EmoGreekTitle,serif;line-height:1.12}:root:lang(el) .about h2{font-size:clamp(36px,4.6vw,66px)}
"""
CLOSE = """<script>{const d=document.querySelector(".lang");addEventListener("pointerdown",e=>{if(!d.contains(e.target))d.open=false});addEventListener("keydown",e=>{if(e.key==="Escape"&&d.open){d.open=false;d.firstElementChild.focus()}})}</script>"""
MARK = re.compile(r"/\* i18n:start \*/.*?/\* i18n:end \*/\n", re.S)

def footer(l, urls):
    items = "".join(f'<span aria-current="true">{NAMES[k]}</span>' if k == l else f'<a href="{urls[k]}" hreflang="{k}" lang="{k}">{NAMES[k]}</a>' for k in ORDER)
    return (f'<footer><span>© 2026 Emotifs</span><a href="{PRIVACY[l]}">{PRIVACY_WORD[l]}</a>'
            f'<details class="lang"><summary aria-label="{LANGUAGE_WORD[l]}: {NAMES[l]}">{NAMES[l]}</summary><nav aria-label="{LANGUAGE_WORD[l]}">{items}</nav></details></footer>{CLOSE}')

def one(pat, new, s):
    s, n = re.subn(pat, lambda m: new, s, flags=re.S)
    assert n == 1, (pat, n)
    return s

def make(src, urls, table):
    s = MARK.sub("", (ROOT / src).read_text("utf-8"))
    s = one(r"<footer>.*?</footer>(<script>\{const d=.*?</script>)?", "@@FOOT@@", s)
    s = one(r'(<link rel="alternate"[^>]*>)+', "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{urls[k]}">' for k in ORDER) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{urls["en"]}">', s)
    s = one("</style>", "/* i18n:start */\n" + CSS + JP + GREEK + "/* i18n:end */\n</style>", s)
    for i, ((a, en, b), *_) in enumerate(table):
        assert a + en + b in s, en
        s = s.replace(a + en + b, f"{a}@@{i}@@{b}")
    for l in ORDER:
        t = s
        for i, ((_, en, _), *tr) in enumerate(table):
            v = en if l == "en" else tr[ALL.index(l) - 1]
            assert v and '"' not in v and len(tr) == len(ALL) - 1, (l, en)
            t = t.replace(f"@@{i}@@", v)
        t = t.replace("@@FOOT@@", footer(l, urls))
        if l != "en":
            t = t.replace('<html lang="en">', f'<html lang="{HTML_LANG[l]}">')
            for k in ('rel="canonical" href="', 'property="og:url" content="'):
                t = t.replace(f'{k}{SITE}{urls["en"]}"', f'{k}{SITE}{urls[l]}"')
            t = t.replace('class="home" href="/"', f'class="home" href="{HOME[l]}"')
        assert "@@" not in t
        p = ROOT / urls[l].strip("/") / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, "utf-8")

make("index.html", HOME, PAGE)
make("privacy/index.html", PRIVACY, [(("<title>", "Privacy", " |"), *[PRIVACY_WORD[k] for k in ALL[1:]]), (("<h1>", "Privacy", "</h1>"), *[PRIVACY_WORD[k] for k in ALL[1:]])] + PRIVACY_PAGE)
print("Built", len(ORDER), "languages")
