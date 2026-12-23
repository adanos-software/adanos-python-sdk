from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.crypto_search_response import CryptoSearchResponse
from ...models.error_response import ErrorResponse
from ...models.historical_limit_error import HistoricalLimitError
from ...models.http_validation_error import HTTPValidationError
from ...models.invalid_period_error import InvalidPeriodError
from ...types import UNSET, Response


def _get_kwargs(
    *,
    q: str,
    limit: int | Any = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["q"] = q
    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/reddit/crypto/v1/search",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    CryptoSearchResponse
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
    | None
):
    if response.status_code == 200:
        response_200 = CryptoSearchResponse.from_dict(response.json())

        return response_200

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
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 503 and response.content:
        return ErrorResponse.from_dict(response.json())

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    q: str,
    limit: int | Any = UNSET,
) -> Response[
    CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
]:
    """Search crypto symbols

     Searches known crypto symbols and returns matching assets currently available in the dataset.

    Args:
        q (str): Search query
        limit (int | Any): Maximum number of search results to return.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError]
    """

    kwargs = _get_kwargs(
        q=q,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    q: str,
    limit: int | Any = UNSET,
) -> (
    CryptoSearchResponse
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
    | None
):
    """Search crypto symbols

     Searches known crypto symbols and returns matching assets currently available in the dataset.

    Args:
        q (str): Search query
        limit (int | Any): Maximum number of search results to return.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
    """

    return sync_detailed(
        client=client,
        q=q,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str,
    limit: int | Any = UNSET,
) -> Response[
    CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
]:
    """Search crypto symbols

     Searches known crypto symbols and returns matching assets currently available in the dataset.

    Args:
        q (str): Search query
        limit (int | Any): Maximum number of search results to return.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError]
    """

    kwargs = _get_kwargs(
        q=q,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str,
    limit: int | Any = UNSET,
) -> (
    CryptoSearchResponse
    | ErrorResponse
    | HTTPValidationError
    | InvalidPeriodError
    | HistoricalLimitError
    | None
):
    """Search crypto symbols

     Searches known crypto symbols and returns matching assets currently available in the dataset.

    Args:
        q (str): Search query
        limit (int | Any): Maximum number of search results to return.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CryptoSearchResponse | ErrorResponse | HTTPValidationError | InvalidPeriodError | HistoricalLimitError
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            limit=limit,
        )
    ).parsed
