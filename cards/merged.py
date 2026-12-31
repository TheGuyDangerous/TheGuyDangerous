from common import *

FLUTTER = '<svg x="-24" y="-26" width="48" height="52" viewBox="0 0 24 24"><path fill="#027DFD" d="M14.314 0L2.3 12 6 15.7 21.684.013h-7.357zm.014 11.072L7.857 17.53l6.47 6.47H21.7l-6.46-6.468 6.46-6.46h-7.37z"/></svg>'
HTMLUNIT = '<svg x="-30" y="-11" width="60" height="22" viewBox="0 0 169 62"><path fill="#4C8100" d="M24 0h13L13 31l24 31H24L0 31zM122 0h7l-16 62h-7zM132 0h13l24 31-24 31h-13l24-31z"/><path fill="#FF6A00" d="M49 2h8v25h30V2h8v58h-8V34H57v26h-8z"/></svg>'
MERGED = [
    ("ehabterra/apispec", "APISPEC", "OpenAPI specs straight from Go code", [1147, 1154], LIME, "GO"),
    ("fbsamples/threads_api", "META", "Threads API, official sample app", [6], LAVENDER, "meta.png"),
    ("onecompiler/cheatsheets", "ONECOMPILER", "Developer cheat sheets", [83, 512], MINT, "onecompiler.png"),
    ("thedotmack/claude-mem", "CLAUDE MEM", "Memory for coding agents", [8325], CORAL, "claude-mem.png"),
    ("mucommander/mucommander", "MUCOMMANDER", "Dual-pane file manager", [1564], LAVENDER, "mucommander.png"),
    ("MontFerret/ferret", "FERRET", "Query language for web data", [1261], MINT, "ferret.png"),
    ("nisrulz/flutter-examples", "FLUTTER EXAMPLES", "Example apps for Flutter devs", [117], YELLOW, FLUTTER),
    ("letsar/flutter_slidable", "FLUTTER SLIDABLE", "Swipe actions for Flutter lists", [570], CORAL, FLUTTER),
    ("HtmlUnit/htmlunit", "HTMLUNIT", "GUI-less browser for Java programs", [1247], LIME, HTMLUNIT),
]
STAMP = ".stamp{animation:s .5s ease-out .3s both}@keyframes s{from{transform:scale(1.8);opacity:0}}"


def logo(mark):
    if mark.endswith(".png"):
        return image(mark, -36, -36, 72, 72, 'clip-path="url(#l)"')
    return mark if mark.startswith("<svg") else caps(mark, 0, 16, 46, "#00ADD8", "middle")


def merged_card(repo, title, about, prs, tint, mark):
    numbers = " ".join(f"#{n}" for n in prs)
    stars = short(rest(f"repos/{repo}")["stargazers_count"])
    body = f'''<clipPath id="l"><rect x="-36" y="-36" width="72" height="72" rx="16"/></clipPath>
<path fill="{tint}" opacity=".35" d="M0 0h142l-34 160H0z"/><path fill="{tint}" d="M0 0h130L96 160H0z"/>
<g transform="translate(57 80) rotate(-8)"><rect x="-36" y="-36" width="72" height="72" rx="16" fill="#fff"/>{logo(mark)}</g>
{caps(title, 156, 56, 42, "#fff")}{text(about, 156, 80, 14, "#c4d0cf")}
<svg x="156" y="117" width="17" height="17" viewBox="0 0 16 16"><path fill="{YELLOW}" d="{STAR}"/></svg>{text(stars, 179, 131, 15, "#fff", 'font-weight="600"')}
<g transform="translate(366 121) rotate(-7)"><g class="stamp"><rect x="-54" y="-24" width="108" height="48" rx="8" fill="none" stroke="{tint}" stroke-width="2.5"/>{caps("MERGED", 0, 3, 26, tint, "middle", 1.6)}{text(numbers, 0, 17, 11.5, tint, 'text-anchor="middle" font-weight="600"')}</g></g>'''
    return svg(440, 160, f"{title}, {repo}, merged {numbers}", body, style=STAMP)


def cards():
    return {repo.split("/")[1]: merged_card(repo, *rest_of) for repo, *rest_of in MERGED}
