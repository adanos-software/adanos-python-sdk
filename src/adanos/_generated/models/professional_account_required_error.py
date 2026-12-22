from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from attrs import define

from .historical_limit_error import HistoricalLimitError


@define
class ProfessionalAccountRequiredError:
    """An endpoint requires a Professional account."""

    detail: dict[str, str]

    def to_dict(self) -> dict[str, Any]:
        return {"detail": self.detail.copy()}


MentionsForbiddenError = HistoricalLimitError | ProfessionalAccountRequiredError


def parse_mentions_forbidden(
    payload: Mapping[str, Any],
) -> MentionsForbiddenError:
    detail = payload.get("detail")
    if isinstance(detail, dict) and detail.get("error") == "Professional account required":
        return ProfessionalAccountRequiredError(detail=dict(detail))
    return HistoricalLimitError.from_dict(payload)
