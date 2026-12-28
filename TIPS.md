# AvsarTrade daily knowledge + motivation post ("Trader's Daily Edge"): run instructions

One post per NSE trading day, during market hours (scheduled ~11:40 AM IST), to Instagram @avsartrade and Telegram @avsartrade.
Saturday, Sunday, or an NSE trading holiday (check with one web search if unsure) → post nothing, report "market holiday", stop.

## Theme by weekday (Asia/Kolkata)
- **Mon: MINDSET** (trading psychology: patience, fear/greed, revenge trading, FOMO, handling losing streaks)
- **Tue: RISK MANAGEMENT** (position sizing, stop-losses, risk:reward, drawdowns, diversification, leverage)
- **Wed: TECHNICAL ANALYSIS** (one concept: support/resistance, moving averages, RSI, volume, candlestick patterns, trend lines)
- **Thu: MARKET BASICS** (an Indian-market concept: how F&O expiry works, circuit limits, T+1 settlement, Nifty vs Sensex, FII/DII flows, IPO basics, what SEBI does)
- **Fri: TRADER HABITS** (journaling, routines, learning, reviewing the week, avoiding overtrading)

## Rules for the content
- Educational and motivating, for Indian retail traders and investors. No buy/sell calls, no stock tips, no targets, no "guaranteed" or "sure-shot" language.
- Facts must be correct. Anything regulatory, numeric or about how Indian markets work (lot sizes, margins, expiry days, settlement cycles, SEBI rules, etc.) changes over time: verify it with a web search on the day before using it. If you can't verify it, pick a different topic.
- Never repeat a topic or quote: read `posts/tips-log.txt` first and choose something not in it. Vary it week to week.
- **Quote**: either an original one-line thought signed "AvsarTrade", or a real quote from a well-known trader or investor, but only if a web search confirms the exact wording and who said it (put the name in `quote_by`). Never invent a quote or attribute words to someone who didn't say them.
- A worked example (`example`) with simple round ₹ numbers is great when it fits (sizing, R:R, % moves). Mark it clearly as illustrative.

## Steps
1. Check `posts/tips-log.txt` for a line starting with today's date `YYYY-MM-DD`; if it's there, stop (already posted).
2. Write `tip.json` (fields documented at the top of `render_tip.py`): `date` like `29 DEC 2026`; `category` = the day's theme label (e.g. `RISK MANAGEMENT`); headline ≤ 28 chars; 3–4 points, each ≤ 80 chars; optional example ≤ 90 chars; quote ≤ 90 chars.
3. Render: `python3 render_tip.py tip.json posts/YYYY-MM-DD-tip.jpg` (install playwright + chromium only if missing). Open the JPG with Read and check that nothing overflows, overlaps the footer, or wraps badly; shorten the text and re-render if it does.
4. Host: `git add posts tip.json && git commit -m "<date> tip post" && git push`. Wait about 10 s, then check that `https://raw.githubusercontent.com/efrank0407-ship-it/avsartrade-posts/main/posts/<file>` returns 200 (curl). This is the image URL for both platforms.
5. Caption (plain text, ≤ 1000 chars):
   ```
   💡 Trader's Daily Edge | 29 Dec 2026
   <Theme emoji + label>: <headline>

   <3–4 short lines expanding the points, with ✅ or 👉 bullets>

   💬 "<quote>" — <quote_by>

   Save this for later and share it with a trader friend 🔁
   Educational only. Not investment advice.
   #AvsarTrade #TradingTips #StockMarketIndia #TradingPsychology #Nifty50 #LearnTrading <+1 theme tag>
   ```
   Theme emoji/label: 🧠 Mindset · 🛡️ Risk Management · 📈 Technical Analysis · 🏛️ Market Basics · 📓 Trader Habits.
6. **Instagram**: Zapier `execute_zapier_write_action`, selected_api `InstagramBusinessCLIAPI`, action `publish_media_v2`, `connection_id` = `02424ea4-0005-8086-9642-3108c0c655b7` (tavsar088@gmail.com, NOT the default Aurex connection), params `instagramPageId` = `17841414427041765` (Avsar Trade), `media` = [image URL], `caption`.
7. **Telegram**: Zapier selected_api `TelegramCLIAPI`, action `send_photo`, `chat_id` = `@avsartrade`, `photo` = image URL, same caption, `format` = `plaintext`.
8. If a call fails, retry once. If a platform still fails, post the other anyway, then send the JPG + caption to the user with SendUserFile and say what failed.
9. After at least one platform succeeds, append `YYYY-MM-DD <theme> | <headline> | quote: <quote_by> | ig=<id or FAILED> tg=<id or FAILED>` to `posts/tips-log.txt`, then commit and push (this also stops a rerun from double-posting).
10. Report: the topic, the quote (and the source that verified it, if it's a real quote), any facts checked with their sources, and both platform results.
