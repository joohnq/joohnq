"""Generate assets/bento-{dark,light}.svg (the README hero) from one layout + two palettes.

Edit the copy/layout below, then run from the repo root:

    python3 scripts/generate_bento.py

Both SVGs are rewritten in place; README.md picks dark/light via <picture>.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets"

MONO = "'SFMono-Regular', ui-monospace, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

THEMES = {
    "dark": dict(
        sfx="", dot="#1E232D", tile="#11141B", tileStroke="#262C38", chip="#171C26", chipStroke="#2A3140",
        title="#F8FAFC", body="#94A3B8", muted="#64748B", soft="#CBD5E1", chipText="#E2E8F0", rule="#222834",
        green="#10B981", greenBase="#00A868", violet="#8B5CF6", violetBase="#7F52FF", sky="#38BDF8",
        glowHero=0.18, glowHero2=0.04, glowSide=0.14, glowKmp=0.14,
        bigFrom="#FFFFFF", bigTo="#A7F3D0",
        coreFill="#161A26", coreChip="#1D2233", coreChipStroke="#2E354A", node="#161C24", nodeStroke="#273242",
        kmpChip="#1C192E", kmpChipText="#C4B5FD", cmpChip="#0F251E", cmpChipText="#6EE7B7",
        skyChip="#102233", skyChipText="#7DD3FC", pill="#171C26", pillStroke="#2A3140",
    ),
    "light": dict(
        sfx="Light", dot="#E5E7EB", tile="#F9FAFB", tileStroke="#E2E8F0", chip="#FFFFFF", chipStroke="#DCE2EA",
        title="#0F172A", body="#475569", muted="#64748B", soft="#334155", chipText="#1E293B", rule="#E2E8F0",
        green="#059669", greenBase="#00A868", violet="#7C3AED", violetBase="#7F52FF", sky="#0284C7",
        glowHero=0.11, glowHero2=0.02, glowSide=0.09, glowKmp=0.08,
        bigFrom="#0F172A", bigTo="#047857",
        coreFill="#FFFFFF", coreChip="#F5F3FF", coreChipStroke="#DDD6FE", node="#FFFFFF", nodeStroke="#DCE2EA",
        kmpChip="#F5F3FF", kmpChipText="#6D28D9", cmpChip="#ECFDF5", cmpChipText="#047857",
        skyChip="#F0F9FF", skyChipText="#0369A1", pill="#FFFFFF", pillStroke="#DCE2EA",
    ),
}

W, H = 900, 860


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, fill, size, family=SANS, weight=None, anchor=None, ls=None, extra=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    w = f' font-weight="{weight}"' if weight else ""
    l = f' letter-spacing="{ls}"' if ls is not None else ""
    return (f'<text x="{x}" y="{y}"{a} fill="{fill}" font-family="{family}" '
            f'font-size="{size}"{w}{l}{extra}>{esc(s)}</text>')


def chip_w(label, size=10.5, pad=20):
    return round(len(label) * size * 0.6 + pad)


def chips_row(t, x, y, items, h=24, gap=7, size=10.5):
    """items: list of (label, style) where style in {None,'kmp','cmp','sky'}"""
    out, cx = [], x
    for label, style in items:
        w = chip_w(label, size)
        fill, stroke, tc, op, wt = t["chip"], t["chipStroke"], t["chipText"], None, None
        if style == "kmp":
            fill, stroke, tc, op, wt = t["kmpChip"], t["violetBase"], t["kmpChipText"], 0.55, 600
        elif style == "cmp":
            fill, stroke, tc, op, wt = t["cmpChip"], t["greenBase"], t["cmpChipText"], 0.55, 600
        elif style == "sky":
            fill, stroke, tc, op, wt = t["skyChip"], t["sky"], t["skyChipText"], 0.55, 600
        so = f' stroke-opacity="{op}"' if op else ""
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}"{so}/>')
        out.append(text(cx + w / 2, y + h / 2 + 3.8, label, tc, size, MONO, wt, "middle"))
        cx += w + gap
    return out, cx - gap


def tile(t, x, y, w, h, *, dots=False, glow=None):
    s = t["sfx"]
    out = [f'<g transform="translate({x}, {y})">',
           f'<rect width="{w}" height="{h}" rx="16" fill="{t["tile"]}" stroke="{t["tileStroke"]}" stroke-width="1"/>']
    if dots:
        out.append(f'<rect width="{w}" height="{h}" rx="16" fill="url(#dotGrid{s})"/>')
    if glow:
        out.append(f'<rect width="{w}" height="{h}" rx="16" fill="url(#{glow}{s})"/>')
    return out


def label(t, x, y, s, color):
    return text(x, y, s, color, 10, MONO, 600, ls=1.1)


def build(t):
    s = t["sfx"]
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg">',
         "<defs>",
         f'<pattern id="dotGrid{s}" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="{t["dot"]}"/></pattern>',
         f'<radialGradient id="heroGlow{s}" cx="90%" cy="12%" r="62%"><stop offset="0%" stop-color="#00A868" stop-opacity="{t["glowHero"]}"/><stop offset="65%" stop-color="#00A868" stop-opacity="{t["glowHero2"]}"/><stop offset="100%" stop-color="#00A868" stop-opacity="0"/></radialGradient>',
         f'<radialGradient id="sideGlow{s}" cx="85%" cy="18%" r="68%"><stop offset="0%" stop-color="#7F52FF" stop-opacity="{t["glowSide"]}"/><stop offset="100%" stop-color="#7F52FF" stop-opacity="0"/></radialGradient>',
         f'<radialGradient id="aiGlow{s}" cx="88%" cy="0%" r="60%"><stop offset="0%" stop-color="#7F52FF" stop-opacity="{t["glowSide"]}"/><stop offset="100%" stop-color="#7F52FF" stop-opacity="0"/></radialGradient>',
         f'<radialGradient id="kmpGlow{s}" cx="25%" cy="52%" r="55%"><stop offset="0%" stop-color="#7F52FF" stop-opacity="{t["glowKmp"]}"/><stop offset="100%" stop-color="#7F52FF" stop-opacity="0"/></radialGradient>',
         f'<linearGradient id="bigText{s}" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{t["bigFrom"]}"/><stop offset="100%" stop-color="{t["bigTo"]}"/></linearGradient>',
         f'<linearGradient id="lineTop{s}" x1="0%" y1="50%" x2="100%" y2="0%"><stop offset="0%" stop-color="{t["violet"]}"/><stop offset="100%" stop-color="{t["green"]}"/></linearGradient>',
         f'<linearGradient id="lineBot{s}" x1="0%" y1="50%" x2="100%" y2="100%"><stop offset="0%" stop-color="{t["violet"]}"/><stop offset="100%" stop-color="{t["sky"]}"/></linearGradient>',
         "</defs>"]

    # ---------- ROW 1 ----------
    # Hero
    o += ["<!-- HERO -->"] + tile(t, 2, 2, 592, 188, dots=True, glow="heroGlow")
    pill = "Software Engineer II @ Stone"
    pw = round(len(pill) * 11 * 0.6 + 44)
    o += [f'<rect x="24" y="22" width="{pw}" height="26" rx="13" fill="{t["pill"]}" stroke="{t["pillStroke"]}" stroke-width="1"/>',
          f'<circle cx="38" cy="35" r="6.5" fill="#00A868" fill-opacity="0.22"/>',
          f'<circle cx="38" cy="35" r="3.5" fill="{t["green"]}"/>',
          text(51, 39, pill, t["soft"], 11, MONO, 500),
          text(568, 39, "@joohnq", t["muted"], 11.5, MONO, anchor="end"),
          text(24, 94, "João Henrique", t["title"], 36, SANS, 700, ls=-1.1),
          text(24, 122, "Mobile engineer specializing in Android and Kotlin Multiplatform.", t["body"], 14.5),
          f'<line x1="24" y1="147" x2="568" y2="147" stroke="{t["rule"]}" stroke-width="1"/>',
          text(24, 170, "Brazil (UTC-3)   ·   Kotlin · KMP · Compose Multiplatform   ·   PT / EN", t["muted"], 11, MONO),
          "</g>"]

    # Featured achievement
    o += ["<!-- FEATURED: CMP MIGRATION -->"] + tile(t, 608, 2, 290, 188, glow="sideGlow")
    o += [label(t, 22, 30, "LED  ·  CMP MIGRATION", t["violet"]),
          text(22, 86, "100%", "url(#bigText%s)" % s, 52, SANS, 800, ls=-2),
          text(22, 108, "of users moved to Compose Multiplatform", t["body"], 12),
          text(22, 124, "in the transfers flow. Zero support tickets.", t["body"], 12)]
    c, _ = chips_row(t, 22, 142, [("2 apps", None), ("Android + iOS", None), ("4+ features", None)], h=24, gap=6, size=10)
    o += c + ["</g>"]

    # ---------- ROW 2 ----------
    o += ["<!-- ARCHITECTURE -->"] + tile(t, 2, 204, 516, 204, dots=True, glow="kmpGlow")
    o += [label(t, 22, 30, "WHAT I BUILD WITH  ·  ONE CODEBASE, TWO PLATFORMS", t["body"]),
          f'<rect x="22" y="48" width="222" height="110" rx="12" fill="{t["coreFill"]}" stroke="{t["violetBase"]}" stroke-opacity="0.6" stroke-width="1.2"/>',
          f'<circle cx="38" cy="67" r="4" fill="{t["violet"]}"/>',
          text(49, 71, "Shared Kotlin · commonMain", t["title"], 12.5, SANS, 600)]
    for (cx, cy, lab) in [(34, 84, "Domain"), (136, 84, "Data"), (34, 118, "MVI State"), (136, 118, "Compose UI")]:
        o += [f'<rect x="{cx}" y="{cy}" width="{94 if cx == 34 else 96}" height="26" rx="6" fill="{t["coreChip"]}" stroke="{t["coreChipStroke"]}" stroke-width="1"/>',
              text(cx + (47 if cx == 34 else 48), cy + 17, lab, t["soft"], 10.5, MONO, anchor="middle")]
    o += [f'<path d="M 244 103 C 276 103, 276 73, 308 73" stroke="url(#lineTop{s})" stroke-width="1.8" fill="none"/>',
          f'<path d="M 244 103 C 276 103, 276 133, 308 133" stroke="url(#lineBot{s})" stroke-width="1.8" fill="none"/>',
          f'<circle cx="244" cy="103" r="3.5" fill="{t["violet"]}"/>',
          f'<circle cx="308" cy="73" r="3.5" fill="{t["green"]}"/>',
          f'<circle cx="308" cy="133" r="3.5" fill="{t["sky"]}"/>']
    for (ny, col, lab, main) in [(48, t["green"], "ANDROID", "Jetpack Compose"), (108, t["sky"], "iOS", "Compose Multiplatform")]:
        o += [f'<rect x="308" y="{ny}" width="186" height="50" rx="10" fill="{t["node"]}" stroke="{t["nodeStroke"]}" stroke-width="1"/>',
              f'<rect x="308" y="{ny + 9}" width="3" height="32" rx="1.5" fill="{col}"/>',
              text(324, ny + 20, lab, col, 10, MONO, 600),
              text(324, ny + 39, main, t["title"], 13.5, SANS, 600)]
    o += [text(22, 185, "Logic and UI written once in Kotlin, shipped to Android and iOS.", t["muted"], 12),
          "</g>"]

    # Highlights
    o += ["<!-- RECENT WORK -->"] + tile(t, 532, 204, 366, 204)
    o += [label(t, 22, 30, "RECENT WORK  ·  STONE", t["green"])]
    items = [
        (t["green"], "Credit payment option", "Shipped end-to-end in a high-traffic financial flow."),
        (t["violet"], "Server-Driven UI", "Backend-driven content and layout, no app release."),
        (t["sky"], "Leaner architecture", "Decoupled KMP navigation, simplified MVI, cut legacy."),
        (t["muted"], "Production debugging", "~15 critical-flow bugs fixed via Datadog & Amplitude."),
    ]
    for i, (col, head, sub) in enumerate(items):
        y = 58 + i * 36
        o += [f'<circle cx="26" cy="{y - 4}" r="3.5" fill="{col}"/>',
              text(38, y, head, t["title"], 12.5, SANS, 600),
              text(38, y + 16, sub, t["body"], 11.5)]
    o += ["</g>"]

    # ---------- ROW 3 ----------
    RH = 226
    o += ["<!-- HOW I WORK -->"] + tile(t, 2, 422, 441, RH)
    o += [label(t, 22, 30, "HOW I WORK", t["body"])]
    practices = [
        (t["green"], "Clean, modular code", "Clean Architecture, MVI / MVVM, SOLID, feature modules, DI."),
        (t["violet"], "Tested by default", "Unit, snapshot (Paparazzi) and E2E tests on critical paths."),
        (t["sky"], "Ship safely", "Feature flags, progressive rollouts, A/B tests, monitoring."),
        (t["muted"], "End-to-end ownership", "From spec to store: architecture, CI/CD and releases."),
    ]
    for i, (col, head, sub) in enumerate(practices):
        y = 60 + i * 44
        o += [text(22, y, f"0{i + 1}", col, 11.5, MONO, 600),
              text(48, y, head, t["title"], 12.5, SANS, 600),
              text(48, y + 16, sub, t["body"], 11.5)]
    o += ["</g>"]

    o += ["<!-- TOOLBELT -->"] + tile(t, 457, 422, 441, RH)
    o += [label(t, 22, 30, "TOOLBELT", t["body"])]
    rows = [
        ("CORE", [("Kotlin", None), ("KMP", "kmp"), ("Coroutines", None), ("Flow", None), ("StateFlow", None)]),
        ("UI", [("Compose Multiplatform", "kmp"), ("Jetpack Compose", "cmp"), ("SDUI", None)]),
        ("LIBS", [("Retrofit", None), ("Room", None), ("SQLDelight", None), ("Koin", None), ("Hilt", None)]),
        ("TEST", [("JUnit", None), ("MockK", None), ("Paparazzi", None), ("Espresso", None)]),
        ("OPS", [("Datadog", None), ("Amplitude", None), ("Firebase", None), ("Gradle", None), ("CI/CD", None)]),
    ]
    for i, (lab, chips) in enumerate(rows):
        y = 46 + i * 34
        o.append(text(22, y + 16, lab, t["muted"], 10.5, MONO, 600))
        c, end = chips_row(t, 70, y, chips)
        assert end <= 441 - 18, (lab, end)
        o += c
    o += ["</g>"]

    # ---------- ROW 4: AI ----------
    o += ["<!-- HOW I WORK WITH AI -->"] + tile(t, 2, 662, 896, 196, dots=True, glow="aiGlow")
    o += [label(t, 22, 30, "HOW I WORK WITH AI  ·  SPEC-DRIVEN, AGENT-ASSISTED", t["violet"]),
          text(874, 30, "Claude Code  ·  Orca", t["muted"], 10.5, MONO, 500, anchor="end")]
    steps = [
        (t["green"], "/grill-me", "Discovery", "An agent grills me on", "edge cases and scope."),
        (t["green"], "/prd", "Requirements", "MoSCoW scope and", "acceptance criteria."),
        (t["sky"], "/sdd", "Design", "Architecture, contracts,", "state and error paths."),
        (t["sky"], "/sprint", "Breakdown", "Atomic tasks with a", "clear Definition of Done."),
        (t["violet"], "/orchestration", "Build & review", "Parallel agents in", "isolated worktrees."),
    ]
    nw, gap, ny, nh = 156, 18, 48, 100
    for i, (col, cmd, head, l1, l2) in enumerate(steps):
        x = 22 + i * (nw + gap)
        last = i == len(steps) - 1
        stroke = f'stroke="{t["violetBase"]}" stroke-opacity="0.6" stroke-width="1.2"' if last else f'stroke="{t["chipStroke"]}" stroke-width="1"'
        fill = t["kmpChip"] if last else t["chip"]
        o += [f'<rect x="{x}" y="{ny}" width="{nw}" height="{nh}" rx="12" fill="{fill}" {stroke}/>',
              text(x + 14, ny + 23, f"0{i + 1}", t["muted"], 10, MONO, 600),
              text(x + 34, ny + 23, cmd, col, 10.5, MONO, 600),
              text(x + 14, ny + 47, head, t["title"], 13, SANS, 600),
              text(x + 14, ny + 67, l1, t["body"], 11),
              text(x + 14, ny + 83, l2, t["body"], 11)]
        if not last:
            ax = x + nw
            o += [f'<line x1="{ax + 3}" y1="{ny + nh / 2}" x2="{ax + gap - 6}" y2="{ny + nh / 2}" stroke="{t["muted"]}" stroke-width="1.4"/>',
                  f'<polygon points="{ax + gap - 7},{ny + nh / 2 - 3.5} {ax + gap - 2},{ny + nh / 2} {ax + gap - 7},{ny + nh / 2 + 3.5}" fill="{t["muted"]}"/>']
    o += [text(22, 177, "A pipeline of Claude Code skills I wrote myself. At Stone: AI in an internal team tool, plus AI-assisted specs, refinements and docs.", t["muted"], 12),
          "</g>"]

    o.append("</svg>")
    return "\n".join(o) + "\n"


for name, theme in THEMES.items():
    (OUT / f"bento-{name}.svg").write_text(build(theme), encoding="utf-8")
    print("wrote", OUT / f"bento-{name}.svg")
