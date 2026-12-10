"""Generate the A GROVE pages: ko/en x home (index.html) and apps list (apps/index.html).

Usage (from anywhere):  python3 tools/build_pages.py
Edit the copy in T below, then run this to rewrite the four HTML files.
CSS/JS links get ?v=<content hash>, so edit assets/site.css or assets/grove.js first, then run this.
apps/snowliner/privacy/ is hand-written and not touched here.
"""
import sys, pathlib
SITE = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
import hashlib
# Content hash per asset, appended as ?v= so browsers refetch CSS/JS only when the file actually changes.
VER = {n: hashlib.sha1((SITE / "assets" / n).read_bytes()).hexdigest()[:8] for n in ("site.css", "grove.js")}
FONT = "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css"

T = {
 "ko": dict(
   lang="ko", home_title="A GROVE · 어 그로브", apps_title="앱과 게임 · A GROVE",
   home_desc="어 그로브(A GROVE)는 앱과 게임, 웹 서비스를 만드는 스튜디오예요.",
   apps_desc="어 그로브가 만든 Snowliner, Plico, iRemote, Sideby를 만나보세요.",
   skip="본문으로 이동", menu="주 메뉴", nav_work="프로젝트", nav_about="소개", nav_contact="문의", nav_apps="앱과 게임", lang_group="언어",
   eyebrow="A GROVE · Independent studio",
   h1="만들고,<br><em>열심히 가꿉니다.</em>",
   sub="앱과 게임, 웹 서비스를 만드는 스튜디오예요.",
   cta1="프로젝트", cta2="문의",
   work_eyebrow="Projects", work_h2="가꾸고 있는 것들", prev="이전 프로젝트", next="다음 프로젝트", tags=dict(snowliner="게임", plico="앱", iremote="앱", sideby="앱"),
   about_eyebrow="About", about_h2="A GROVE는<br>작은 숲이라는 뜻이에요.",
   about_p="만든 것을 한 그루씩 심고, 내놓은 뒤에도 잘 자라도록 계속 다듬고 돌봐요. 로고의 세 사선은 A의 왼쪽 획으로 이어져요.",
   do_label="하는 일", made_label="만든 것", made_all="전체", do_items=[("앱","iPhone, iPad, Mac"),("게임","모바일 게임"),("웹 서비스","작은 도구와 사이트"),("영상","만드는 과정 기록")],
   photo_alt="햇살이 드는 나무 정원",
   contact_eyebrow="Contact", contact_h2="문의", contact_p="앱 사용 문의, 제안, 협업 모두 메일로 받아요.", contact_btn="메일 보내기",
   apps_eyebrow="Work", apps_h1="앱과 게임",
   support="지원 문의", biz_label="사업자 정보",
   biz=[("상호","어 그로브(A GROVE)"),("대표","이현호"),("사업자등록번호","604-61-00690"),("주소","서울특별시 강동구 천호대로 1024, 제B동 11층 1106-64호")],
   apps=[("snowliner","Snowliner","https://apps.apple.com/kr/app/id6831170035","휴대폰을 기울여 설산을 내려오는 스노보드 게임.","App Store에서 보기"),
         ("plico","Plico","https://plico.kr/","할 일과 캘린더를 함께 보며 오늘 할 일에 시간을 마련하는 플래너.","소개 보기"),
         ("iremote","iRemote","https://apps.apple.com/kr/app/id6836695787","iPhone과 iPad를 Mac의 무선 키보드와 트랙패드로 쓰는 앱.","App Store에서 보기"),
         ("sideby","Sideby","https://sidebymac.app/ko/","Mac의 여러 데스크탑을 함께 전환하고 작업별 창 배치를 저장하는 앱.","소개 보기")],
 ),
 "en": dict(
   lang="en", home_title="A GROVE · Independent studio", apps_title="Apps & Games · A GROVE",
   home_desc="A GROVE is an independent studio making apps, games and web services.",
   apps_desc="Snowliner, Plico, iRemote and Sideby — apps and games made by A GROVE.",
   skip="Skip to content", menu="Main menu", nav_work="Projects", nav_about="About", nav_contact="Contact", nav_apps="Apps &amp; Games", lang_group="Language",
   eyebrow="A GROVE · Independent studio",
   h1="We make things.<br><em>Then make them better.</em>",
   sub="An independent studio making apps, games and web services.",
   cta1="Projects", cta2="Contact",
   work_eyebrow="Projects", work_h2="What we're growing", prev="Previous project", next="Next project", tags=dict(snowliner="Game", plico="App", iremote="App", sideby="App"),
   about_eyebrow="About", about_h2="A grove is<br>a small group of trees.",
   about_p="We plant each thing we make like a tree, then keep tending it after release so it keeps growing. The three slashes in the logo run into the left stroke of the A.",
   do_label="What we make", made_label="Made by us", made_all="All", do_items=[("Apps","iPhone, iPad and Mac"),("Games","Mobile games"),("Web services","Small tools and sites"),("Video","Notes from the making")],
   photo_alt="A sunlit garden of trees",
   contact_eyebrow="Contact", contact_h2="Get in touch", contact_p="Questions about an app, ideas or collaboration — email is the best way.", contact_btn="Send an email",
   apps_eyebrow="Work", apps_h1="Apps &amp; Games",
   support="Support", biz_label="Business information",
   biz=[("Business name","A GROVE (어 그로브)"),("Owner","Hyeonho Lee"),("Business registration no.","604-61-00690 (Republic of Korea)"),("Address","B-1106-64, 11F, 1024 Cheonho-daero, Gangdong-gu, Seoul 05378, Republic of Korea")],
   apps=[("snowliner","Snowliner","https://apps.apple.com/app/id6831170035","A snowboarding game where you tilt your phone to carve your way down snowy mountains.","View on the App Store"),
         ("plico","Plico","https://apps.apple.com/app/id6766375791","A planner that puts your tasks and calendar side by side, so you can make time for what matters today.","View on the App Store"),
         ("iremote","iRemote","https://apps.apple.com/app/id6836695787","Turn your iPhone or iPad into a wireless keyboard and trackpad for your Mac.","View on the App Store"),
         ("sideby","Sideby","https://sidebymac.app/","Switch Mac desktops together and save window layouts for each task.","Learn more")],
 ),
}
URL = {("ko","home"):"https://agrove.kr/", ("en","home"):"https://agrove.kr/en/", ("ko","apps"):"https://agrove.kr/apps/", ("en","apps"):"https://agrove.kr/en/apps/"}
PATH = {("ko","home"):"index.html", ("en","home"):"en/index.html", ("ko","apps"):"apps/index.html", ("en","apps"):"en/apps/index.html"}

def rel(frm, to):
    depth = PATH[frm].count("/")
    p = "../" * depth
    target = PATH[to].removesuffix("index.html")
    return (p + target) or "./"

def head(lang, page, p, t):
    other = "en" if lang == "ko" else "ko"
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{URL[(l,page)]}">' for l in ("ko","en")) + f'<link rel="alternate" hreflang="x-default" href="{URL[("en",page)]}">'
    title = t["home_title"] if page == "home" else t["apps_title"]
    desc = t["home_desc"] if page == "home" else t["apps_desc"]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{URL[(lang,page)]}">{alts}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://agrove.kr/assets/agrove-banner.png"><meta property="og:url" content="{URL[(lang,page)]}">
<link rel="icon" href="{p}assets/agrove.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{FONT}">
<link rel="stylesheet" href="{p}assets/site.css?v={VER['site.css']}">
<script src="{p}assets/grove.js?v={VER['grove.js']}" defer></script>
</head>'''

def header(lang, page, p, t):
    home = rel((lang,page),(lang,"home"))
    anchor = "" if page == "home" else home
    apps = rel((lang,page),(lang,"apps"))
    cur = ' aria-current="page"' if page == "apps" else ""
    ko_link = rel((lang,page),("ko",page)); en_link = rel((lang,page),("en",page))
    toggle = ('<span aria-current="true">KO</span>' + f'<a href="{en_link}" lang="en" hreflang="en">EN</a>') if lang == "ko" else (f'<a href="{ko_link}" lang="ko" hreflang="ko">KO</a>' + '<span aria-current="true">EN</span>')
    home_label = "A GROVE 홈" if lang == "ko" else "A GROVE home"
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="topbar"><div class="head wrap">
<a class="identity" href="{home}" aria-label="{home_label}"><img src="{p}assets/brand/slash-lockup.svg" width="638" height="102" alt="A GROVE"></a>
<nav class="nav" aria-label="{t["menu"]}"><a href="{anchor}#work">{t["nav_work"]}</a><a class="nav-about" href="{anchor}#about">{t["nav_about"]}</a><a href="{anchor}#contact">{t["nav_contact"]}</a><div class="lang" role="group" aria-label="{t["lang_group"]}">{toggle}</div></nav>
</div></header>'''

TREES = {  # (trunk height, leaf pairs, color) per project
  "snowliner": (96, 5, "#5f8a5d"), "plico": (78, 4, "#7fa36b"),
  "iremote": (104, 6, "#24493a"), "sideby": (86, 5, "#adc59c"),
}

def tree_svg(k):
    h, n, c = TREES[k]
    base, top = 128, 128 - h
    parts = [f'<path d="M50 {base}V{top+6}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>']
    for i in range(n):
        f = i / max(1, n - 1)
        y = base - h * (0.30 + f * 0.62)
        sz = 22 * (1 - f * 0.45)
        for d in (-1, 1):
            tip = 50 + d * sz
            parts.append(f'<path d="M50 {y:.1f}Q{50+d*sz*0.15:.1f} {y-sz*0.75:.1f} {tip:.1f} {y-sz*0.55:.1f}Q{50+d*sz*0.6:.1f} {y-sz*0.05:.1f} 50 {y:.1f}Z" fill="{c}"/>')
    parts.append(f'<path d="M50 {top}Q44 {top+10} 50 {top+18}Q56 {top+10} 50 {top}Z" fill="{c}"/>')
    return f'<svg class="tree" viewBox="0 0 100 130" aria-hidden="true">{"".join(parts)}</svg>'

def plots(t, p):
    out = []
    for i,(k,n,u,d,m) in enumerate(t["apps"]):
        out.append(f'''<li><a class="plot" href="{u}">
<div class="plot-top"><img src="{p}assets/{k}.png" alt="" width="64" height="64" loading="lazy"><span class="tag">{t["tags"][k]}</span></div>
<h3>{n}</h3><p>{d}</p><span class="more">{m} <span aria-hidden="true">↗</span></span>{tree_svg(k)}
</a></li>''')
    return '<ul class="plots reveal" id="plots" data-rail>' + "\n".join(out) + '</ul>'

def app_list(t, p):
    rows = "".join(f'''<li><a href="{u}"><img src="{p}assets/{k}.png" alt="" width="48" height="48" loading="lazy"><span class="al-copy"><strong>{n}</strong><span>{d}</span></span><span class="al-more">{m} <span aria-hidden="true">↗</span></span></a></li>''' for k,n,u,d,m in t["apps"])
    return f'<ul class="app-list reveal">{rows}</ul>'

def footer(lang, page, p, t):
    home = rel((lang,page),(lang,"home"))
    biz = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in t["biz"])
    return f'''<footer class="foot"><div class="wrap foot-in">
<a href="{home}" aria-label="A GROVE"><img class="foot-brand" src="{p}assets/brand/slash-lockup.svg" width="638" height="102" alt="A GROVE"></a>
<small>© A GROVE</small>
<a class="mail" href="mailto:prxyeo@gmail.com">{t["support"]} · prxyeo@gmail.com</a>
<dl class="biz" aria-label="{t["biz_label"]}">{biz}</dl>
</div></footer>'''

def home(lang):
    t = T[lang]; page = "home"; p = "../" * PATH[(lang,page)].count("/")
    return f'''{head(lang,page,p,t)}
<body>
{header(lang,page,p,t)}
<main id="main">
<section class="hero" data-grove-host aria-labelledby="hero-title">
<canvas class="grove" aria-hidden="true"></canvas>
<div class="wrap hero-in">
<p class="eyebrow">{t["eyebrow"]}</p>
<h1 id="hero-title">{t["h1"]}</h1>
<div class="actions"><a class="btn btn-solid" href="#work">{t["cta1"]} <span class="arrow" aria-hidden="true">↓</span></a><a class="btn btn-ghost" href="#contact">{t["cta2"]}</a></div>
</div>
</section>
<section class="section work" id="work" aria-labelledby="work-title">
<div class="wrap section-head reveal"><div><p class="eyebrow">{t["work_eyebrow"]}</p><h2 id="work-title">{t["work_h2"]}</h2></div>
<div class="rail-nav"><button type="button" class="rail-btn" data-dir="-1" aria-controls="plots" aria-label="{t["prev"]}">←</button><button type="button" class="rail-btn" data-dir="1" aria-controls="plots" aria-label="{t["next"]}">→</button></div></div>
{plots(t,p)}
</section>
<section class="about section" id="about" aria-labelledby="about-title"><div class="wrap about-in">
<div class="about-lead reveal"><p class="eyebrow">{t["about_eyebrow"]}</p><h2 id="about-title">{t["about_h2"]}</h2><p>{t["about_p"]}</p></div>
<div class="about-side reveal" style="--d:.12s"><h3 class="do-label">{t["do_label"]}</h3><ul class="do">{"".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a,b in t["do_items"])}</ul></div>
</div></section>
<section class="section wrap contact" id="contact" aria-labelledby="contact-title"><div class="contact-card reveal">
<div><p class="eyebrow">{t["contact_eyebrow"]}</p><h2 id="contact-title">{t["contact_h2"]}</h2><p>{t["contact_p"]}</p></div>
<a class="btn btn-light" href="mailto:prxyeo@gmail.com">{t["contact_btn"]} <span aria-hidden="true">↗</span></a>
</div></section>
</main>
{footer(lang,page,p,t)}
</body>
</html>
'''

def apps(lang):
    t = T[lang]; page = "apps"; p = "../" * PATH[(lang,page)].count("/")
    return f'''{head(lang,page,p,t)}
<body class="catalog-page">
{header(lang,page,p,t)}
<main id="main">
<div class="wrap page-head reveal"><p class="eyebrow">{t["apps_eyebrow"]}</p><h1>{t["apps_h1"]}</h1></div>
<div class="wrap">{app_list(t,p)}</div>
</main>
{footer(lang,page,p,t)}
</body>
</html>
'''

for lang in ("ko","en"):
    for page, fn in (("home",home),("apps",apps)):
        out = SITE / PATH[(lang,page)]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fn(lang))
        print("wrote", out)
