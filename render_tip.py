"""AvsarTrade daily knowledge + motivation post renderer (1080x1350, Instagram 4:5 + Telegram).
Usage: python3 render_tip.py tip.json out.jpg
tip.json:
{
  "date": "29 DEC 2026",
  "category": "RISK MANAGEMENT",          # short topic label (<= 22 chars)
  "headline": "The 1% Rule",              # <= 28 chars
  "points": ["Risk at most 1% of capital on any single trade.",   # 3-4 points, each <= 80 chars
             "..."],
  "example": "₹5,00,000 capital → max loss ₹5,000 per trade.",     # optional, <= 90 chars
  "quote": "Protect the downside. The upside takes care of itself."  # motivational line, <= 90 chars
  "quote_by": "AvsarTrade"                # optional attribution
}
"""
import json, sys, html, pathlib
from playwright.sync_api import sync_playwright
from render import data_uri, GREEN, GOLD

HERE = pathlib.Path(__file__).parent
e = html.escape


def build(c):
    pts = "".join(
        f'<div class="pt"><div class="n">{i+1}</div><div class="tx">{e(p)}</div></div>'
        for i, p in enumerate(c["points"]))
    ex = f'<div class="ex"><b>EXAMPLE</b>{e(c["example"])}</div>' if c.get("example") else ""
    by = f'<div class="by">— {e(c["quote_by"])}</div>' if c.get("quote_by") else ""
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#000;color:#fff;font-family:Poppins,sans-serif;overflow:hidden}}
.wrap{{padding:0 50px;display:flex;flex-direction:column;align-items:center}}
.logo{{margin-top:22px;height:150px}}
h1{{font-weight:700;font-size:64px;line-height:1;margin-top:4px;letter-spacing:-1px}}
h2{{font-weight:700;font-size:88px;line-height:1.02;color:{GREEN};letter-spacing:-2px}}
.meta{{font-weight:600;font-size:27px;letter-spacing:1px;margin-top:6px}}
.meta i{{color:{GREEN};font-style:normal;margin:0 20px}}
.card{{width:100%;margin-top:22px;border:1.5px solid rgba(25,227,107,.45);border-radius:18px;padding:26px 32px;
 background:linear-gradient(160deg,#0c1a12,#050807)}}
.tag{{display:inline-block;background:{GOLD};color:#111;font-weight:700;font-size:25px;padding:4px 18px;border-radius:8px}}
.hl{{font-weight:700;font-size:56px;line-height:1.08;margin:10px 0 8px}}
.pt{{display:flex;gap:20px;align-items:flex-start;margin-top:14px}}
.n{{flex:none;width:46px;height:46px;border-radius:50%;background:{GREEN};color:#000;font-weight:700;font-size:26px;
 display:flex;align-items:center;justify-content:center;margin-top:2px}}
.tx{{font-size:30px;line-height:1.28}}
.ex{{margin-top:18px;padding:12px 18px;border-left:5px solid {GOLD};background:rgba(245,197,66,.08);font-size:26px;line-height:1.3}}
.ex b{{color:{GOLD};margin-right:14px;font-size:22px;letter-spacing:1px}}
.q{{width:100%;margin-top:14px;text-align:center;padding:0 20px}}
.q .m{{color:{GREEN};font-size:90px;line-height:.6;font-weight:700}}
.q .t{{font-size:34px;font-weight:600;font-style:italic;line-height:1.3}}
.q .by{{font-size:22px;opacity:.8;margin-top:6px}}
.foot{{position:absolute;left:40px;right:40px;bottom:28px;border-top:3px solid {GOLD};padding-top:24px;display:flex;justify-content:space-between;font-weight:500;font-size:29px}}
.foot div{{display:flex;align-items:center;gap:14px}} .foot svg{{width:38px;height:38px}}
.disc{{text-align:center;font-size:18px;opacity:.6;margin-top:12px}}
</style></head><body><div class="wrap">
<img class="logo" src="{data_uri(HERE/'logo.png')}">
<h1>Trader’s</h1><h2>Daily Edge</h2>
<div class="meta">LEARN<i>●</i>{e(c['date'])}<i>●</i>GROW</div>
<div class="card"><div class="tag">{e(c['category'])}</div><div class="hl">{e(c['headline'])}</div>{pts}{ex}</div>
<div class="q"><div class="m">“</div><div class="t">{e(c['quote'])}</div>{by}<div class="disc">Educational only. Not investment advice.</div></div>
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
