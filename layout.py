"""Shared page layout (header, menu, footer, language picker) for the static pages."""
import html

FB = "https://www.facebook.com/footballarenanet"   # official Football Arena Facebook Page
FB_ICON = '<svg class="fbi" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.69.24 2.69.24v2.97h-1.52c-1.49 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07Z"/></svg>'


def fb_share_url(url):
    """Facebook share dialog link (no SDK, no tokens)."""
    from urllib.parse import quote
    return "https://www.facebook.com/sharer/sharer.php?u=" + quote(url, safe="")


def fb_share_bar(url):
    return (f'<div class="sharebar"><span data-i18n="fb_share_l">Share this page:</span>'
            f'<a class="fbshare" href="{html.escape(fb_share_url(url))}" target="_blank" rel="noopener nofollow">{FB_ICON}'
            f'<span data-i18n="fb_share">Share on Facebook</span></a></div>')


def fb_follow_box():
    return (f'<aside class="fbbox" aria-label="Football Arena on Facebook"><span class="fblogo">{FB_ICON}</span>'
            f'<div><b data-i18n="fb_follow_t">Follow Football Arena on Facebook</b>'
            f'<p data-i18n="fb_follow_d">Daily highlights, transfer news and match videos – straight to your feed.</p></div>'
            f'<a class="fbbtn" href="{FB}" target="_blank" rel="noopener">{FB_ICON}<span data-i18n="fb_btn">Follow on Facebook</span></a></aside>')
TT = "https://www.tiktok.com/@monkeyunleashed"
CSS = """:root{--bg:#07140c;--card:#10251a;--line:#1f3d2b;--txt:#eef6f0;--mut:#9cb8a6;--acc:#2ee06f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--txt);font:17px/1.7 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--acc)}header{background:linear-gradient(135deg,#0b3d1f,#07140c 70%);border-bottom:1px solid var(--line);padding:16px}
.top{max-width:1150px;margin:0 auto;display:flex;align-items:center;gap:12px;flex-wrap:wrap}.top img{width:40px;height:40px;border-radius:10px}
.top b{font-size:20px;color:var(--txt)}.top b span{color:var(--acc)}.top nav{margin-left:auto;display:flex;gap:14px;font-weight:600}
.top nav a{color:var(--mut);text-decoration:none}.top nav a:hover{color:var(--txt)}
main{max-width:760px;margin:0 auto;padding:26px 16px 50px}h1{line-height:1.25;font-size:32px;margin:8px 0}
h2{font-size:22px;margin-top:30px}.meta{color:var(--mut);font-size:14px}.pill{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:2px 12px;font-size:13px;color:var(--acc)}
.list a.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:14px 0;text-decoration:none;color:var(--txt)}
.list a.card:hover{border-color:var(--acc)}.card h3{margin:6px 0 4px;font-size:20px}.card p{margin:0;color:var(--mut);font-size:15px}
footer{border-top:1px solid var(--line);color:var(--mut);font-size:13px;padding:18px 16px;text-align:center}footer a{margin:0 6px}
.top nav{align-items:center;flex-wrap:wrap}.langpick{background:#10251a;color:#eef6f0;border:1px solid #1f3d2b;border-radius:10px;padding:6px 8px;font:600 14px system-ui,sans-serif}
.note{background:#10251a;border:1px solid #1f3d2b;border-radius:10px;padding:10px 14px;color:#ffc83d;font-size:15px}
[dir=rtl] .top nav{margin-left:0;margin-right:auto}
:lang(ar) body{font-family:"Segoe UI",Tahoma,"Noto Sans Arabic",system-ui,sans-serif}
.fbi{width:18px;height:18px;flex:none;vertical-align:-3px}.top nav a.fbnav{display:inline-flex;align-items:center;gap:6px;color:#4f9bff}.top nav a.fbnav:hover{color:#fff}
.sharebar{display:flex;align-items:center;flex-wrap:wrap;gap:10px;margin:28px 0 0;color:var(--mut);font-size:15px}
.fbshare,.fbbtn{display:inline-flex;align-items:center;gap:8px;background:#1877f2;color:#fff;border-radius:22px;padding:8px 18px;font-weight:700;font-size:15px;text-decoration:none}
.fbshare:hover,.fbbtn:hover{background:#0f63d0}
.fbbox{display:flex;align-items:center;gap:16px;flex-wrap:wrap;background:linear-gradient(120deg,#10251a,#0d2240);border:1px solid #1f3d2b;border-radius:16px;padding:18px 20px;margin:32px 0 0}
.fbbox .fblogo .fbi{width:42px;height:42px;color:#1877f2}.fbbox b{font-size:19px}.fbbox p{margin:4px 0 0;color:var(--mut);font-size:15px}
.fbbox div{flex:1;min-width:200px}.fbbox .fbbtn{margin-left:auto}[dir=rtl] .fbbox .fbbtn{margin-left:0;margin-right:auto}"""

SITE = "https://www.footballarena.net/"


def page(title, desc, body, depth, note=True, extra="", path="", jsonld=None, head="", share=None):
    up = "../" * depth
    e = html.escape
    url = SITE + path
    seo = (f'<link rel="canonical" href="{e(url)}"><meta property="og:url" content="{e(url)}">'
           f'<meta property="og:type" content="website"><meta property="og:site_name" content="Football Arena">'
           f'<meta property="og:image" content="{SITE}logo.png"><meta name="twitter:card" content="summary">') if path else ""
    if jsonld:
        import json as _j
        seo += '<script type="application/ld+json">' + _j.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    seo += head
    if share is None:
        share = bool(path)
    social = (fb_share_bar(url) if share else "") + fb_follow_box()
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} – Football Arena</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<link rel="icon" href="{up}logo.png"><meta name="google-adsense-account" content="ca-pub-4322625633257352"><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4322625633257352" crossorigin="anonymous"></script><script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MQM9J98J"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());</script>{seo}<style>{CSS}</style></head><body>
<header><div class="top"><a href="{up}index.html"><img src="{up}logo.png" alt="Football Arena"></a><b>FOOTBALL <span>ARENA</span></b>
<nav><a href="{up}index.html#highlights" data-i18n="nav_hl">Highlights</a><a href="{up}index.html#news" data-i18n="nav_news">News</a><a href="{up}articles/index.html" data-i18n="nav_art">Articles</a><a href="{up}live.html" style="color:#ff6b6b" data-i18n="nav_live">Live</a><a href="{up}programme.html">Match Centre</a><a href="{up}tables.html" data-i18n="nav_tables">Tables</a><a href="{up}matches/index.html" data-i18n="nav_fix">Matches</a><a href="{up}quiz.html" style="color:#ffc83d" data-i18n="nav_quiz">Quiz</a><a href="{up}about.html" data-i18n="nav_about">About</a><a class="fbnav" href="{FB}" target="_blank" rel="noopener" aria-label="Football Arena on Facebook">{FB_ICON}<span>Facebook</span></a>
<select class="langpick" aria-label="Language"></select></nav></div></header>
<main>{'<p class="note" data-i18n-note style="display:none"></p>' if note else ''}{body}{social}</main>
<footer>© 2026 Football Arena ·<a href="{up}about.html" data-i18n="about">About</a>·<a href="{up}contact.html" data-i18n="contact">Contact</a>·<a href="{up}privacy.html" data-i18n="privacy">Privacy</a>·<a href="{FB}" target="_blank" rel="noopener">Facebook</a>·<a href="{TT}" target="_blank" rel="noopener">TikTok</a></footer>
<script src="{up}i18n.js"></script>{extra}
</body></html>"""

