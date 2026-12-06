from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.historical_limit_error import HistoricalLimitError
from ...models.http_validation_error import HTTPValidationError
from ...models.invalid_period_error import InvalidPeriodError
from ...models.rate_limit_error import RateLimitError
from ...models.reddit_subreddit_ticker_day import RedditSubredditTickerDay
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    days: Union[Unset, int] = UNSET,
    from_: Union[None, Unset, str] = UNSET,
    to: Union[None, Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
    offset: Union[Unset, int] = 0,
    subreddits: Union[None, Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["days"] = days

    json_from_: Union[None, Unset, str]
    if isinstance(from_, Unset):
        json_from_ = UNSET
    else:
        json_from_ = from_
    params["from"] = json_from_

    json_to: Union[None, Unset, str]
    if isinstance(to, Unset):
        json_to = UNSET
    else:
        json_to = to
    params["to"] = json_to

    params["limit"] = limit

    params["offset"] = offset

    json_subreddits: Union[None, Unset, str]
    if isinstance(subreddits, Unset):
        json_subreddits = UNSET
    else:
        json_subreddits = subreddits
    params["subreddits"] = json_subreddits

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/reddit/stocks/v1/trending/subreddits/tickers",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        Any,
        ErrorResponse,
        HistoricalLimitError,
        RateLimitError,
        Union["HTTPValidationError", "InvalidPeriodError"],
        list["RedditSubredditTickerDay"],
    ]
]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RedditSubredditTickerDay.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 304:
        response_304 = cast(Any, None)
        return response_304

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HistoricalLimitError.from_dict(response.json())

        return response_403

    if response.status_code == 422:
        data = response.json()
        detail = data.get("detail")
        if isinstance(detail, str):
            return ErrorResponse.from_dict(data)
        if isinstance(detail, dict):
            return InvalidPeriodError.from_dict(data)
        return HTTPValidationError.from_dict(data)

    if response.status_code == 429:
        response_429 = RateLimitError.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ErrorResponse.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        Any,
        ErrorResponse,
        HistoricalLimitError,
        RateLimitError,
        Union["HTTPValidationError", "InvalidPeriodError"],
        list["RedditSubredditTickerDay"],
    ]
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
    days: Union[Unset, int] = UNSET,
    from_: Union[None, Unset, str] = UNSET,
    to: Union[None, Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
    offset: Union[Unset, int] = 0,
    subreddits: Union[None, Unset, str] = UNSET,
) -> Response[
    Union[
        Any,
        ErrorResponse,
        HistoricalLimitError,
        RateLimitError,
        Union["HTTPValidationError", "InvalidPeriodError"],
        list["RedditSubredditTickerDay"],
    ]
]:
    """Tickers per subreddit

     Returns daily Reddit mention counts per subreddit and ticker in the selected period, one row per UTC
    day, subreddit and ticker.

    **Includes:**
    - `date`, `subreddit`, `ticker`: UTC day, lowercase subreddit name and ticker
    - `mentions`: attributed mentions, including inherited thread-context mentions
    - `explicit_mentions`, `inherited_mentions`: split of `mentions` into direct ticker mentions and
    inherited thread-context mentions
    - `unique_posts`, `total_upvotes`: distinct posts and net upvotes of these mentions
    - `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals

    **Notes:**
    - Lists every ticker with at least one mention; on a closed UTC day, a missing row means zero
    mentions
    - `subreddits` filters by comma-separated names, case-insensitive, with optional `r/` prefix, up to
    25 names
    - Rows are ordered by `date`, `subreddit` and `ticker` and support `offset` + `limit` pagination
    - Today's rows update about every 10 minutes; a corrected past day returns a new `ETag`
    - History starts on a configured UTC day; a period that starts earlier returns `422` naming that day
    - empty result sets return `200` with `[]`

    Args:
        days (Union[Unset, int]):
        from_ (Union[None, Unset, str]): Start date in YYYY-MM-DD. Inclusive UTC date.
        to (Union[None, Unset, str]): End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the
            current UTC date.
        limit (Union[Unset, int]): Maximum number of rows Default: 100.
        offset (Union[Unset, int]): Number of rows to skip for pagination Default: 0.
        subreddits (Union[None, Unset, str]): Comma-separated subreddit names, case-insensitive,
            an optional leading `r/` is ignored. At most 25 names of 2 to 21 letters, digits or
            underscores. Omit for all subreddits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ErrorResponse, HistoricalLimitError, RateLimitError, Union['HTTPValidationError', 'InvalidPeriodError'], list['RedditSubredditTickerDay']]]
    """

    kwargs = _get_kwargs(
        days=days,
        from_=from_,
        to=to,
        limit=limit,
        offset=offset,
        subreddits=subreddits,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    days: Union[Unset, int] = UNSET,
    from_: Union[None, Unset, str] = UNSET,
    to: Union[None, Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
    offset: Union[Unset, int] = 0,
    subreddits: Union[None, Unset, str] = UNSET,
) -> Optional[
    Union[
        Any,
        ErrorResponse,
        HistoricalLimitError,
        RateLimitError,
        Union["HTTPValidationError", "InvalidPeriodError"],
        list["RedditSubredditTickerDay"],
    ]
]:
    """Tickers per subreddit

     Returns daily Reddit mention counts per subreddit and ticker in the selected period, one row per UTC
    day, subreddit and ticker.

    **Includes:**
    - `date`, `subreddit`, `ticker`: UTC day, lowercase subreddit name and ticker
    - `mentions`: attributed mentions, including inherited thread-context mentions
    - `explicit_mentions`, `inherited_mentions`: split of `mentions` into direct ticker mentions and
    inherited thread-context mentions
    - `unique_posts`, `total_upvotes`: distinct posts and net upvotes of these mentions
    - `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals

    **Notes:**
    - Lists every ticker with at least one mention; on a closed UTC day, a missing row means zero
    mentions
    - `subreddits` filters by comma-separated names, case-insensitive, with optional `r/` prefix, up to
    25 names
    - Rows are ordered by `date`, `subreddit` and `ticker` and support `offset` + `limit` pagination
    - Today's rows update about every 10 minutes; a corrected past day returns a new `ETag`
    - History starts on a configured UTC day; a period that starts earlier returns `422` naming that day
    - empty result sets return `200` with `[]`

    Args:
        days (Union[Unset, int]):
        from_ (Union[None, Unset, str]): Start date in YYYY-MM-DD. Inclusive UTC date.
        to (Union[None, Unset, str]): End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the
            current UTC date.
        limit (Union[Unset, int]): Maximum number of rows Default: 100.
        offset (Union[Unset, int]): Number of rows to skip for pagination Default: 0.
        subreddits (Union[None, Unset, str]): Comma-separated subreddit names, case-insensitive,
            an optional leading `r/` is ignored. At most 25 names of 2 to 21 letters, digits or
            underscores. Omit for all subreddits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ErrorResponse, HistoricalLimitError, RateLimitError, Union['HTTPValidationError', 'InvalidPeriodError'], list['RedditSubredditTickerDay']]
    """

    return sync_detailed(
        client=client,
        days=days,
        from_=from_,
        to=to,
        limit=limit,
        offset=offset,
        subreddits=subreddits,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    days: Union[Unset, int] = UNSET,
    from_: Union[None, Unset, str] = UNSET,
    to: Union[None, Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
    offset: Union[Unset, int] = 0,
    subreddits: Union[None, Unset, str] = UNSET,
) -> Response[
    Union[
        Any,
        ErrorResponse,
        HistoricalLimitError,
        RateLimitError,
        Union["HTTPValidationError", "InvalidPeriodError"],
        list["RedditSubredditTickerDay"],
    ]
]:
    """Tickers per subreddit

     Returns daily Reddit mention counts per subreddit and ticker in the selected period, one row per UTC
    day, subreddit and ticker.

    **Includes:**
    - `date`, `subreddit`, `ticker`: UTC day, lowercase subreddit name and ticker
    - `mentions`: attributed mentions, including inherited thread-context mentions
    - `explicit_mentions`, `inherited_mentions`: split of `mentions` into direct ticker mentions and
    inherited thread-context mentions
    - `unique_posts`, `total_upvotes`: distinct posts and net upvotes of these mentions
    - `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals

    **Notes:**
    - Lists every ticker with at least one mention; on a closed UTC day, a missing row means zero
    mentions
    - `subreddits` filters by comma-separated names, case-insensitive, with optional `r/` prefix, up to
    25 names
    - Rows are ordered by `date`, `subreddit` and `ticker` and support `offset` + `limit` pagination
    - Today's rows update about every 10 minutes; a corrected past day returns a new `ETag`
    - History starts on a configured UTC day; a period that starts earlier returns `422` naming that day
    - empty result sets return `200` with `[]`

    Args:
        days (Union[Unset, int]):
        from_ (Union[None, Unset, str]): Start date in YYYY-MM-DD. Inclusive UTC date.
        to (Union[None, Unset, str]): End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the
            current UTC date.
        limit (Union[Unset, int]): Maximum number of rows Default: 100.
        offset (Union[Unset, int]): Number of rows to skip for pagination Default: 0.
        subreddits (Union[None, Unset, str]): Comma-separated subreddit names, case-insensitive,
            an optional leading `r/` is ignored. At most 25 names of 2 to 21 letters, digits or
            underscores. Omit for all subreddits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ErrorResponse, HistoricalLimitError, RateLimitError, Union['HTTPValidationError', 'InvalidPeriodError'], list['RedditSubredditTickerDay']]]
    """

    kwargs = _get_kwargs(
        days=days,
        from_=from_,
        to=to,
        limit=limit,
        offset=offset,
        subreddits=subreddits,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    days: Union[Unset, int] = UNSET,
    from_: Union[None, Unset, str] = UNSET,
    to: Union[None, Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
    offset: Union[Unset, int] = 0,
    subreddits: Union[None, Unset, str] = UNSET,
) -> Optional[
    Union[
        Any,
        ErrorResponse,
        HistoricalLimitError,
        RateLimitError,
        Union["HTTPValidationError", "InvalidPeriodError"],
        list["RedditSubredditTickerDay"],
    ]
]:
    """Tickers per subreddit

     Returns daily Reddit mention counts per subreddit and ticker in the selected period, one row per UTC
    day, subreddit and ticker.

    **Includes:**
    - `date`, `subreddit`, `ticker`: UTC day, lowercase subreddit name and ticker
    - `mentions`: attributed mentions, including inherited thread-context mentions
    - `explicit_mentions`, `inherited_mentions`: split of `mentions` into direct ticker mentions and
    inherited thread-context mentions
    - `unique_posts`, `total_upvotes`: distinct posts and net upvotes of these mentions
    - `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals

    **Notes:**
    - Lists every ticker with at least one mention; on a closed UTC day, a missing row means zero
    mentions
    - `subreddits` filters by comma-separated names, case-insensitive, with optional `r/` prefix, up to
    25 names
    - Rows are ordered by `date`, `subreddit` and `ticker` and support `offset` + `limit` pagination
    - Today's rows update about every 10 minutes; a corrected past day returns a new `ETag`
    - History starts on a configured UTC day; a period that starts earlier returns `422` naming that day
    - empty result sets return `200` with `[]`

    Args:
        days (Union[Unset, int]):
        from_ (Union[None, Unset, str]): Start date in YYYY-MM-DD. Inclusive UTC date.
        to (Union[None, Unset, str]): End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the
            current UTC date.
        limit (Union[Unset, int]): Maximum number of rows Default: 100.
        offset (Union[Unset, int]): Number of rows to skip for pagination Default: 0.
        subreddits (Union[None, Unset, str]): Comma-separated subreddit names, case-insensitive,
            an optional leading `r/` is ignored. At most 25 names of 2 to 21 letters, digits or
            underscores. Omit for all subreddits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ErrorResponse, HistoricalLimitError, RateLimitError, Union['HTTPValidationError', 'InvalidPeriodError'], list['RedditSubredditTickerDay']]
    """

    return (
        await asyncio_detailed(
            client=client,
            days=days,
            from_=from_,
            to=to,
            limit=limit,
            offset=offset,
            subreddits=subreddits,
        )
    ).parsed
