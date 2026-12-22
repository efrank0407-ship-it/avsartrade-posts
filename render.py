"""AvsarTrade daily market post renderer (1080x1350, Instagram 4:5 + Telegram).
Usage: python3 render.py content.json out.png
content.json:
{
  "mode": "open" | "close",
  "date": "21 DEC 2026",
  "ref_date": "18 DEC 2026",            # open: previous session date; close: today
  "rows": [{"name": "NIFTY 50", "value": "25,728.55", "chg": "+0.27%"}, ...],   # 2-3 rows
  "tag": "NEWS TO WATCH",                # optional; defaults per mode
  "headline": "PSU banks in focus",
  "body": "One or two short sentences.",
  "sources": ["Business Standard", "Financial Express"],
  "hero": "optional/path/to/photo.jpg"   # optional; otherwise an auto chart banner is drawn
}
"""
import base64, json, sys, html, pathlib, random, hashlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
e = html.escape
GREEN, RED, GOLD = "#19E36B", "#FF4D4F", "#F5C542"


def data_uri(p):
    p = pathlib.Path(p)
    mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def chart_banner(c):
    """Stylised candlestick banner; trend follows the first row's change."""
    up = not c["rows"][0]["chg"].strip().startswith("-")
    seed = int(hashlib.md5((c["date"] + c["mode"]).encode()).hexdigest()[:8], 16)
    rnd = random.Random(seed)
    W, H, n = 1000, 230, 34
    price, pts, candles = 150.0, [], []
    for i in range(n):
        drift = (-2.2 if up else 2.2) + rnd.uniform(-7, 7)
        o = price; cl = o + drift
        hi = min(o, cl) - rnd.uniform(2, 9); lo = max(o, cl) + rnd.uniform(2, 9)
        x = 30 + i * (W - 60) / (n - 1)
        candles.append((x, o, cl, hi, lo)); pts.append(f"{x:.0f},{cl:.0f}"); price = cl
    ys = [v for cd in candles for v in cd[1:]]
    mn, mx = min(ys), max(ys)
    sc = lambda y: 40 + (y - mn) / (mx - mn) * (H - 70)
    body = ""
    for x, o, cl, hi, lo in candles:
        col = GREEN if cl < o else RED
        body += f'<line x1="{x:.0f}" x2="{x:.0f}" y1="{sc(hi):.0f}" y2="{sc(lo):.0f}" stroke="{col}" stroke-width="2" opacity=".8"/>'
        top, bot = sc(min(o, cl)), sc(max(o, cl))
        body += f'<rect x="{x-8:.0f}" y="{top:.0f}" width="16" height="{max(bot-top,3):.0f}" rx="2" fill="{col}"/>'
    line = " ".join(f"{x:.0f},{sc(cl):.0f}" for x, o, cl, hi, lo in candles)
    lc = GREEN if up else RED
    label = "PRE-MARKET · OPENS 9:15 AM IST" if c["mode"] == "open" else "CLOSING BELL · 3:30 PM IST"
    grid = "".join(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" stroke="rgba(255,255,255,.06)"/>' for y in range(30, H, 48))
    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="none">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0c1a12"/><stop offset="1" stop-color="#050807"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter></defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>{grid}{body}
<polyline points="{line}" fill="none" stroke="{lc}" stroke-width="6" opacity=".35" filter="url(#gl)"/>
<polyline points="{line}" fill="none" stroke="{lc}" stroke-width="2.5" opacity=".9"/>
<rect x="22" y="18" rx="8" width="{len(label)*12+30}" height="38" fill="rgba(0,0,0,.65)" stroke="{lc}" stroke-opacity=".6"/>
<text x="37" y="44" fill="#fff" font-family="Poppins" font-weight="600" font-size="19" letter-spacing="1">{label}</text>
</svg>'''


def build(c):
    mode = c["mode"]
    title2 = "Market Preview" if mode == "open" else "Market Wrap"
    ref = ("PREVIOUS CLOSE" if mode == "open" else "CLOSING") + f" &nbsp;•&nbsp; {e(c['ref_date'])}"
    tag = c.get("tag") or ("NEWS TO WATCH" if mode == "open" else "WHAT MOVED TODAY")
    rows = ""
    for i, r in enumerate(c["rows"]):
        col = RED if r["chg"].strip().startswith("-") else GREEN
        rows += (f'<div class="row{" sep" if i else ""}"><div class="nm">{e(r["name"])}</div>'
                 f'<div class="val">{e(r["value"])}</div><div class="chg" style="color:{col}">{e(r["chg"])}</div></div>')
    hero = f'<img src="{data_uri(c["hero"])}">' if c.get("hero") else chart_banner(c)
    src = " &nbsp;•&nbsp; ".join(e(s) for s in c.get("sources", []))
    bsize = c.get("body_size", 29)
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#000;color:#fff;font-family:Poppins,sans-serif;overflow:hidden}}
.wrap{{padding:0 40px;display:flex;flex-direction:column;align-items:center}}
.logo{{margin-top:22px;height:178px}}
h1{{font-weight:700;font-size:82px;line-height:1;margin-top:4px;letter-spacing:-1px}}
h2{{font-weight:700;font-size:98px;line-height:1.02;color:{GREEN};letter-spacing:-2px}}
.meta{{font-weight:600;font-size:31px;letter-spacing:1px;margin-top:6px}}
.meta i{{color:{GREEN};font-style:normal;margin:0 22px}}
.ref{{display:flex;align-items:center;width:100%;margin-top:12px;font-weight:600;font-size:25px;letter-spacing:.5px}}
.ref .ln{{flex:1;height:4px;background:{GREEN}}} .ref span{{padding:0 26px}} .ref b{{color:{GREEN}}}
.rows{{width:100%;margin-top:6px}}
.row{{display:grid;grid-template-columns:1.25fr 1.2fr .8fr;align-items:center;padding:4px 6px;font-weight:700;font-size:50px}}
.row.sep{{border-top:1.5px solid rgba(255,255,255,.45)}}
.val{{text-align:center}} .chg{{text-align:right}}
.hero{{width:1030px;height:230px;margin-top:10px;overflow:hidden;border-radius:4px}}
.hero img{{width:100%;height:100%;object-fit:cover}}
.news{{width:100%;margin-top:16px;padding:0 6px}}
.tag{{display:inline-block;background:{GOLD};color:#111;font-weight:700;font-size:27px;padding:4px 18px;border-radius:8px}}
.hl{{font-weight:700;font-size:54px;line-height:1.1;margin-top:6px}}
.bd{{font-weight:400;font-size:{bsize}px;line-height:1.22;margin-top:4px}}
.src{{font-size:19px;margin-top:8px;opacity:.9}}
.foot{{position:absolute;left:40px;right:40px;bottom:28px;border-top:3px solid {GOLD};padding-top:24px;display:flex;justify-content:space-between;font-weight:500;font-size:29px}}
.foot div{{display:flex;align-items:center;gap:14px}} .foot svg{{width:38px;height:38px}}
</style></head><body><div class="wrap">
<img class="logo" src="{data_uri(HERE/'logo.png')}">
<h1>Today’s</h1><h2>{title2}</h2>
<div class="meta">INDIA<i>●</i>{e(c['date'])}</div>
<div class="ref"><div class="ln"></div><span>{ref}</span><div class="ln"></div></div>
<div class="rows">{rows}</div>
<div class="hero">{hero}</div>
<div class="news"><div class="tag">{e(tag)}</div><div class="hl">{e(c['headline'])}</div>
<div class="bd">{e(c['body'])}</div><div class="src">Sources: {src}</div></div>
</div>
<div class="foot">
<div><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3 3 4 6.5 4 10s-1 7-4 10c-3-3-4-6.5-4-10s1-7 4-10z"/></svg>avsartrade.com</div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="#fff"/></svg>@avsartrade</div>
<div><svg viewBox="0 0 24 24" fill="#fff"><path d="M21.5 3.5 2.8 10.8c-1 .4-1 1.6.1 1.9l4.6 1.4 1.8 5.6c.3.8 1.2 1 1.8.4l2.6-2.4 4.8 3.5c.7.5 1.7.1 1.9-.8l3.2-15.6c.2-1-.8-1.8-2.1-1.3zM9.3 14l8.6-7.6-6.9 8.7-.4 3.4z"/></svg>@avsartrade</div>
</div></body></html>"""


if __name__ == "__main__":
    c = json.load(open(sys.argv[1], encoding="utf-8"))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.set_content(build(c)); pg.wait_for_timeout(300)
        out = sys.argv[2]
        if out.lower().endswith((".jpg", ".jpeg")):
            pg.screenshot(path=out, type="jpeg", quality=95)
        else:
            pg.screenshot(path=out)
        b.close()
    print("saved", sys.argv[2])
