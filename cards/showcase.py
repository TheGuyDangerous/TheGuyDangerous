from common import *

INK = "#11180f"
PHONES = (
    f'<g transform="translate(322 178) rotate(-20)">{image("phone1.png", -62, -125, 124, 250)}</g>'
    f'<g transform="translate(424 96) rotate(-20)">{image("phone2.png", -62, -125, 124, 250)}</g>'
)
KITCHEN = (
    f'<g transform="translate(376 92) rotate(-12)"><rect x="-122" y="-80" width="244" height="152" rx="10" fill="{NIGHT}"/>'
    f'<circle cx="-108" cy="-69" r="3.5" fill="#ff5f57"/><circle cx="-96" cy="-69" r="3.5" fill="#febc2e"/><circle cx="-84" cy="-69" r="3.5" fill="#28c840"/>'
    f'{image("site.jpg", -116, -58, 232, 130)}</g>'
    f'{image("momos.png", 236, 146, 142, 92)}{image("jalebi.png", 352, 140, 92, 100)}'
)


def tilted(name, x, y, width, height, angle=-14):
    return f'<g transform="translate({x} {y}) rotate({angle})">{image(name, -width / 2, -height / 2, width, height)}</g>'


PROJECTS = [
    ("Voicerra", "VOICERRA", "AN AUDIO REVOLUTION", ["Record, transcribe,", "translate, take notes"], LIME, "#8fbf66", PHONES),
    ("FoodCoders", "FOODCODERS", "AN OPEN SOURCE COOKBOOK", ["Recipes cooked up by", "the community"], CORAL, "#e8743f", KITCHEN),
    ("Freelexity", "FREELEXITY", "OPEN SOURCE ANSWER ENGINE", ["Ask anything, get answers", "with their sources"], LAVENDER, "#94a5e0", tilted("freelexity.png", 366, 172, 186, 260, -18)),
    ("Syncy", "SYNCY", "YOUR FILES. YOUR DEVICES.", ["Folders in sync, directly", "from device to device"], "#8fb4ff", "#5a86ea", tilted("syncy.png", 378, 142, 288, 190)),
    ("Claudamangala", "CLAUDAMANGALA", "A MACOS MENU BAR APP", ["Claude Code accounts,", "one click away"], YELLOW, "#dcb71a", tilted("claudamangala.png", 368, 160, 192, 172, -12)),
    ("SannDrive", "SANNDRIVE", "YOUR TELEGRAM CLOUD", ["A personal drive for", "phone and desktop"], MINT, "#5fcdb4", tilted("sanndrive.png", 396, 150, 290, 193)),
    ("TheatreTime", "THEATRETIME", "MOVIES AND SERIES", ["A whole cinema,", "built in Flutter"], "#ff8f9f", "#e2596f", tilted("theatretime.png", 362, 178, 140, 303, -20)),
    ("Crushifier", "CRUSHIFIER", "FOR YOUR VALENTINE", ["The question they", "cannot say no to"], "#ffc3d8", "#ef8fb4", tilted("crushifier.png", 380, 148, 270, 173)),
]


def poster(repo, title, tag, lines, tint, shade, art):
    info = rest(f"repos/TheGuyDangerous/{repo}")
    width = caps_width(tag, 17, 0.9) + 20
    facts = [(short(info["stargazers_count"]), STAR)] if info["stargazers_count"] else []
    facts += [(f'{info["forks_count"]} FORK{"S" * (info["forks_count"] > 1)}', "")] if info["forks_count"] else []
    facts += [(info["language"].upper(), "")] if len(facts) < 2 else []
    pills, after = "", 24
    for label, icon in facts:
        drawn, after = pill(label, after, 198, INK, "#fff", icon)
        pills += drawn
    body = f'''<path fill="{shade}" opacity=".55" d="M250 0h80l-70 248h-80z"/><path fill="{shade}" d="M372 0h68v248H302z"/>
{art}{caps(title, 23, 82, min(64, 212 / caps_width(title, 1, 0.01)), INK)}
<rect x="24.5" y="96" width="{width:.1f}" height="27" fill="none" stroke="{INK}" stroke-width="2.5"/>{caps(tag, 34.5, 115.5, 17, INK, gap=0.9)}
{"".join(text(line, 24, 150 + 18 * i, 14, INK, 'font-weight="500"') for i, line in enumerate(lines))}{pills}'''
    return svg(440, 248, f"{title}: {tag}", body, fill=tint)


def cards():
    return {project[0].lower(): poster(*project) for project in PROJECTS}
