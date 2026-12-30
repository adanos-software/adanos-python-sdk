from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.crypto_token_sentiment import CryptoTokenSentiment
from ...models.error_response import ErrorResponse
from ...models.historical_limit_error import HistoricalLimitError
from ...models.http_validation_error import HTTPValidationError
from ...models.invalid_period_error import InvalidPeriodError
from ...models.unsupported_asset_error import UnsupportedAssetError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["days"] = days

    params["from"] = from_

    params["to"] = to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/reddit/crypto/v1/token/{symbol}".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | CryptoTokenSentiment
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
    | None
):
    if response.status_code == 200:
        response_200 = CryptoTokenSentiment.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HistoricalLimitError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = UnsupportedAssetError.from_dict(response.json())
        return response_404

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
        response_429 = ErrorResponse.from_dict(response.json())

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
    Any
    | CryptoTokenSentiment
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[
    Any
    | CryptoTokenSentiment
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
]:
    """Get Reddit sentiment for one crypto token

     Returns detailed sentiment, buzz score, and daily trend data for a single crypto symbol.

    Args:
        symbol (str): Crypto symbol without a $ (e.g. BTC, ETH or SOL).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Time period in days (1-30 free, 1-90 paid) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CryptoTokenSentiment | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        days=days,
        from_=from_,
        to=to,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> (
    Any
    | CryptoTokenSentiment
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
    | None
):
    """Get Reddit sentiment for one crypto token

     Returns detailed sentiment, buzz score, and daily trend data for a single crypto symbol.

    Args:
        symbol (str): Crypto symbol without a $ (e.g. BTC, ETH or SOL).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Time period in days (1-30 free, 1-90 paid) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CryptoTokenSentiment | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        days=days,
        from_=from_,
        to=to,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[
    Any
    | CryptoTokenSentiment
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
]:
    """Get Reddit sentiment for one crypto token

     Returns detailed sentiment, buzz score, and daily trend data for a single crypto symbol.

    Args:
        symbol (str): Crypto symbol without a $ (e.g. BTC, ETH or SOL).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Time period in days (1-30 free, 1-90 paid) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CryptoTokenSentiment | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        days=days,
        from_=from_,
        to=to,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> (
    Any
    | CryptoTokenSentiment
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
    | None
):
    """Get Reddit sentiment for one crypto token

     Returns detailed sentiment, buzz score, and daily trend data for a single crypto symbol.

    Args:
        symbol (str): Crypto symbol without a $ (e.g. BTC, ETH or SOL).
        from_ (str | Unset): Inclusive UTC start date (`YYYY-MM-DD`).
        to (str | Unset): Inclusive UTC end date (`YYYY-MM-DD`).
        days (int | Unset): Time period in days (1-30 free, 1-90 paid) Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CryptoTokenSentiment | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            days=days,
        from_=from_,
        to=to,
        )
    ).parsed
