from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.crypto_market_sentiment_response_trend_type_0 import CryptoMarketSentimentResponseTrendType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.crypto_market_sentiment_driver import CryptoMarketSentimentDriver


T = TypeVar("T", bound="CryptoMarketSentimentResponse")


@_attrs_define
class CryptoMarketSentimentResponse:
    """Service-level Reddit Crypto market sentiment across all tracked assets.

    Attributes:
        buzz_score (float | None): Market Buzz relative to the preceding 90 UTC days. For periods ending today,
            the score estimates the rest of the day from comparable weekdays or weekend days.
        mentions (int): Number of Reddit mentions in the period, inherited thread-context mentions included.
        unique_posts (int): Number of distinct Reddit posts in the period. A post and its comments count once in
            the whole period, not once per UTC day.
        subreddit_count (int): Number of distinct subreddits with mentions in the period. Each subreddit counts
            once across all days.
        total_upvotes (int): Sum of the Reddit scores of the mentions in the period, upvotes minus downvotes.
        active_tickers (int): Deprecated copy of `active_symbols`. Use `active_symbols` instead.
        positive_count (int): Positive mention count across the selected period
        negative_count (int): Negative mention count across the selected period
        neutral_count (int): Neutral mention count across the selected period
        bullish_pct (int | None): Bullish mention percentage; null without a rated mention
        bearish_pct (int | None): Bearish mention percentage; null without a rated mention
        trend (CryptoMarketSentimentResponseTrendType0 | None | Unset): Service-level activity trend over current 3 UTC
            days vs previous 3 UTC days using mentions, upvotes, and subreddit breadth
        sentiment_score (float | None | Unset): Service-wide average sentiment score across the selected period
        trend_history (list[float] | Unset): Daily Market Buzz, oldest first, ending on the last UTC day of the
            period. At least seven values when populated. Can be empty without activity.
        drivers (list[CryptoMarketSentimentDriver] | Unset): Top assets by current buzz_score driving the service-level
            reading
        active_symbols (int | Unset): Number of distinct tokens with at least one mention across the whole
            period. It replaces the deprecated `active_tickers`, which has the same value.
    """

    buzz_score: float | None
    mentions: int
    unique_posts: int
    subreddit_count: int
    total_upvotes: int
    active_tickers: int
    positive_count: int
    negative_count: int
    neutral_count: int
    bullish_pct: int | None
    bearish_pct: int | None
    trend: CryptoMarketSentimentResponseTrendType0 | None | Unset = UNSET
    sentiment_score: float | None | Unset = UNSET
    trend_history: list[float] | Unset = UNSET
    drivers: list[CryptoMarketSentimentDriver] | Unset = UNSET
    active_symbols: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buzz_score = self.buzz_score

        mentions = self.mentions

        unique_posts = self.unique_posts

        subreddit_count = self.subreddit_count

        total_upvotes = self.total_upvotes

        active_tickers = self.active_tickers

        positive_count = self.positive_count

        negative_count = self.negative_count

        neutral_count = self.neutral_count

        bullish_pct = self.bullish_pct

        bearish_pct = self.bearish_pct

        trend: None | str | Unset
        if isinstance(self.trend, Unset):
            trend = UNSET
        elif isinstance(self.trend, CryptoMarketSentimentResponseTrendType0):
            trend = self.trend.value
        else:
            trend = self.trend

        sentiment_score: float | None | Unset
        if isinstance(self.sentiment_score, Unset):
            sentiment_score = UNSET
        else:
            sentiment_score = self.sentiment_score

        trend_history: list[float] | Unset = UNSET
        if not isinstance(self.trend_history, Unset):
            trend_history = self.trend_history

        drivers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.drivers, Unset):
            drivers = []
            for drivers_item_data in self.drivers:
                drivers_item = drivers_item_data.to_dict()
                drivers.append(drivers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "buzz_score": buzz_score,
                "mentions": mentions,
                "unique_posts": unique_posts,
                "subreddit_count": subreddit_count,
                "total_upvotes": total_upvotes,
                "active_tickers": active_tickers,
                "positive_count": positive_count,
                "negative_count": negative_count,
                "neutral_count": neutral_count,
                "bullish_pct": bullish_pct,
                "bearish_pct": bearish_pct,
            }
        )
        if trend is not UNSET:
            field_dict["trend"] = trend
        if sentiment_score is not UNSET:
            field_dict["sentiment_score"] = sentiment_score
        if trend_history is not UNSET:
            field_dict["trend_history"] = trend_history
        if drivers is not UNSET:
            field_dict["drivers"] = drivers

        if self.active_symbols is not UNSET:
            field_dict["active_symbols"] = self.active_symbols

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.crypto_market_sentiment_driver import CryptoMarketSentimentDriver

        d = dict(src_dict)
        buzz_score = d.pop("buzz_score")

        mentions = d.pop("mentions")

        unique_posts = d.pop("unique_posts")

        subreddit_count = d.pop("subreddit_count")

        total_upvotes = d.pop("total_upvotes")

        active_tickers = d.pop("active_tickers")

        positive_count = d.pop("positive_count")

        negative_count = d.pop("negative_count")

        neutral_count = d.pop("neutral_count")

        bullish_pct = d.pop("bullish_pct")

        bearish_pct = d.pop("bearish_pct")

        def _parse_trend(data: object) -> CryptoMarketSentimentResponseTrendType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trend_type_0 = CryptoMarketSentimentResponseTrendType0(data)

                return trend_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CryptoMarketSentimentResponseTrendType0 | None | Unset, data)

        trend = _parse_trend(d.pop("trend", UNSET))

        def _parse_sentiment_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sentiment_score = _parse_sentiment_score(d.pop("sentiment_score", UNSET))

        trend_history = cast(list[float], d.pop("trend_history", UNSET))

        _drivers = d.pop("drivers", UNSET)
        drivers: list[CryptoMarketSentimentDriver] | Unset = UNSET
        if _drivers is not UNSET:
            drivers = []
            for drivers_item_data in _drivers:
                drivers_item = CryptoMarketSentimentDriver.from_dict(drivers_item_data)

                drivers.append(drivers_item)

        crypto_market_sentiment_response = cls(
            buzz_score=buzz_score,
            mentions=mentions,
            unique_posts=unique_posts,
            subreddit_count=subreddit_count,
            total_upvotes=total_upvotes,
            active_tickers=active_tickers,
            positive_count=positive_count,
            negative_count=negative_count,
            neutral_count=neutral_count,
            bullish_pct=bullish_pct,
            bearish_pct=bearish_pct,
            trend=trend,
            sentiment_score=sentiment_score,
            trend_history=trend_history,
            drivers=drivers,
            active_symbols=d.pop("active_symbols", UNSET),
        )

        crypto_market_sentiment_response.additional_properties = d
        return crypto_market_sentiment_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
