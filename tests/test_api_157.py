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
