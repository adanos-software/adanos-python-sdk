import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RedditSubredditTickerDay")


@_attrs_define
class RedditSubredditTickerDay:
    """Mentions of one asset in one subreddit on one UTC day.

    Attributes:
        date (datetime.date): UTC day, YYYY-MM-DD
        subreddit (str): Lowercase subreddit name without `r/`
        ticker (str): Stock ticker symbol
        mentions (int): Total attributed mentions: explicit direct mentions plus inherited thread-context mentions
        explicit_mentions (int): Direct mentions that name the asset in the post or comment text
        inherited_mentions (int): Inherited thread-context mentions: replies that name no asset themselves and whose
            direct parent names only this asset
        unique_posts (int): Distinct Reddit posts with these mentions
        bullish_pct (Union[None, int]): Percentage of bullish mentions; null without a rated mention
        bearish_pct (Union[None, int]): Percentage of bearish mentions; null without a rated mention
        total_upvotes (int): Net sum of upvotes (Reddit score) across these mentions; negative when downvotes prevail
        sentiment_score (Union[None, Unset, float]): Average sentiment from -1.0 to +1.0; null when no mention has a
            score
    """

    date: datetime.date
    subreddit: str
    ticker: str
    mentions: int
    explicit_mentions: int
    inherited_mentions: int
    unique_posts: int
    bullish_pct: Union[None, int]
    bearish_pct: Union[None, int]
    total_upvotes: int
    sentiment_score: Union[None, Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        subreddit = self.subreddit

        ticker = self.ticker

        mentions = self.mentions

        explicit_mentions = self.explicit_mentions

        inherited_mentions = self.inherited_mentions

        unique_posts = self.unique_posts

        bullish_pct: Union[None, int]
        bullish_pct = self.bullish_pct

        bearish_pct: Union[None, int]
        bearish_pct = self.bearish_pct

        total_upvotes = self.total_upvotes

        sentiment_score: Union[None, Unset, float]
        if isinstance(self.sentiment_score, Unset):
            sentiment_score = UNSET
        else:
            sentiment_score = self.sentiment_score

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "subreddit": subreddit,
                "ticker": ticker,
                "mentions": mentions,
                "explicit_mentions": explicit_mentions,
                "inherited_mentions": inherited_mentions,
                "unique_posts": unique_posts,
                "bullish_pct": bullish_pct,
                "bearish_pct": bearish_pct,
                "total_upvotes": total_upvotes,
            }
        )
        if sentiment_score is not UNSET:
            field_dict["sentiment_score"] = sentiment_score

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = isoparse(d.pop("date")).date()

        subreddit = d.pop("subreddit")

        ticker = d.pop("ticker")

        mentions = d.pop("mentions")

        explicit_mentions = d.pop("explicit_mentions")

        inherited_mentions = d.pop("inherited_mentions")

        unique_posts = d.pop("unique_posts")

        def _parse_bullish_pct(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        bullish_pct = _parse_bullish_pct(d.pop("bullish_pct"))

        def _parse_bearish_pct(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        bearish_pct = _parse_bearish_pct(d.pop("bearish_pct"))

        total_upvotes = d.pop("total_upvotes")

        def _parse_sentiment_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        sentiment_score = _parse_sentiment_score(d.pop("sentiment_score", UNSET))

        reddit_subreddit_ticker_day = cls(
            date=date,
            subreddit=subreddit,
            ticker=ticker,
            mentions=mentions,
            explicit_mentions=explicit_mentions,
            inherited_mentions=inherited_mentions,
            unique_posts=unique_posts,
            bullish_pct=bullish_pct,
            bearish_pct=bearish_pct,
            total_upvotes=total_upvotes,
            sentiment_score=sentiment_score,
        )

        reddit_subreddit_ticker_day.additional_properties = d
        return reddit_subreddit_ticker_day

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
