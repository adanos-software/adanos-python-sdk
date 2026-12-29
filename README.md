# adanos

[![PyPI version](https://img.shields.io/pypi/v/adanos.svg)](https://pypi.org/project/adanos/)

`adanos` is the public Python SDK for the [Adanos Market Sentiment API](https://adanos.com/docs).

This SDK supports API `1.60.1`.

It gives you typed access to:
- Reddit stock sentiment
- News sentiment and source-filtered rankings
- X/Twitter stock sentiment
- Polymarket stock activity and market attention
- Reddit crypto sentiment
- Direct finance text sentiment analysis

Links:
- Source: https://github.com/adanos-software/adanos-python-sdk
- PyPI: https://pypi.org/project/adanos/
- API docs: https://adanos.com/docs
- Homepage: https://adanos.com

Package and import:
- PyPI package: `adanos`
- Python import: `adanos`

## Install

```bash
python3 -m pip install adanos
```

## Quick Start

```python
from adanos import AdanosClient

client = AdanosClient(api_key="sk_live_...")

trending = client.reddit.trending(limit=10)
tsla = client.reddit.stock("TSLA")
explanation = client.reddit.explain("TSLA")
direct = client.sentiment.analyze("TSLA looks like a short squeeze setup")

print(trending[0].ticker)
print(tsla.buzz_score)
print(explanation.explanation)
print(direct["sentiment_label"])
```

## Reddit subreddit history

Each result represents one asset in one subreddit on one UTC day. Pass up to 25 comma-separated subreddit names. Use `limit` and `offset` to page through rows ordered by date, subreddit and asset. History before the first available UTC day returns HTTP 422.

```python
stocks = client.reddit.trending_subreddit_tickers(
    from_="2026-12-05", to="2026-12-05", subreddits="wallstreetbets", limit=10,
)
tokens = client.crypto.trending_subreddit_tokens(
    from_="2026-12-05", to="2026-12-05", subreddits="cryptocurrency", limit=10,
)
# Both calls also have _async variants.
```

## API 1.60.1 compatibility

X, News and Polymarket now use the same ticker for a company. A listing such as `GOOG` can return `GOOGL`. Use the response's `ticker` for later requests. Search also finds former symbols such as `BK` for `BNY` and lists the current holder first. News and Polymarket stock details also include `type` (`stock` or `etf`).

- Use `BRK` for Berkshire on these three services. Share classes such as `BRK.B` return HTTP 422. Reddit Stocks still accepts share classes.
- Listings work with or without a [country suffix](https://adanos.com/ticker-database/country-suffixes/), for example `SAP.DE`. Unknown or ambiguous symbols return 404 on detail and mentions. A temporary lookup failure returns 503.
- Compare allows ten distinct spellings, ignoring case. `GOOG` and `goog` count once. `GOOG` and `GOOGL` count twice and share one result. Match rows by ticker.
- Send `TSLA` or `BTC` without a `$`. The SDK passes symbols through. A `$` anywhere in a ticker or token path returns 422. Compare gives that entry a zero-activity row. Search still ignores `$`.

If you stored X tickers before API 1.60, search by company name to refresh them. For example, Airbus now uses `AIR.PA`. Refresh saved X history after the recount. Market Buzz now estimates the rest of the current UTC day from comparable weekdays or weekend days.

Check `buzz_score` for `None` before doing arithmetic. A score of zero is a value. Comparison rows can omit `trend_history`. Crypto comparisons also accept older token detail rows and return the original dictionary for that format.

## API 1.57.0 behavior

API 1.57.0 reports Buzz independently of sentiment. Compare Buzz within the same API version. Stored daily values can still use the earlier formula. Trending without qualifying rows returns an empty list. A null sentiment score or share means the API has no rating for that result. News can also return null scores and labels for individual mentions. Health counters can be null. X exposes `unique_authors` on trending, detail and compare. On Reddit Crypto `/market-sentiment`, read `active_symbols` for the number of active symbols. The deprecated `active_tickers` alias stays in the response with the same value.

Search accepts 1 to 100 characters and matches single characters against exact symbols only. The maximum pagination offset is 2,147,483,647. Raw mentions return HTTP 404 for unsupported Reddit or X assets. For temporary lookup failures, handle HTTP 503. The generated detailed response exposes the HTTP status code.

## What You Can Do

- Rank trending stocks across Reddit, News, X, and Polymarket
- Pull service-level market sentiment snapshots across every public namespace
- Pull detailed ticker reports for a fixed lookback window
- Search and compare tickers across datasets
- Generate AI-written explanations for Reddit, X and News stock trends
- Track Reddit crypto tokens via the same client
- Use sync or async methods without changing the namespace structure

## Namespaces

- `client.reddit.*` for Reddit Stocks
- `client.news.*` for News Stocks
- `client.x.*` for X/Twitter Stocks
- `client.polymarket.*` for Polymarket Stocks
- `client.crypto.*` for Reddit Crypto
- `client.reddit_crypto.*` is an alias for `client.crypto.*`
- `client.sentiment.*` for direct finance text sentiment
- `client.health()` for root API health aggregated across services

## Examples

### Reddit Stocks

```python
from adanos import AdanosClient

client = AdanosClient(api_key="sk_live_...")

root_health = client.health()
trending = client.reddit.trending(limit=10)
sectors = client.reddit.trending_sectors(limit=10)
countries = client.reddit.trending_countries(limit=10)
tsla = client.reddit.stock("TSLA")
explanation = client.reddit.explain("TSLA")
results = client.reddit.search("Tesla", limit=10)
comparison = client.reddit.compare(["TSLA", "AAPL", "MSFT"])
market = client.reddit.market_sentiment()
```

### News

```python
from adanos import AdanosClient

client = AdanosClient(api_key="sk_live_...")

news_trending = client.news.trending(source="reuters")
sectors = client.news.trending_sectors(source="reuters")
countries = client.news.trending_countries(source="reuters")
nvda = client.news.stock("NVDA")
explanation = client.news.explain("NVDA")
results = client.news.search("Nvidia", limit=10)
comparison = client.news.compare(["NVDA", "AAPL"])
market = client.news.market_sentiment()
stats = client.news.stats()
health = client.news.health()
```

News ticker arguments identify one company. Exchange suffixes such as `ABX.DE` are supported. The API rejects share classes and malformed tickers.

### X/Twitter

```python
from adanos import AdanosClient

client = AdanosClient(api_key="sk_live_...")

x_trending = client.x.trending(limit=20)
sectors = client.x.trending_sectors(limit=10)
countries = client.x.trending_countries(limit=10)
nvda = client.x.stock("NVDA")
explanation = client.x.explain("NVDA")
results = client.x.search("Nvidia", limit=10)
comparison = client.x.compare(["NVDA", "AMD"])
market = client.x.market_sentiment()
stats = client.x.stats()
health = client.x.health()
```

### Polymarket

```python
from adanos import AdanosClient

client = AdanosClient(api_key="sk_live_...")

pm_trending = client.polymarket.trending(limit=20, type="stock")
sectors = client.polymarket.trending_sectors(limit=10)
countries = client.polymarket.trending_countries(limit=10)
aapl = client.polymarket.stock("AAPL")
results = client.polymarket.search("Apple", limit=10)
comparison = client.polymarket.compare(["AAPL", "TSLA"])
market = client.polymarket.market_sentiment()
stats = client.polymarket.stats()
health = client.polymarket.health()
```

Polymarket history starts on `2025-10-11`. Earlier requested windows return an availability error.

Polymarket keeps separate keys for ETFs. A `null` comparison score means the score is unavailable. Raw `strike_price` is `null` for company-value or reported-figure thresholds, such as market capitalization or capex.

Polymarket semantics:
- `buzz_score` is activity-first and optimized for current market attention
- `total_liquidity` is a windowed signal over the selected period
- `current_market_count` is the live-only active-market breadth; `market_count` remains the selected-window breadth
- `unique_traders` can be `None` when retained wallet-level trades do not fully cover the requested window
- `pulse` on `stock()` provides a compact current interpretation; use its evidence and warnings as data-quality context
- `top_mentions` on `stock()` are representative sentiment evidence, with directional markets prioritized

Across platforms, each `trend_history` value represents its own UTC calendar day. The final value for a live window describes the current partial UTC day and is not expected to equal the top-level period `buzz_score`.

### Reddit Crypto

```python
from adanos import AdanosClient

client = AdanosClient(api_key="sk_live_...")

trending = client.crypto.trending(limit=20)
btc = client.crypto.token("BTC")
mentions = client.crypto.mentions("BTC", from_="2026-05-01", to="2026-05-07", limit=10, offset=10)
results = client.crypto.search("bitcoin", limit=10)
comparison = client.crypto.compare(["BTC", "ETH"])
market = client.crypto.market_sentiment()
stats = client.crypto.stats()
health = client.crypto.health()
```

Reddit crypto `total_upvotes` and mention `upvotes` are signed Reddit scores and can be negative. Raw mention `created_utc` UTC timestamps parse into timezone-aware `datetime` values.

## Available Methods

### `client.*`

| Method | Description |
|--------|-------------|
| `health()` | Root API health aggregated across services |

### `client.reddit.*`

| Method | Description |
|--------|-------------|
| `trending(from_, to, days, limit, offset, type)` | Trending stocks by buzz score |
| `trending_sectors(from_, to, days, limit, offset)` | Trending sectors |
| `trending_countries(from_, to, days, limit, offset)` | Trending countries |
| `stock(ticker, from_, to, days)` | Detailed sentiment for a ticker |
| `mentions(ticker, from_, to, days, limit, offset, include_inherited)` | Raw Reddit mention rows |
| `explain(ticker)` | AI-generated trend explanation |
| `search(query, limit)` | Search stocks by name or ticker with an API-managed recent summary block |
| `compare(tickers, from_, to, days)` | Compare up to 10 distinct ticker spellings |
| `market_sentiment(from_, to, days)` | Service-level Reddit market sentiment snapshot |
| `stats()` | Dataset statistics |
| `health()` | Public service health |

Period options: use `from_` and `to` as `YYYY-MM-DD` inclusive UTC dates for reproducible windows. The SDK serializes `from_` as query parameter `from`. `days` remains available as a legacy v1-compatible shorthand. The API returns `422` if `from`, `to`, and `days` are all sent together. Responses keep `period_days`; retain requested dates client-side if you need them later. Search endpoints are the exception: they accept only `limit` and use the API-managed recent summary window.

### `client.news.*`

| Method | Description |
|--------|-------------|
| `trending(from_, to, days, limit, offset, type, source)` | Trending stocks from news |
| `trending_sectors(from_, to, days, limit, offset, source)` | Trending sectors from news |
| `trending_countries(from_, to, days, limit, offset, source)` | Trending countries from news |
| `stock(ticker, from_, to, days)` | Detailed news sentiment for a ticker |
| `mentions(ticker, from_, to, days, limit, offset)` | Raw news mention rows |
| `explain(ticker)` | AI-generated explanation from news context |
| `search(query, limit)` | Search stocks in the news dataset with an API-managed recent summary block |
| `compare(tickers, from_, to, days)` | Compare up to 10 distinct ticker spellings in news |
| `market_sentiment(from_, to, days)` | Service-level News market sentiment snapshot |
| `stats()` | News dataset statistics |
| `health()` | Public news service health |

### `client.x.*`

| Method | Description |
|--------|-------------|
| `trending(from_, to, days, limit, offset, type)` | Trending stocks on X/Twitter |
| `trending_sectors(from_, to, days, limit, offset)` | Trending sectors |
| `trending_countries(from_, to, days, limit, offset)` | Trending countries |
| `stock(ticker, from_, to, days)` | Detailed X/Twitter sentiment |
| `mentions(ticker, from_, to, days, limit, offset)` | Raw X/Twitter mention rows |
| `explain(ticker)` | AI-generated explanation from X/Twitter context |
| `search(query, limit)` | Search stocks with an API-managed recent summary block |
| `compare(tickers, from_, to, days)` | Compare stocks |
| `market_sentiment(from_, to, days)` | Service-level X/Twitter market sentiment snapshot |
| `stats()` | Dataset statistics |
| `health()` | Public service health |

### `client.polymarket.*`

| Method | Description |
|--------|-------------|
| `trending(from_, to, days, limit, offset, type)` | Trending stocks on Polymarket with activity-first buzz and windowed liquidity |
| `trending_sectors(from_, to, days, limit, offset)` | Trending sectors |
| `trending_countries(from_, to, days, limit, offset)` | Trending countries |
| `stock(ticker, from_, to, days)` | Detailed Polymarket activity, sentiment, and relevance-sorted market questions |
| `mentions(ticker, from_, to, days, limit, offset)` | Raw Polymarket market snapshots |
| `search(query, limit)` | Search stocks with an API-managed recent summary block |
| `compare(tickers, from_, to, days)` | Compare stocks with windowed Polymarket activity signals |
| `market_sentiment(from_, to, days)` | Service-level Polymarket market sentiment snapshot |
| `stats()` | Dataset statistics |
| `health()` | Public service health |

### `client.crypto.*`

| Method | Description |
|--------|-------------|
| `trending(from_, to, days, limit, offset)` | Trending Reddit crypto tokens |
| `token(symbol, from_, to, days)` | Detailed token sentiment and buzz |
| `mentions(symbol, from_, to, days, limit, offset, include_inherited)` | Raw Reddit crypto mention rows |
| `search(query, limit)` | Search tokens by symbol or name with an API-managed recent summary block |
| `compare(symbols, from_, to, days)` | Compare multiple tokens |
| `market_sentiment(from_, to, days)` | Service-level Reddit Crypto market sentiment snapshot |
| `stats()` | Dataset statistics |
| `health()` | Public service health |

### `client.sentiment.*`

| Method | Description |
|--------|-------------|
| `analyze(text, target=None)` / `analyze_async(text, target=None)` | Analyze one finance or trading text, optionally for a target company. Requires a Professional account. |

`target` is keyword-only and accepts up to 100 characters. Omitting it or passing `None` sends text-only analysis. The API validates the target.

```python
result = client.sentiment.analyze("Tesla gained while Ford fell", target="Tesla")
```

Sentiment responses are JSON dictionaries. `components.model_score` can be absent or `None`. Legacy component fields remain in responses but are deprecated.

## Async Usage

Every namespace method also has an `_async` variant.

```python
import asyncio

from adanos import AdanosClient


async def main() -> None:
    async with AdanosClient(api_key="sk_live_...") as client:
        trending = await client.reddit.trending_async(limit=10)
        tsla = await client.reddit.stock_async("TSLA")
        explanation = await client.news.explain_async("NVDA")
        print(trending[0].ticker)
        print(tsla.trend)
        print(explanation.explanation)


asyncio.run(main())
```

## Authentication and Configuration

Create an account at https://adanos.com/register. The account page https://adanos.com/account creates the API key and shows it once.

```python
from adanos import AdanosClient

client = AdanosClient(
    api_key="sk_live_...",
    base_url="https://api.adanos.com",
    timeout=60.0,
)
```

Notes:
- `api_key` is required for protected endpoints
- `base_url` defaults to `https://api.adanos.com`. Explicit `https://api.adanos.org` and custom deployments remain supported
- `timeout` is passed through to the underlying `httpx` client
- the SDK does not auto-load local CLI profiles or env-specific config files

Context management:

```python
from adanos import AdanosClient

with AdanosClient(api_key="sk_live_...") as client:
    print(client.reddit.health())
```

## Errors and Responses

- Most SDK methods return typed models from the generated OpenAPI client
- Check for a typed error before reading the result. For example, a failed X lookup can return `ErrorResponse` and an unsupported ticker can return `UnsupportedAssetError`.

```python
from adanos import AdanosClient
from adanos._generated.models import XStockDetailResponse

with AdanosClient(api_key="sk_live_...") as client:
    result = client.x.stock("GOOG")
    if isinstance(result, XStockDetailResponse):
        print(result.ticker, result.buzz_score)
    else:
        print("Could not retrieve stock data")
```

- Undocumented statuses raise `UnexpectedStatus`
- For long-lived processes, use `with`, `async with`, `close()`, or `aclose()` to release HTTP resources

## Rate Limits

Typical platform limits:

| Tier | Monthly Requests | Burst Limit |
|------|------------------|-------------|
| Free | 250 | 100/min |
| Hobby | 250,000 | 1000/min |
| Professional/Premium | 2,500,000 | 1000/min |

See the live API docs for the current contract and plan details.

## Migration from `social-stock-sentiment`

Version `1.0.0` starts the new `adanos` package line and renames both the PyPI package and the Python import path.

Old:

```bash
python3 -m pip install social-stock-sentiment
```

```python
from stocksentiment import StockSentimentClient
```

New:

```bash
python3 -m pip install adanos
```

```python
from adanos import AdanosClient
```

The client API and namespace layout stay the same. Most upgrades only need a dependency rename and an import rewrite.

`AdanosClient` is now the primary public client name. `StockSentimentClient` remains available as a compatibility alias.

If you adopted the pre-release `adanos-python-sdk` naming locally, switch that install/import pair too:

```bash
python3 -m pip uninstall adanos-python-sdk
python3 -m pip install adanos
```

```python
from adanos import AdanosClient
```

## Development

```bash
python3 -m pip install -e ".[dev]"
python3 -m pytest tests -q
python3 -m build
```

## License

MIT
