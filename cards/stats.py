from datetime import date

from common import *
from data import load

LEVELS = {"NONE": PANEL, "FIRST_QUARTILE": "#46603a", "SECOND_QUARTILE": "#759f5c", "THIRD_QUARTILE": "#9ecb7a", "FOURTH_QUARTILE": LIME}
TINTS = [LIME, LAVENDER, MINT, YELLOW, CORAL]
WAVE = ".w{transform-box:fill-box;transform-origin:center;animation:w 1.6s ease-in-out infinite alternate}@keyframes w{to{transform:scaleY(.72)}}"


def header(title, width, icon):
    return f'{caps(title, 24, 47, 34, "#fff")}<rect x="{width - 58}" y="18" width="36" height="36" rx="10" fill="#1b2426" stroke="#34403f"/><g transform="translate({width - 40} 36)" fill="none" stroke="#dfe8e6" stroke-width="1.8" stroke-linecap="round">{icon}</g>'


MIC = '<rect x="-4" y="-10" width="8" height="13" rx="4"/><path d="M-8-1a8 8 0 0016 0M0 7v4"/>'
NOTE = '<rect x="-9" y="-9" width="12" height="12" rx="3"/><path d="M7-5v9a3 3 0 01-3 3h-9"/>'
CLOCK = '<circle r="9"/><path d="M0-5v5l4 2"/>'
CALENDAR = '<rect x="-9" y="-8" width="18" height="17" rx="3"/><path d="M-9-2h18M-4-11v5M4-11v5"/>'
LIST = '<path d="M-8-6H8M-8 0H8M-8 6h9"/>'


def streak(d):
    peak = max(d["recent"]) or 1
    bars = "".join(
        f'<rect class="w" style="animation-delay:-{i * 0.13:.2f}s" x="{178 + i * 5.45:.1f}" y="{118 - h:.1f}" width="3.2" height="{2 * h:.1f}" rx="1.6" fill="{LIME if n else "#3a4746"}"/>'
        for i, n in enumerate(d["recent"]) for h in [3 + 43 * (n / peak) ** 0.5]
    )
    number = str(d["current"])
    days = caps("DAY" if d["current"] == 1 else "DAYS", 24, 166, 24, LIME)
    longest, after = pill(f'LONGEST {d["longest"]} DAYS', 24, 188, MINT, "#17322d")
    total, _ = pill(f'{d["total"]:,} CONTRIBUTIONS SO FAR', after, 188, PANEL, "#fff")
    size = min(96, 140 / caps_width(number, 1, 0))
    return svg(440, 232, f"Current streak {number} days, longest {d['longest']} days", header("STREAK", 440, MIC) + caps(number, 22, 141, size, "#fff") + days + bars + longest + total, style=WAVE)


def numbers(d):
    notes = [("This year", d["year"]), ("Stars earned", d["stars"]), ("PRs merged", d["merged"]), ("Issues opened", d["issues"]), ("Public repos", d["repos"]), ("Followers", d["followers"])]
    body = ""
    for i, (label, value) in enumerate(notes):
        x, y = 24 + i % 3 * 134 + 62, 68 + i // 3 * 78 + 35
        body += f'<g transform="translate({x} {y}) rotate({(-1.5, 1, -1)[i % 3] * (1 if i < 3 else -1)})"><rect x="-62" y="-35" width="124" height="70" rx="11" fill="{TINTS[i % 5]}"/>{text(label, -50, -15, 11.5, "#2b3a38")}{caps(f"{value:,}", -50, 24, 39, "#11180f")}</g>'
    return svg(440, 232, "GitHub numbers: " + ", ".join(f"{k} {v}" for k, v in notes), header("NUMBERS", 440, NOTE) + body)


def year(d):
    body, month = "", None
    for i, week in enumerate(d["weeks"]):
        first = date.fromisoformat(week[0]["date"])
        x = 25 + i * 15.7
        if first.month != month and i < len(d["weeks"]) - 2:
            if first.day <= 7:
                body += text(first.strftime("%b"), f"{x:.1f}", 80, 11.5, MUTED)
            month = first.month
        for day in week:
            row = (date.fromisoformat(day["date"]).weekday() + 1) % 7
            body += f'<rect x="{x:.1f}" y="{90 + row * 15.7:.1f}" width="12.7" height="12.7" rx="3.6" fill="{LEVELS[day["contributionLevel"]]}"/>'
    count = f'{d["year"]:,} CONTRIBUTIONS'
    return svg(880, 220, f"{count.lower()} in the last year", header("LAST 12 MONTHS", 880, CALENDAR) + pill(count, 880 - 74 - caps_width(count, 16) - 24, 23, LIME, "#11180f")[0] + body)


def languages(title, counts):
    total, body = sum(counts.values()) or 1, ""
    top = [(name, n) for name, n in counts.most_common(5) if n / total >= 0.01]
    for i, (name, n) in enumerate(top):
        y, share = 82 + i * 35, n / total
        body += f'<circle cx="37" cy="{y}" r="12" fill="{TINTS[i]}"/><path fill="#11180f" d="M34 {y - 5.5}l8 5.5-8 5.5z"/>{text(name, 60, y + 5, 14, "#fff")}<rect x="160" y="{y - 4}" width="200" height="8" rx="4" fill="{PANEL}"/><rect x="160" y="{y - 4}" width="{max(8, 200 * share):.1f}" height="8" rx="4" fill="{TINTS[i]}"/>{caps(f"{share:.0%}", 414, y + 6.5, 19, "#fff", "end")}'
    return svg(440, 248, f"{title}: " + ", ".join(f"{k} {n / total:.0%}" for k, n in top), header(title, 440, LIST) + body)


def clock(d):
    peak = max(d["hours"].values(), default=1)
    best = max(range(24), key=lambda h: d["hours"][h])
    name = lambda h: f"{h % 12 or 12} {'AM' if h < 12 else 'PM'}"
    body = ""
    for h in range(24):
        size, x = 6 + 92 * d["hours"][h] / peak, 26 + h * 34.8
        body += f'<rect x="{x:.1f}" y="{180 - size:.1f}" width="26" height="{size:.1f}" rx="8" fill="{YELLOW if h == best else LAVENDER if d["hours"][h] else PANEL}"/>'
        if h % 3 == 0:
            body += text(name(h).lower(), f"{x + 13:.1f}", 202, 11.5, MUTED, 'text-anchor="middle"')
    label = f"PEAK AT {name(best)} IST"
    return svg(880, 218, f"When I code: {label.lower()}", header("WHEN I CODE", 880, CLOCK) + pill(label, 880 - 74 - caps_width(label, 16) - 24, 23, YELLOW, "#11180f")[0] + body)


def cards():
    d = load("TheGuyDangerous")
    return {
        "streak": streak(d), "numbers": numbers(d), "year": year(d), "clock": clock(d),
        "languages-repos": languages("REPOS BY LANGUAGE", d["by_repos"]), "languages-commits": languages("COMMITS BY LANGUAGE", d["by_commits"]),
    }
