"""Generate the profile banner and the link button (usage: python gen_svgs.py <out_dir>)."""
import random, sys, os

random.seed(7)
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BL, CY, DEEP, BG, DIM, TXT = "#4a9eff", "#8cc8ff", "#2563c9", "#060b14", "#6f86a8", "#d5e1f0"
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono','Courier New',monospace"
SANS = "Inter,'Segoe UI','Helvetica Neue',Arial,sans-serif"
CW = 0.6  # monospace char width ratio
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def typed(x, y, parts, size, begin, dur, uid):
    """Typewriter text in monospace. parts = [(text, fill), ...]"""
    raw = "".join(t for t, _ in parts)
    n = len(raw)
    w = n * size * CW
    vals = ";".join(f"{w * i / n:.1f}" for i in range(n + 1))
    spans = "".join(f'<tspan fill="{f}">{esc(t)}</tspan>' for t, f in parts)
    return (
        f'<clipPath id="{uid}"><rect x="{x}" y="{y - size}" width="0" height="{size * 1.5}">'
        f'<animate attributeName="width" values="{vals}" begin="{begin}s" dur="{dur}s" calcMode="discrete" fill="freeze"/>'
        f"</rect></clipPath>"
        f'<text x="{x}" y="{y}" font-size="{size}" textLength="{w:.1f}" '
        f'lengthAdjust="spacingAndGlyphs" clip-path="url(#{uid})">{spans}</text>'
    ), w


# ---------------------------------------------------------------- banner
W, H, X = 1200, 380, 48
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}">']
s.append("""<style>
.blink{animation:blink 1.1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.in{opacity:0;animation:in .6s ease-out forwards}
@keyframes in{to{opacity:1}}
.ag{animation:ag 3s ease-in-out infinite}
@keyframes ag{0%,100%{opacity:.2}50%{opacity:.9}}
</style>""")
s.append(f"""<defs>
<linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1424"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="{BL}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="12"/></clipPath>
</defs>""")
s.append(f'<rect width="{W}" height="{H}" rx="12" fill="url(#bgg)"/>')
s.append('<g clip-path="url(#frame)">')

# title bar
s.append(f'<rect width="{W}" height="36" fill="#0e1a2e"/><rect y="36" width="{W}" height="1" fill="{BL}" opacity=".35"/>')
for i in range(3):
    s.append(f'<circle cx="{22 + i * 20}" cy="18" r="6" fill="#2a3a55"/>')
s.append(f'<text x="90" y="23" font-size="13" fill="{DIM}">carlos@ua: ~/research</text>')

# command lines
t, _ = typed(X, 80, [("$ ", BL), ("whoami", TXT)], 16, 0.3, 0.5, "c1")
s.append(t)

# node grid (the swarm, kept as a quiet motif)
gx, gy, cols, rows, cell = 900, 78, 12, 6, 20
s.append('<g class="in" style="animation-delay:.6s">')
for r in range(rows):
    for c in range(cols):
        col = CY if random.random() < 0.12 else (DEEP if random.random() < 0.3 else BL)
        d = random.uniform(0, 3)
        dur = random.uniform(2.2, 4.2)
        s.append(f'<rect class="ag" style="animation-delay:{d:.2f}s;animation-duration:{dur:.2f}s" x="{gx + c * cell}" y="{gy + r * cell}" width="10" height="10" rx="2" fill="{col}"/>')
s.append("</g>")

# name
s.append(f'<g class="in" style="animation-delay:1s"><text x="{X}" y="186" font-family="{SANS}" font-size="62" font-weight="700" fill="#ffffff" letter-spacing="-1">Carlos Salas Alarcón</text></g>')
s.append(f'<rect x="{X}" y="208" width="0" height="3" rx="1.5" fill="url(#rule)"><animate attributeName="width" from="0" to="110" begin="1.3s" dur=".5s" fill="freeze"/></rect>')

# subtitle
t, sw = typed(X, 256, [("Undergraduate researcher", CY), (" · ", DIM), ("Machine translation for low-resource languages", CY)], 20, 1.7, 1.4, "s1")
s.append(t)
s.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="3.1s" fill="freeze"/><rect class="blink" x="{X + sw + 8:.0f}" y="239" width="10" height="21" fill="{BL}"/></g>')
s.append(f'<text class="in" style="animation-delay:2.4s" x="{X}" y="290" font-family="{SANS}" font-size="17" fill="{DIM}">AI Engineering, University of Alicante · Transducens research group</text>')

# status bar
s.append(f'<rect y="{H - 46}" width="{W}" height="46" fill="#0a1322"/><rect y="{H - 46}" width="{W}" height="1" fill="{BL}" opacity=".3"/>')
status = "NMT  ·  KNOWLEDGE DISTILLATION  ·  LOW-RESOURCE LANGUAGES  ·  EFFICIENT INFERENCE"
s.append(f'<text class="in" style="animation-delay:3s" x="{X}" y="{H - 18}" font-size="13" fill="{BL}" letter-spacing="1.5">{status}</text>')
s.append("</g>")
s.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="11.5" fill="none" stroke="{BL}" stroke-opacity=".45"/>')
s.append("</svg>")
open(os.path.join(OUT, "banner.svg"), "w").write("\n".join(s))

# ---------------------------------------------------------------- button
TOPICS = ["NEURAL MACHINE TRANSLATION", "KNOWLEDGE DISTILLATION", "LOW-RESOURCE LANGUAGES",
          "EFFICIENT INFERENCE", "PYTHON", "RUST", "C++"]
BW, BH = 720, 200
tick = "".join(f"{k}  ·  " for k in TOPICS)
tsz = 18
tlen = len(tick) * tsz * CW
b = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BW} {BH}" width="{BW}" height="{BH}" font-family="{MONO}">']
b.append(f"""<style>
.shine{{animation:shine 4s ease-in-out infinite}}
@keyframes shine{{0%{{transform:translateX(-200px)}}60%,100%{{transform:translateX({BW + 100}px)}}}}
.tick{{animation:tick {len(TOPICS) * 5:.0f}s linear infinite}}
@keyframes tick{{from{{transform:translateX(-{tlen:.1f}px)}}to{{transform:translateX(0)}}}}
</style>
<defs>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{BL}" stop-opacity="0"/><stop offset=".5" stop-color="{CY}" stop-opacity=".14"/><stop offset="1" stop-color="{BL}" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".1" stop-color="{BG}" stop-opacity="0"/><stop offset=".9" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<clipPath id="in"><rect x="10" y="10" width="{BW - 20}" height="{BH - 20}" rx="10"/></clipPath>
<clipPath id="band"><rect x="11" y="122" width="{BW - 22}" height="66"/></clipPath>
</defs>""")
b.append(f'<rect x="10" y="10" width="{BW - 20}" height="{BH - 20}" rx="10" fill="{BG}" stroke="{BL}" stroke-width="2"/>')
b.append(f'<g clip-path="url(#in)"><rect class="shine" x="0" y="0" width="160" height="{BH}" fill="url(#sh)" transform="skewX(-20)"/></g>')
b.append(f'<text x="{BW / 2}" y="68" font-family="{SANS}" font-size="30" font-weight="700" fill="#ffffff" text-anchor="middle">View full profile  →</text>')
b.append(f'<text x="{BW / 2}" y="98" font-size="14" fill="{DIM}" text-anchor="middle">the-chalante.github.io/the-chalante</text>')
b.append(f'<rect x="11" y="122" width="{BW - 22}" height="1" fill="{BL}" opacity=".35"/>')
b.append(f'<g clip-path="url(#in)"><rect x="11" y="123" width="{BW - 22}" height="66" fill="#0a1322"/></g>')
b.append('<g clip-path="url(#band)"><g class="tick">')
for k in range(3):
    b.append(f'<text x="{k * tlen:.1f}" y="162" font-size="{tsz}" font-weight="bold" fill="{BL}" textLength="{tlen:.1f}" lengthAdjust="spacingAndGlyphs">{esc(tick)}</text>')
b.append(f'</g><rect x="11" y="122" width="{BW - 22}" height="66" fill="url(#fade)"/></g>')
b.append("</svg>")
open(os.path.join(OUT, "enter-button.svg"), "w").write("\n".join(b))
print("ok")
