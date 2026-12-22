# AvsarTrade daily market post — run instructions

Two posts every NSE trading day (Asia/Kolkata time):
- **open** (~8:45 AM): "Today's Market Preview". Rows = previous session's close for NIFTY 50 and SENSEX; `ref_date` = that session's date. News box tag "NEWS TO WATCH": the single most market-relevant Indian item for today (policy, results, global cues, GIFT Nifty, FII flows).
- **close** (~3:50 PM): "Today's Market Wrap". Rows = today's close for NIFTY 50, SENSEX, BANK NIFTY; `ref_date` = today. Tag "WHAT MOVED TODAY": the main driver of the session.

Saturday, Sunday, or an NSE trading holiday (check with one web search if unsure) → post nothing, report "market holiday", stop.

## Steps
1. **Figures.** WebSearch (use mode "extended" if results look stale). Take closing value and % change from at least two reputable sources (NSE/BSE, Business Standard, Economic Times, Moneycontrol, Mint, Financial Express) and make sure they agree. Never estimate or invent a number. If you can't confirm the figures, don't post — report why.
2. **content.json** — fields documented at the top of `render.py`. `date` like `22 DEC 2026`. Headline ≤ 26 characters, body ≤ 150 characters, 2 source names. Facts in the news box must come from what you found.
3. **Render.** `pip install playwright --break-system-packages && playwright install chromium` if missing, then `python3 render.py content.json posts/YYYY-MM-DD-<open|close>.jpg`. Open the JPG with Read and check nothing overflows or overlaps; shorten text and re-render if it does.
4. **Host.** `git add posts && git commit -m "<date> <mode> post" && git push`. Wait ~10 s, then check `https://raw.githubusercontent.com/efrank0407-ship-it/avsartrade-posts/main/posts/<file>` returns 200 (curl). This is the image URL for both platforms.
5. **Caption** (plain text, ≤ 1000 chars):
   ```
   📊 Today's Market Preview | 22 Dec 2026        (or 🔔 Today's Market Wrap)
   NIFTY 50: 25,728.55 (+0.27%)
   SENSEX: 83,654.40 (+0.08%)
   (BANK NIFTY line on close)

   <headline>: <1–2 lines of context>

   Educational only. Not investment advice.
   #AvsarTrade #Nifty50 #Sensex #StockMarketIndia #MarketUpdate   (+ #BankNifty on close)
   ```
6. **Instagram** — Zapier `instagram_for_business_publish_photo_s` (execute_zapier_write_action) with `connection_id` = `02424ea4-0005-8086-9642-3108c0c655b7` (tavsar088@gmail.com — NOT the default Aurex connection), `instagramPageId` = `17841414427041765` (Avsar Trade), `media` = [image URL], `caption`.
7. **Telegram** — Zapier `telegram_send_photo`, `chat_id` = `@avsartrade`, `photo` = image URL, same caption, `format` = `plaintext`.
8. **Report** the figures used, sources, and both post results. If a platform fails, still post the other, then send the JPG + caption to the user with SendUserFile and say what failed. Never post the same mode twice on one day: before starting, check `posts/log.txt` for a line `YYYY-MM-DD <mode>`; after both platforms succeed, append that line (plus the Instagram/Telegram ids) to `posts/log.txt`, commit and push.
