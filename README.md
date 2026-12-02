# Tickr

A dark, terminal-style stock desk in a single HTML file: live quotes, a portfolio
with gain/loss, technical signals with per-stock backtests, price alerts, news,
and (in the Claude-hosted version) a shared ideas board for friends.

> **Not financial advice.** Signals are mechanical technical readings that describe
> a price series; they don't predict it. Quotes can be delayed, may be wrong, and
> thinly traded or OTC tickers may return no data. Confirm prices with your broker.

## What works where

| Feature | Standalone (`server.py`) | Static host (e.g. GitHub Pages) | Claude-hosted artifact |
|---|---|---|---|
| Live quotes + 1-year history | ✅ via local server | ❌ browsers block the data source (CORS) | ✅ in the Claude desktop app |
| Manual prices | ✅ | ✅ | ✅ |
| Portfolio, gain/loss, risk check, CSV import/export | ✅ | ✅ | ✅ |
| Signals, backtests, charts (needs quote history) | ✅ | ❌ | ✅ |
| News headlines | ✅ | ❌ | ✅ |
| Alerts (in-page log) | ✅ | ❌ | ✅ + desktop notifications |
| Cross-device sync, friends' Ideas board, shared prices | ❌ | ❌ | ✅ |

Your data stays in your browser's `localStorage` when running standalone.

## Run it (standalone)

Requires Python 3 (standard library only, no installs):

```bash
python3 server.py
# open http://localhost:8765
```

`server.py` listens on `127.0.0.1` only and relays two fixed kinds of requests to
Yahoo Finance's public chart/search endpoints. No API key, nothing stored.

## Add your holdings

Portfolio tab → add a ticker and share count (average cost is optional; gain/loss
stays blank until you set it), or **Import CSV** with columns like
`ticker,shares,avg_cost`.

## Notes and limits

- Data comes from Yahoo Finance's **unofficial** public endpoints. They can change,
  rate-limit, or be restricted by Yahoo's terms. Use for personal purposes and check
  the terms before anything beyond that.
- Backtests use about a year of history, so each signal has only a handful of
  events. Treat them as context, not proof.
- Market-hours indicator covers regular US hours (9:30–16:00 ET) and does not track holidays.

## Project layout

```
index.html   the whole app (HTML + CSS + JS, Chart.js loaded from cdnjs)
server.py    optional local server for live quotes
```

## License

MIT, see `LICENSE`. Replace `<YOUR NAME>` with your name before publishing.
