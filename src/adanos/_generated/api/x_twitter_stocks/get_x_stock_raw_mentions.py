from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.http_validation_error import HTTPValidationError
from ...models.invalid_period_error import InvalidPeriodError
from ...models.rate_limit_error import RateLimitError
from ...models.x_raw_mentions_response import XRawMentionsResponse
from ...models.unsupported_asset_error import UnsupportedAssetError
from ...models.professional_account_required_error import (
    MentionsForbiddenError,
    parse_mentions_forbidden,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ticker: str,
    *,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["days"] = days

    params["from"] = from_

    params["to"] = to

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/x/stocks/v1/stock/{ticker}/mentions".format(
            ticker=quote(str(ticker), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse | None:
    if response.status_code == 200:
        response_200 = XRawMentionsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        return parse_mentions_forbidden(response.json())

    if response.status_code == 404:
        return UnsupportedAssetError.from_dict(response.json())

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
) -> Response[ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse]:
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
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse]:
    """Raw Mentions

     Returns raw tweet rows for a specific ticker within the live raw-data retention window.
    **Professional account required.** Free and Hobby accounts cannot use this endpoint.

    **Use this endpoint when you need:**
    - tweet-level snippets
    - original timestamps
    - engagement counters on the raw rows

    **Notes:**
    - `days` uses a rolling lookback from request time, not UTC calendar-day windows
    - Analytics endpoints such as `/stock/{ticker}`, `/compare`, and `/trending` use UTC calendar-day
    semantics instead
    - Results are ordered newest first and support deterministic `offset` + `limit` pagination
    - empty result sets return `200` with `results=[]`

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Raw mention lookback window in days within the live raw-data retention
            window. Uses a rolling lookback from request time, not UTC calendar-day windows.
            Professional-only endpoint; maximum 365 days. Default: 7.
        limit (int | Unset): Maximum number of raw tweet rows to return Default: 50.
        offset (int | Unset): Number of raw mention rows to skip for pagination Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse]
    """

    kwargs = _get_kwargs(
        ticker=ticker,
        days=days,
        from_=from_,
        to=to,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ticker: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse | None:
    """Raw Mentions

     Returns raw tweet rows for a specific ticker within the live raw-data retention window.
    **Professional account required.** Free and Hobby accounts cannot use this endpoint.

    **Use this endpoint when you need:**
    - tweet-level snippets
    - original timestamps
    - engagement counters on the raw rows

    **Notes:**
    - `days` uses a rolling lookback from request time, not UTC calendar-day windows
    - Analytics endpoints such as `/stock/{ticker}`, `/compare`, and `/trending` use UTC calendar-day
    semantics instead
    - Results are ordered newest first and support deterministic `offset` + `limit` pagination
    - empty result sets return `200` with `results=[]`

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Raw mention lookback window in days within the live raw-data retention
            window. Uses a rolling lookback from request time, not UTC calendar-day windows.
            Professional-only endpoint; maximum 365 days. Default: 7.
        limit (int | Unset): Maximum number of raw tweet rows to return Default: 50.
        offset (int | Unset): Number of raw mention rows to skip for pagination Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse
    """

    return sync_detailed(
        ticker=ticker,
        client=client,
        days=days,
        from_=from_,
        to=to,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    ticker: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse]:
    """Raw Mentions

     Returns raw tweet rows for a specific ticker within the live raw-data retention window.
    **Professional account required.** Free and Hobby accounts cannot use this endpoint.

    **Use this endpoint when you need:**
    - tweet-level snippets
    - original timestamps
    - engagement counters on the raw rows

    **Notes:**
    - `days` uses a rolling lookback from request time, not UTC calendar-day windows
    - Analytics endpoints such as `/stock/{ticker}`, `/compare`, and `/trending` use UTC calendar-day
    semantics instead
    - Results are ordered newest first and support deterministic `offset` + `limit` pagination
    - empty result sets return `200` with `results=[]`

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Raw mention lookback window in days within the live raw-data retention
            window. Uses a rolling lookback from request time, not UTC calendar-day windows.
            Professional-only endpoint; maximum 365 days. Default: 7.
        limit (int | Unset): Maximum number of raw tweet rows to return Default: 50.
        offset (int | Unset): Number of raw mention rows to skip for pagination Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse]
    """

    kwargs = _get_kwargs(
        ticker=ticker,
        days=days,
        from_=from_,
        to=to,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ticker: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse | None:
    """Raw Mentions

     Returns raw tweet rows for a specific ticker within the live raw-data retention window.
    **Professional account required.** Free and Hobby accounts cannot use this endpoint.

    **Use this endpoint when you need:**
    - tweet-level snippets
    - original timestamps
    - engagement counters on the raw rows

    **Notes:**
    - `days` uses a rolling lookback from request time, not UTC calendar-day windows
    - Analytics endpoints such as `/stock/{ticker}`, `/compare`, and `/trending` use UTC calendar-day
    semantics instead
    - Results are ordered newest first and support deterministic `offset` + `limit` pagination
    - empty result sets return `200` with `results=[]`

    Args:
        ticker (str): Company or ETF key or listing symbol without a $ (e.g. BRK, GOOG, SAP.DE).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Raw mention lookback window in days within the live raw-data retention
            window. Uses a rolling lookback from request time, not UTC calendar-day windows.
            Professional-only endpoint; maximum 365 days. Default: 7.
        limit (int | Unset): Maximum number of raw tweet rows to return Default: 50.
        offset (int | Unset): Number of raw mention rows to skip for pagination Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | HTTPValidationError | InvalidPeriodError | MentionsForbiddenError | RateLimitError | UnsupportedAssetError | XRawMentionsResponse
    """

    return (
        await asyncio_detailed(
            ticker=ticker,
            client=client,
            days=days,
        from_=from_,
        to=to,
            limit=limit,
            offset=offset,
        )
    ).parsed
