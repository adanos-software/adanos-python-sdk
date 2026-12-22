import httpx
import pytest
import respx

from adanos import AdanosClient


@pytest.mark.asyncio
@respx.mock
async def test_subreddit_history_sync_and_async():
    base = "https://api.adanos.com"
    row = {
        "date": "2026-12-05", "subreddit": "stocks", "ticker": "AAPL", "mentions": 2,
        "explicit_mentions": 1, "inherited_mentions": 1, "unique_posts": 1,
        "sentiment_score": None, "bullish_pct": None, "bearish_pct": None, "total_upvotes": 4,
    }
    stocks = respx.get(f"{base}/reddit/stocks/v1/trending/subreddits/tickers").mock(
        return_value=httpx.Response(200, json=[row])
    )
    crypto = respx.get(f"{base}/reddit/crypto/v1/trending/subreddits/tokens").mock(
        return_value=httpx.Response(200, json=[])
    )
    with AdanosClient(api_key="test-key") as client:
        result = client.reddit.trending_subreddit_tickers(
            from_="2026-12-05", to="2026-12-05", subreddits="r/stocks,investing", limit=1, offset=0,
        )
    async with AdanosClient(api_key="test-key") as client:
        assert await client.crypto.trending_subreddit_tokens_async() == []

    assert result[0].to_dict() == row
    assert dict(stocks.calls.last.request.url.params) == {
        "from": "2026-12-05", "to": "2026-12-05", "subreddits": "r/stocks,investing", "limit": "1", "offset": "0",
    }
    assert crypto.calls.last.request.headers["X-API-Key"] == "test-key"


@respx.mock
def test_unknown_reddit_asset_keeps_structured_404():
    detail = {"error_code": "unsupported_ticker", "message": "Unsupported ticker"}
    respx.get("https://api.adanos.com/reddit/stocks/v1/stock/UNKNOWN/mentions").mock(
        return_value=httpx.Response(404, json={"detail": detail})
    )
    with AdanosClient(api_key="test-key") as client:
        assert client.reddit.mentions("UNKNOWN").to_dict() == {"detail": detail}


@pytest.mark.parametrize("service", ["reddit", "x"])
@respx.mock
def test_explain_distinguishes_unsupported_asset_from_no_explanation(service):
    base = f"https://api.adanos.com/{service}/stocks/v1/stock"
    unknown = {"error_code": "unsupported_ticker", "message": "Unsupported ticker"}
    respx.get(f"{base}/UNKNOWN/explain").mock(return_value=httpx.Response(404, json={"detail": unknown}))
    respx.get(f"{base}/A/explain").mock(return_value=httpx.Response(404, json={"detail": "No mentions"}))
    respx.get(f"{base}/AAPL/explain").mock(return_value=httpx.Response(503, json={"detail": "Lookup unavailable"}))
    with AdanosClient(api_key="test-key") as client:
        explain = getattr(client, service).explain
        assert explain("UNKNOWN").to_dict() == {"detail": unknown}
        assert explain("A") is None
        assert explain("AAPL").to_dict() == {"detail": "Lookup unavailable"}


@pytest.mark.parametrize("async_mode", [False, True])
@respx.mock
async def test_crypto_search_exposes_temporary_unavailability(async_mode):
    base = "https://api.adanos.com"
    payload = {"detail": "Database temporarily unavailable"}
    route = respx.get(f"{base}/reddit/crypto/v1/search").respond(503, json=payload)

    async with AdanosClient(api_key="test-key", base_url=base) as client:
        result = await client.crypto.search_async("BTC") if async_mode else client.crypto.search("BTC")
        client.close()

    assert route.calls[0].request.url.params["q"] == "BTC"
    assert result.to_dict() == payload


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize("status,payload", [
    (404, {"detail": {"error_code": "unsupported_ticker", "message": "Unsupported ticker."}}),
    (404, {"detail": "No activity for the requested period."}),
    (503, {"detail": "Database temporarily unavailable"}),
])
@respx.mock
async def test_news_explain_preserves_errors(async_mode, status, payload):
    base = "https://api.adanos.com"
    respx.get(f"{base}/news/stocks/v1/stock/PHG.US/explain").respond(status, json=payload)

    async with AdanosClient(api_key="test-key", base_url=base) as client:
        result = await client.news.explain_async("PHG.US") if async_mode else client.news.explain("PHG.US")
        client.close()

    assert result.to_dict() == payload


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize(("service", "path"), [
    ("reddit", "reddit/stocks/v1/stock/SAP"),
    ("news", "news/stocks/v1/stock/SAP"),
    ("x", "x/stocks/v1/stock/SAP"),
    ("polymarket", "polymarket/stocks/v1/stock/SAP"),
    ("crypto", "reddit/crypto/v1/token/BTC"),
])
@pytest.mark.parametrize("detail", [
    {"error": "Professional account required", "message": "Upgrade your plan.", "account_type": "free"},
    {"error": "Historical data limit exceeded", "message": "Use a shorter period.", "account_type": "free",
     "requested_days": 60, "max_days": 30},
])
@respx.mock
async def test_mentions_distinguishes_plan_and_history_errors(async_mode, service, path, detail):
    base = "https://api.adanos.com"
    payload = {"detail": detail}
    respx.get(f"{base}/{path}/mentions").respond(403, json=payload)

    async with AdanosClient(api_key="test-key", base_url=base) as client:
        namespace = getattr(client, service)
        ticker = path.rsplit("/", 1)[-1]
        result = await namespace.mentions_async(ticker) if async_mode else namespace.mentions(ticker)
        client.close()

    assert result.to_dict() == payload
