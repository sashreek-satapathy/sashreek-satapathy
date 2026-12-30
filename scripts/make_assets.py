"""Draw the profile graphics (light and dark SVG) from the data in the project repos.

Usage: python make_assets.py <dir holding the cloned repos> <unzipped FADE-RIPE results dir> <out dir>

fade-ripe   Bloch vector of |0> under the optimized pulse (bloch_vectors_0)
cvar        R_tail against phase variance, two-level sweep, alpha = 0.05, one run per
            setting (the three replication seeds at 12.7 ns are left out; see the paper)
burst       simulated against CERN-measured upset rates (results section 10)
ionosphere  first five greedy picks over India, benchmark seed 0, no receivers removed
"""
import csv, math, sys
from pathlib import Path
import numpy as np

repos, res, out = map(Path, sys.argv[1:4]); out.mkdir(parents=True, exist_ok=True)
T = {
 "dark":  dict(bg="#0d1117", bd="#30363d", ink="#f0f6fc", mut="#9198a1", grid="#2a313c", dot="#3d4653", a="#338ced", b="#e76624"),
 "light": dict(bg="#ffffff", bd="#d1d9e0", ink="#1f2328", mut="#59636e", grid="#e4e8ec", dot="#c3cbd4", a="#257de0", b="#f47230"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
npz = lambda n: np.load(res / "raw" / f"{n}_paper_final_v3.npz")
path = lambda P: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in P)

def svg(w, h, c, body, title, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
      f'<title>{title}</title><style>text{{font-family:{FONT};fill:{c["mut"]};font-size:17px}}.k{{fill:{c["ink"]};font-weight:600}}{css}</style>'
      f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="14" fill="{c["bg"]}" stroke="{c["bd"]}" stroke-width="1.5"/>{body}</svg>')

def banner(c):
    d = npz("pulse_data"); t = d["time"]; W, H = 1200, 340
    x0, x1, mid, s = 40, 1160, 248, 58 / 0.0777
    curve = lambda u: path([(x0 + (x1-x0)*a/t[-1], mid - s*b) for a, b in zip(t, u)])
    I, Q = curve(d["uI_filtered"]), curve(d["uQ_filtered"])
    css = ("@keyframes d{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}.p{stroke-dasharray:1;animation:d 5s ease-in-out both}"
           ".q{animation-delay:.5s}.s{font-size:23px}@media(prefers-reduced-motion:reduce){.p{animation:none}}")
    b = (f'<text class="k" x="40" y="78" style="font-size:52px;font-weight:700;letter-spacing:-1px">Sashreek Satapathy</text>'
         f'<text class="s" x="42" y="118">Quantum optimal control, built for the worst case</text>'
         f'<line x1="{x0}" x2="{x1}" y1="{mid}" y2="{mid}" stroke="{c["grid"]}" stroke-width="1.5"/>'
         f'<path d="{Q}" fill="none" stroke="{c["b"]}" stroke-opacity=".28" stroke-width="2"/><path d="{I}" fill="none" stroke="{c["a"]}" stroke-opacity=".28" stroke-width="2"/>'
         f'<path class="p q" pathLength="1" d="{Q}" fill="none" stroke="{c["b"]}" stroke-width="2.5" stroke-linejoin="round"/>'
         f'<path class="p" pathLength="1" d="{I}" fill="none" stroke="{c["a"]}" stroke-width="3" stroke-linejoin="round"/>'
         f'<g transform="translate(1160 62)" text-anchor="end"><text y="0">A real 180 ns gate pulse from FADE-RIPE</text></g>'
         f'<line x1="968" x2="990" y1="90" y2="90" stroke="{c["a"]}" stroke-width="3"/><text x="998" y="96">I drive</text>'
         f'<line x1="1072" x2="1094" y1="90" y2="90" stroke="{c["b"]}" stroke-width="3"/><text x="1102" y="96">Q drive</text>')
    return svg(W, H, c, b, "Sashreek Satapathy. Quantum optimal control, built for the worst case.", css)

W, H = 600, 340
head = lambda c, t: f'<text class="k" x="28" y="42" style="font-size:20px">{t}</text>'

def fade(c):
    d = npz("bloch_vectors_0"); X, Y, Z = d["x"], d["y"], d["z"]; R, cx, cy = 108, 300, 196
    az, el = math.radians(35), math.radians(18)
    def pr(x, y, z):
        u = -math.sin(az)*x + math.cos(az)*y; w = math.cos(az)*x + math.sin(az)*y
        return cx + R*u, cy - R*(math.cos(el)*z - math.sin(el)*w)
    th = np.linspace(0, 2*math.pi, 90)
    ring = lambda f: f'<path d="{path([pr(*f(a)) for a in th])}" fill="none" stroke="{c["grid"]}" stroke-width="1.5"/>'
    P = [pr(*v) for v in zip(X, Y, Z)]; (sx, sy), (ex, ey) = P[0], P[-1]
    n, so = pr(0,0,1), pr(0,0,-1)
    dot = lambda x, y, f: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{f}" stroke="{c["bg"]}" stroke-width="2"/>'
    b = (head(c, "Path of the qubit under the optimized pulse")
      + f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{c["grid"]}" fill-opacity=".28" stroke="{c["dot"]}" stroke-width="1.5"/>'
      + ring(lambda a: (math.cos(a), math.sin(a), 0)) + ring(lambda a: (math.cos(a), 0, math.sin(a))) + ring(lambda a: (0, math.cos(a), math.sin(a)))
      + f'<path d="{path(P)}" fill="none" stroke="{c["a"]}" stroke-width="2.5" stroke-linejoin="round"/>'
      + dot(sx, sy, c["ink"]) + dot(ex, ey, c["b"])
      + f'<text x="{n[0]+14:.0f}" y="{n[1]-14:.0f}">|0⟩</text><text x="{so[0]+14:.0f}" y="{so[1]+28:.0f}">|1⟩</text>'
      + f'<circle cx="36" cy="284" r="6" fill="{c["ink"]}"/><text x="50" y="290">Start</text>'
      + f'<circle cx="36" cy="310" r="6" fill="{c["b"]}"/><text x="50" y="316">After 180 ns</text>')
    return svg(W, H, c, b, "Bloch sphere path of a qubit starting in state 0 under the FADE-RIPE pulse")

def cvar(c):
    rows, seen = [], set()
    for r in csv.DictReader(open(repos/"CVaRControl/figures/all_results.csv")):
        key = (r["Tg"], round(float(r["sigma_phi_sq"]), 5))
        if r["kind"] == "sigma_2level" and float(r["alpha"]) == .05 and key not in seen:
            seen.add(key); rows.append([float(r[k]) for k in ("sigma_phi_sq", "R", "R_lo", "R_hi")])
    L, Rr, top, bot = 78, 570, 84, 272
    lx = lambda v: L + (Rr-L)*(math.log10(v)+3)/(math.log10(3)+3)
    y = lambda v: bot - (bot-top)*(v+.02)/.38
    b = head(c, "How much tail optimization cuts the worst 5% of errors")
    b += f'<rect x="{L}" y="{top}" width="{lx(.05)-L:.1f}" height="{bot-top}" fill="{c["a"]}" fill-opacity=".10"/>'
    for v in (0, .1, .2, .3): b += f'<line x1="{L}" x2="{Rr}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{c["grid"]}"/><text x="{L-10}" y="{y(v)+6:.1f}" text-anchor="end">{int(v*100)}%</text>'
    for v in (.001, .01, .1, 1): b += f'<text x="{lx(v):.1f}" y="{bot+24}" text-anchor="middle">{v:g}</text>'
    for s, r, lo, hi in rows:
        X = lx(s); b += f'<line x1="{X:.1f}" x2="{X:.1f}" y1="{y(lo):.1f}" y2="{y(hi):.1f}" stroke="{c["b"]}" stroke-width="2"/><circle cx="{X:.1f}" cy="{y(r):.1f}" r="6" fill="{c["b"]}" stroke="{c["bg"]}" stroke-width="2"/>'
    b += f'<text class="k" x="{L+14}" y="{top+30}">Both methods pick</text><text class="k" x="{L+14}" y="{top+52}">the same pulse</text>'
    b += f'<text x="{(L+Rr)/2}" y="{bot+52}" text-anchor="middle">Accumulated phase variance (noise strength)</text>'
    return svg(W, H, c, b, "Gain from tail-risk optimization is near zero below a phase variance of 0.05 and rises beyond it")

def burst(c):
    D = [("Run 1, side",3690,3000),("Run 1, top",3750,3150),("Run 2, side",4000,4300),("Run 2, top",3970,3850),("Run 3, behind lead",1920,2600),("Run 3, top",3390,4100)]
    L, Rr = 190, 566; x = lambda v: L + (Rr-L)*v/5000
    b = head(c, "Memory upsets per hour: our simulation against CERN")
    b += (f'<circle cx="36" cy="70" r="6" fill="{c["a"]}"/><text x="50" y="76">Simulated</text><circle cx="156" cy="70" r="6" fill="{c["b"]}"/><text x="170" y="76">Measured at CERN</text>')
    for v in range(0, 5001, 1000): b += f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="94" y2="294" stroke="{c["grid"]}"/><text x="{x(v):.1f}" y="318" text-anchor="middle">{v:,}</text>'
    for i, (n, o, m) in enumerate(D):
        Y = 112 + i*33
        b += (f'<text x="{L-14}" y="{Y+6}" text-anchor="end">{n}</text><line x1="{x(o):.1f}" x2="{x(m):.1f}" y1="{Y}" y2="{Y}" stroke="{c["dot"]}" stroke-width="3"/>'
              + "".join(f'<circle cx="{x(v):.1f}" cy="{Y}" r="7" fill="{k}" stroke="{c["bg"]}" stroke-width="2"/>' for v, k in ((m, c["b"]), (o, c["a"]))))
    return svg(W, H, c, b, "Simulated and measured memory upset rates agree within 26 percent at six chip positions")

def iono(c):
    base = repos/"ionosphere-blindspot"
    land = [(int(r["lat"]), int(r["lon"])) for r in csv.DictReader(open(base/"data/candidate_cells.csv")) if r["region"] == "India" and r["candidate"] == "True"]
    picks = [(int(r["lat"]), int(r["lon"])) for r in csv.DictReader(open(base/"docs/benchmark/selected_sites.csv"))
             if r["case"].startswith("India") and r["policy"] == "greedy_variance" and float(r["removal"]) == 0 and r["k"] == "5" and r["seed"] == "0"]
    s = 7.6; X = lambda lo: 290 + (lo-65)*s; Y = lambda la: 326 - la*s
    b = "".join(f'<circle cx="{X(o):.1f}" cy="{Y(a):.1f}" r="2.5" fill="{c["dot"]}"/>' for a, o in land)
    for a, o in picks:
        ry = 536/111.2*s; rx = ry/math.cos(math.radians(a))
        b += f'<ellipse cx="{X(o):.1f}" cy="{Y(a):.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{c["a"]}" fill-opacity=".14" stroke="{c["a"]}" stroke-width="1.5"/>'
    for a, o in picks: b += f'<circle cx="{X(o):.1f}" cy="{Y(a):.1f}" r="6.5" fill="{c["b"]}" stroke="{c["bg"]}" stroke-width="2"/>'
    clip = f'<clipPath id="k"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="13"/></clipPath>'
    b = clip + f'<g clip-path="url(#k)">{b}</g>'
    b += (f'<text class="k" x="28" y="42" style="font-size:20px">Where should new</text><text class="k" x="28" y="68" style="font-size:20px">receivers go near India?</text>'
          f'<circle cx="36" cy="112" r="6.5" fill="{c["b"]}"/><text x="52" y="118">Suggested site</text>'
          f'<circle cx="36" cy="142" r="8" fill="{c["a"]}" fill-opacity=".14" stroke="{c["a"]}" stroke-width="1.5"/><text x="52" y="148">Area it would see</text>'
          f'<circle cx="36" cy="172" r="2.5" fill="{c["dot"]}"/><text x="52" y="178">Land</text>')
    return svg(W, H, c, b, "Dot map of South Asia with five suggested receiver sites and the area each would cover")

for mode, c in T.items():
    for name, f in dict(banner=banner, **{"fade-ripe": fade}, cvar=cvar, burst=burst, ionosphere=iono).items():
        (out/f"{name}-{mode}.svg").write_text(f(c), encoding="utf-8")
