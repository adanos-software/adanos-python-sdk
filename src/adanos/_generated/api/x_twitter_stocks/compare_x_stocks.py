from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.compare_limit_error import CompareLimitError
from ...models.error_response import ErrorResponse
from ...models.historical_limit_error import HistoricalLimitError
from ...models.http_validation_error import HTTPValidationError
from ...models.invalid_period_error import InvalidPeriodError
from ...models.rate_limit_error import RateLimitError
from ...models.x_compare_response import XCompareResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tickers: str,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["tickers"] = tickers

    params["days"] = days

    params["from"] = from_

    params["to"] = to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/x/stocks/v1/compare",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse | None:
    if response.status_code == 200:
        response_200 = XCompareResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = CompareLimitError.from_dict(response.json())
        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HistoricalLimitError.from_dict(response.json())

        return response_403

    if response.status_code == 422:

        def _parse_response_422(data: object) -> HTTPValidationError | InvalidPeriodError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                detail = data.get("detail")
                error = str(detail.get("error", "")).lower().replace(" ", "_") if isinstance(detail, dict) else ""
                if error not in {"invalid_period", "data_unavailable"}:
                    raise TypeError()
                response_422_type_0 = InvalidPeriodError.from_dict(data)

                return response_422_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_422_type_1 = HTTPValidationError.from_dict(data)

            return response_422_type_1

        response_422 = _parse_response_422(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RateLimitError.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        error = errors.parse_service_error(response)
        if error is not None:
            return error

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tickers: str,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse]:
    """Compare stocks

     Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

    Results are sorted by `buzz_score` descending and return the same core watchlist metrics as
    `/trending`: `trend`, `trend_history`, `mentions`, `unique_tweets`,
    `sentiment_score`, `bullish_pct`, `bearish_pct`, and `total_upvotes`.
    Use `/stock/{ticker}` when you need daily trend and top-tweet context for one symbol.

    Args:
        tickers (str): Up to 10 distinct keys or listings, ignoring case. GOOG and GOOGL count twice and share a row.
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): UTC calendar days including the current UTC day so far (1-30 free,
            1-90 hobby, 1-365 professional) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse]
    """

    kwargs = _get_kwargs(
        tickers=tickers,
        days=days,
        from_=from_,
        to=to,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    tickers: str,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse | None:
    """Compare stocks

     Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

    Results are sorted by `buzz_score` descending and return the same core watchlist metrics as
    `/trending`: `trend`, `trend_history`, `mentions`, `unique_tweets`,
    `sentiment_score`, `bullish_pct`, `bearish_pct`, and `total_upvotes`.
    Use `/stock/{ticker}` when you need daily trend and top-tweet context for one symbol.

    Args:
        tickers (str): Up to 10 distinct keys or listings, ignoring case. GOOG and GOOGL count twice and share a row.
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): UTC calendar days including the current UTC day so far (1-30 free,
            1-90 hobby, 1-365 professional) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse
    """

    return sync_detailed(
        client=client,
        tickers=tickers,
        days=days,
        from_=from_,
        to=to,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tickers: str,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse]:
    """Compare stocks

     Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

    Results are sorted by `buzz_score` descending and return the same core watchlist metrics as
    `/trending`: `trend`, `trend_history`, `mentions`, `unique_tweets`,
    `sentiment_score`, `bullish_pct`, `bearish_pct`, and `total_upvotes`.
    Use `/stock/{ticker}` when you need daily trend and top-tweet context for one symbol.

    Args:
        tickers (str): Up to 10 distinct keys or listings, ignoring case. GOOG and GOOGL count twice and share a row.
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): UTC calendar days including the current UTC day so far (1-30 free,
            1-90 hobby, 1-365 professional) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse]
    """

    kwargs = _get_kwargs(
        tickers=tickers,
        days=days,
        from_=from_,
        to=to,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tickers: str,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse | None:
    """Compare stocks

     Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

    Results are sorted by `buzz_score` descending and return the same core watchlist metrics as
    `/trending`: `trend`, `trend_history`, `mentions`, `unique_tweets`,
    `sentiment_score`, `bullish_pct`, `bearish_pct`, and `total_upvotes`.
    Use `/stock/{ticker}` when you need daily trend and top-tweet context for one symbol.

    Args:
        tickers (str): Up to 10 distinct keys or listings, ignoring case. GOOG and GOOGL count twice and share a row.
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): UTC calendar days including the current UTC day so far (1-30 free,
            1-90 hobby, 1-365 professional) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | XCompareResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            tickers=tickers,
            days=days,
        from_=from_,
        to=to,
        )
    ).parsed
