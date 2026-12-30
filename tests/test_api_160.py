"""API 1.60.1 contracts through both public Python clients."""

import pytest
import respx

from adanos import AdanosClient
from adanos._generated.models import ErrorResponse, HTTPValidationError, UnsupportedAssetError

BASE = "https://api.example.test"


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize("service", ["x", "news", "polymarket"])
@respx.mock
async def test_listing_aliases_share_one_company_row(async_mode, service):
    counts = {
        "x": {"mentions": 1, "unique_tweets": 1, "total_upvotes": 0},
        "news": {"mentions": 1, "source_count": 1},
        "polymarket": {"trade_count": 1, "market_count": 1, "current_market_count": 1, "total_liquidity": 0},
    }
    row = {"ticker": "GOOGL", "buzz_score": None, **counts[service]}
    route = respx.get(f"{BASE}/{service}/stocks/v1/compare").respond(200, json={"period_days": 1, "stocks": [row]})
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        ns = getattr(client, service)
        keys = ["GOOG", "GOOGL"]
        result = await ns.compare_async(keys, days=1) if async_mode else ns.compare(keys, days=1)
        client.close()

    assert route.call_count == 1
    assert route.calls[0].request.url.params["tickers"] == "GOOG,GOOGL"
    assert [stock.ticker for stock in result.stocks] == ["GOOGL"]
    assert result.stocks[0].buzz_score is None


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize(("service", "market", "key", "value"), [
    ("reddit", "stocks", "ticker", "MS$F"),
    ("crypto", "crypto", "symbol", "$BTC"),
])
@respx.mock
async def test_reddit_zero_row_without_history_needs_one_request(async_mode, service, market, key, value):
    row = {key: value, "buzz_score": 0, "mentions": 0, "unique_posts": 0, "subreddit_count": 0, "total_upvotes": 0}
    items = "stocks" if market == "stocks" else "tokens"
    route = respx.get(f"{BASE}/reddit/{market}/v1/compare").respond(200, json={"period_days": 1, items: [row]})
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        ns = getattr(client, service)
        result = await ns.compare_async([value]) if async_mode else ns.compare([value])
        client.close()

    assert route.call_count == 1
    assert route.calls[0].request.url.params[key + "s"] == value
    item, = getattr(result, items)
    assert getattr(item, key) == value
    assert item.buzz_score == 0
    assert item.trend_history == []


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize(("service", "method", "arg", "path"), [
    (service, method, arg, method)
    for service in ("x", "news", "polymarket")
    for method, arg in [("search", "BK"), ("compare", ["GOOG", "GOOGL"])]
] + [
    ("news", "stock", "GOOG", "stock/GOOG"),
    ("news", "mentions", "GOOG", "stock/GOOG/mentions"),
])
@respx.mock
async def test_temporary_identity_failure_returns_the_api_error(async_mode, service, method, arg, path):
    payload = {"detail": f"{service.upper()} identity lookup unavailable"}
    route = respx.get(f"{BASE}/{service}/stocks/v1/{path}").respond(503, json=payload)
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        ns = getattr(client, service)
        result = await getattr(ns, method + "_async")(arg) if async_mode else getattr(ns, method)(arg)
        client.close()

    assert route.call_count == 1
    assert isinstance(result, ErrorResponse)
    assert result.to_dict() == payload


@pytest.mark.parametrize("async_mode", [False, True])
@respx.mock
async def test_news_mentions_distinguish_unsupported_ticker(async_mode):
    payload = {"detail": {"error_code": "unsupported_ticker", "message": "Unsupported ticker PTY."}}
    respx.get(f"{BASE}/news/stocks/v1/stock/PTY/mentions").respond(404, json=payload)
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        result = await client.news.mentions_async("PTY") if async_mode else client.news.mentions("PTY")
        client.close()

    assert isinstance(result, UnsupportedAssetError)
    assert result.to_dict() == payload


@pytest.mark.parametrize("async_mode", [False, True])
@respx.mock
async def test_x_uses_returned_key_and_keeps_invalid_share_class_distinct(async_mode):
    stock = {"ticker": "GOOGL", "found": False}
    problem = {"detail": [{"loc": ["path", "ticker"], "msg": "Invalid ticker", "type": "string_pattern_mismatch"}]}
    respx.get(f"{BASE}/x/stocks/v1/stock/GOOG").respond(200, json=stock)
    respx.get(f"{BASE}/x/stocks/v1/stock/BRK.B").respond(422, json=problem)
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        result = await client.x.stock_async("GOOG") if async_mode else client.x.stock("GOOG")
        invalid = await client.x.stock_async("BRK.B") if async_mode else client.x.stock("BRK.B")
        client.close()

    assert result.ticker == "GOOGL"
    assert result.found is False
    assert isinstance(invalid, HTTPValidationError)
    assert invalid.to_dict() == problem


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize("row", [
    {"symbol": "BTC", "found": True, "buzz_score": 30, "mentions": 1},
    {"symbol": "BTC", "found": False, "buzz_score": None},
])
@respx.mock
async def test_crypto_legacy_detail_rows_use_the_first_response(async_mode, row):
    body = {"period_days": 1, "tokens": [row]}
    route = respx.get(f"{BASE}/reddit/crypto/v1/compare").respond(200, json=body)
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        result = await client.crypto.compare_async(["BTC"]) if async_mode else client.crypto.compare(["BTC"])
        client.close()

    assert route.call_count == 1
    assert result == body


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize("content", [b"", b"service unavailable", b'{"error":"unavailable"}'])
@respx.mock
async def test_non_api_503_keeps_status_and_content(async_mode, content):
    from adanos._generated.errors import UnexpectedStatus

    respx.get(f"{BASE}/x/stocks/v1/compare").respond(503, content=content)
    async with AdanosClient(api_key="test-key", base_url=BASE) as client:
        with pytest.raises(UnexpectedStatus) as exc:
            if async_mode:
                await client.x.compare_async(["GOOG", "GOOGL"])
            else:
                client.x.compare(["GOOG", "GOOGL"])
        client.close()

    assert exc.value.status_code == 503
    assert exc.value.content == content
