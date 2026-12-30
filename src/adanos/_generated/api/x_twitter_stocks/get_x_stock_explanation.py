from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.historical_limit_error import HistoricalLimitError
from ...models.http_validation_error import HTTPValidationError
from ...models.invalid_period_error import InvalidPeriodError
from ...models.rate_limit_error import RateLimitError
from ...models.stock_explanation_response import StockExplanationResponse
from ...models.unsupported_asset_error import UnsupportedAssetError
from ...types import Response


def _get_kwargs(
    ticker: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/x/stocks/v1/stock/{ticker}/explain".format(
            ticker=quote(str(ticker), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError | None
):
    if response.status_code == 200:
        response_200 = StockExplanationResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HistoricalLimitError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        data = response.json() if response.content else {}
        if isinstance(data.get("detail"), dict):
            return UnsupportedAssetError.from_dict(data)
        return None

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
        return ErrorResponse.from_dict(response.json()) if response.content else None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError
]:
    """AI explanation

     Returns an AI-generated explanation for why a stock is trending on X/Twitter.

    **Features:**
    - Uses the same cached explanation pipeline as Reddit and News
    - Cached for 6 hours to reduce latency
    - Anchored to X/Twitter tweet evidence, with Reddit/News used only as cross-check context

    **Response includes:**
    - `explanation`: 1-2 sentence summary of why the stock is trending
    - `cached`: Whether this was served from cache
    - `generated_at`: When the explanation was generated
    - `model`: Which LLM model generated the explanation

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError]
    """

    kwargs = _get_kwargs(
        ticker=ticker,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> (
    Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError | None
):
    """AI explanation

     Returns an AI-generated explanation for why a stock is trending on X/Twitter.

    **Features:**
    - Uses the same cached explanation pipeline as Reddit and News
    - Cached for 6 hours to reduce latency
    - Anchored to X/Twitter tweet evidence, with Reddit/News used only as cross-check context

    **Response includes:**
    - `explanation`: 1-2 sentence summary of why the stock is trending
    - `cached`: Whether this was served from cache
    - `generated_at`: When the explanation was generated
    - `model`: Which LLM model generated the explanation

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse
    """

    return sync_detailed(
        ticker=ticker,
        client=client,
    ).parsed


async def asyncio_detailed(
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError
]:
    """AI explanation

     Returns an AI-generated explanation for why a stock is trending on X/Twitter.

    **Features:**
    - Uses the same cached explanation pipeline as Reddit and News
    - Cached for 6 hours to reduce latency
    - Anchored to X/Twitter tweet evidence, with Reddit/News used only as cross-check context

    **Response includes:**
    - `explanation`: 1-2 sentence summary of why the stock is trending
    - `cached`: Whether this was served from cache
    - `generated_at`: When the explanation was generated
    - `model`: Which LLM model generated the explanation

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError]
    """

    kwargs = _get_kwargs(
        ticker=ticker,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> (
    Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse | UnsupportedAssetError | None
):
    """AI explanation

     Returns an AI-generated explanation for why a stock is trending on X/Twitter.

    **Features:**
    - Uses the same cached explanation pipeline as Reddit and News
    - Cached for 6 hours to reduce latency
    - Anchored to X/Twitter tweet evidence, with Reddit/News used only as cross-check context

    **Response includes:**
    - `explanation`: 1-2 sentence summary of why the stock is trending
    - `cached`: Whether this was served from cache
    - `generated_at`: When the explanation was generated
    - `model`: Which LLM model generated the explanation

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError | RateLimitError | StockExplanationResponse
    """

    return (
        await asyncio_detailed(
            ticker=ticker,
            client=client,
        )
    ).parsed
