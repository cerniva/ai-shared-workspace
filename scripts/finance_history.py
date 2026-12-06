"""Point-in-time-safe primitives for long-run macro/market research.

This module does not download data or invent historical observations. It validates
source-backed observations, selects only values knowable at a cutoff, and computes
basic portfolio risk statistics from supplied dated returns. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from math import isfinite, sqrt
from statistics import mean, stdev
from typing import Iterable, Sequence


class FinanceHistoryError(ValueError):
    """Raised when historical observations or return series are invalid."""


def _parse_date(value: str, field: str) -> date:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as exc:
        raise FinanceHistoryError(f"{field} must be an ISO date (YYYY-MM-DD)") from exc


@dataclass(frozen=True)
class MacroObservation:
    series_id: str
    country: str
    observation_date: str
    release_date: str
    value: float
    unit: str
    source_id: str
    vintage_date: str | None = None

    @classmethod
    def from_dict(cls, row: dict) -> "MacroObservation":
        required = ("series_id", "country", "observation_date", "release_date",
                    "value", "unit", "source_id")
        missing = [key for key in required if key not in row or row[key] in (None, "")]
        if missing:
            raise FinanceHistoryError("missing fields: " + ", ".join(missing))
        observation_date = _parse_date(str(row["observation_date"]), "observation_date")
        release_date = _parse_date(str(row["release_date"]), "release_date")
        if release_date < observation_date:
            raise FinanceHistoryError("release_date cannot precede observation_date")
        vintage = row.get("vintage_date")
        if vintage:
            vintage_day = _parse_date(str(vintage), "vintage_date")
            if vintage_day < release_date:
                raise FinanceHistoryError("vintage_date cannot precede release_date")
        try:
            value = float(row["value"])
        except (TypeError, ValueError) as exc:
            raise FinanceHistoryError("value must be numeric") from exc
        if not isfinite(value):
            raise FinanceHistoryError("value must be finite")
        return cls(
            series_id=str(row["series_id"]).strip(),
            country=str(row["country"]).strip(),
            observation_date=observation_date.isoformat(),
            release_date=release_date.isoformat(),
            value=value,
            unit=str(row["unit"]).strip(),
            source_id=str(row["source_id"]).strip(),
            vintage_date=str(vintage) if vintage else None,
        )

    @property
    def known_at(self) -> date:
        return _parse_date(self.vintage_date or self.release_date, "known_at")


def latest_vintage_as_of(
    observations: Iterable[MacroObservation],
    cutoff: str,
    series_id: str | None = None,
) -> list[MacroObservation]:
    """Return latest vintage per observation date known by cutoff.

    Revised values are excluded until vintage_date. If vintage_date is absent,
    release_date is used. This prevents revised history leaking into old backtests.
    """
    as_of = _parse_date(cutoff, "cutoff")
    selected: dict[tuple[str, str, str], MacroObservation] = {}
    for item in observations:
        if series_id is not None and item.series_id != series_id:
            continue
        if item.known_at > as_of:
            continue
        key = (item.country, item.series_id, item.observation_date)
        current = selected.get(key)
        if current is None or item.known_at > current.known_at:
            selected[key] = item
        elif current.known_at == item.known_at and item.value != current.value:
            raise FinanceHistoryError(
                f"conflicting values for {item.series_id} in {item.country} on "
                f"{item.observation_date} at {item.known_at}"
            )
    return [selected[key] for key in sorted(selected)]


def dated_returns(prices: Sequence[tuple[str, float]]) -> list[tuple[str, float]]:
    """Convert dated positive prices to simple returns; reject duplicate dates."""
    parsed: list[tuple[date, float]] = []
    seen: set[date] = set()
    for day, raw_price in prices:
        parsed_day = _parse_date(day, "price date")
        try:
            price = float(raw_price)
        except (TypeError, ValueError) as exc:
            raise FinanceHistoryError("prices must be numeric") from exc
        if not isfinite(price) or price <= 0:
            raise FinanceHistoryError("prices must be finite and positive")
        if parsed_day in seen:
            raise FinanceHistoryError(f"duplicate price date: {day}")
        seen.add(parsed_day)
        parsed.append((parsed_day, price))
    parsed.sort(key=lambda item: item[0])
    return [
        (parsed[index][0].isoformat(), parsed[index][1] / parsed[index - 1][1] - 1.0)
        for index in range(1, len(parsed))
    ]


def max_drawdown(returns: Sequence[float]) -> float:
    """Return maximum peak-to-trough drawdown as a negative fraction."""
    wealth = peak = 1.0
    worst = 0.0
    for raw in returns:
        value = float(raw)
        if not isfinite(value) or value < -1:
            raise FinanceHistoryError("returns must be finite and cannot be below -100%")
        wealth *= 1.0 + value
        peak = max(peak, wealth)
        if peak:
            worst = min(worst, wealth / peak - 1.0)
    return worst


def risk_summary(
    returns: Sequence[float],
    periods_per_year: int = 12,
    risk_free_rate_per_period: float = 0.0,
) -> dict[str, float | int]:
    """Summarize periodic returns; annualization assumes equally spaced periods."""
    if not returns:
        raise FinanceHistoryError("at least one return is required")
    if periods_per_year <= 0:
        raise FinanceHistoryError("periods_per_year must be positive")
    values = [float(value) for value in returns]
    if any(not isfinite(value) or value < -1 for value in values):
        raise FinanceHistoryError("returns must be finite and cannot be below -100%")
    if not isfinite(risk_free_rate_per_period):
        raise FinanceHistoryError("risk-free rate must be finite")

    excess = [value - risk_free_rate_per_period for value in values]
    avg_excess = mean(excess)
    volatility = stdev(values) if len(values) > 1 else 0.0
    downside = sqrt(mean(min(value, 0.0) ** 2 for value in excess))
    wealth = 1.0
    for value in values:
        wealth *= 1.0 + value
    annualized_return = wealth ** (periods_per_year / len(values)) - 1.0
    annualized_volatility = volatility * sqrt(periods_per_year)
    sharpe = (avg_excess / volatility * sqrt(periods_per_year)) if volatility else 0.0
    sortino = (avg_excess / downside * sqrt(periods_per_year)) if downside else 0.0
    return {
        "observations": len(values),
        "cumulative_return": wealth - 1.0,
        "annualized_return": annualized_return,
        "annualized_volatility": annualized_volatility,
        "sharpe": sharpe,
        "sortino": sortino,
        "max_drawdown": max_drawdown(values),
    }
