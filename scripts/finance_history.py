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
    if not isinstance(value, str):
        raise FinanceHistoryError(f"{field} must be an ISO date (YYYY-MM-DD)")
    try:
        return date.fromisoformat(value.strip())
    except (TypeError, ValueError) as exc:
        raise FinanceHistoryError(f"{field} must be an ISO date (YYYY-MM-DD)") from exc


def _to_finite_float(raw: object, field: str) -> float:
    if isinstance(raw, bool):
        raise FinanceHistoryError(f"{field} must be numeric")
    try:
        value = float(raw)  # type: ignore[arg-type]
    except (TypeError, ValueError) as exc:
        raise FinanceHistoryError(f"{field} must be numeric") from exc
    if not isfinite(value):
        raise FinanceHistoryError(f"{field} must be finite")
    return value


def _require_non_empty_str(raw: object, field: str) -> str:
    if not isinstance(raw, str) or not raw.strip():
        raise FinanceHistoryError(f"{field} must be a non-empty string")
    return raw.strip()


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

    def __post_init__(self) -> None:
        series_id = _require_non_empty_str(self.series_id, "series_id")
        country = _require_non_empty_str(self.country, "country")
        unit = _require_non_empty_str(self.unit, "unit")
        source_id = _require_non_empty_str(self.source_id, "source_id")
        obs_day = _parse_date(self.observation_date, "observation_date")
        rel_day = _parse_date(self.release_date, "release_date")
        if rel_day < obs_day:
            raise FinanceHistoryError("release_date cannot precede observation_date")
        norm_vintage: str | None = None
        if self.vintage_date is not None:
            if isinstance(self.vintage_date, str) and self.vintage_date == "":
                norm_vintage = None
            else:
                vint_day = _parse_date(self.vintage_date, "vintage_date")
                if vint_day < rel_day:
                    raise FinanceHistoryError("vintage_date cannot precede release_date")
                norm_vintage = vint_day.isoformat()
        value = _to_finite_float(self.value, "value")
        object.__setattr__(self, "series_id", series_id)
        object.__setattr__(self, "country", country)
        object.__setattr__(self, "observation_date", obs_day.isoformat())
        object.__setattr__(self, "release_date", rel_day.isoformat())
        object.__setattr__(self, "value", value)
        object.__setattr__(self, "unit", unit)
        object.__setattr__(self, "source_id", source_id)
        object.__setattr__(self, "vintage_date", norm_vintage)

    @classmethod
    def from_dict(cls, row: dict) -> "MacroObservation":
        required = ("series_id", "country", "observation_date", "release_date",
                    "value", "unit", "source_id")
        missing = [
            key for key in required
            if key not in row
            or row[key] is None
            or (isinstance(row[key], str) and not row[key].strip())
        ]
        if missing:
            raise FinanceHistoryError("missing fields: " + ", ".join(missing))
        raw_vintage = row.get("vintage_date")
        if raw_vintage is None or raw_vintage == "":
            vintage: str | None = None
        else:
            vintage = str(raw_vintage)
        return cls(
            series_id=str(row["series_id"]).strip(),
            country=str(row["country"]).strip(),
            observation_date=str(row["observation_date"]),
            release_date=str(row["release_date"]),
            value=row["value"],
            unit=str(row["unit"]).strip(),
            source_id=str(row["source_id"]).strip(),
            vintage_date=vintage,
        )

    @property
    def known_at(self) -> date:
        return _parse_date(self.vintage_date or self.release_date, "known_at")


def latest_vintage_as_of(
    observations: Iterable[MacroObservation],
    cutoff: str,
    series_id: str | None = None,
    country: str | None = None,
) -> list[MacroObservation]:
    """Return latest vintage per observation date known by cutoff.

    Revised values are excluded until vintage_date. If vintage_date is absent,
    release_date is used. This prevents revised history leaking into old backtests.
    """
    as_of = _parse_date(cutoff, "cutoff")
    target_series = series_id.strip() if series_id is not None else None
    target_country = country.strip() if country is not None else None
    selected: dict[tuple[str, str, str], MacroObservation] = {}
    for item in observations:
        if target_series is not None and item.series_id != target_series:
            continue
        if target_country is not None and item.country != target_country:
            continue
        if item.known_at > as_of:
            continue
        key = (item.country, item.series_id, item.observation_date)
        current = selected.get(key)
        if current is None:
            selected[key] = item
        elif item.unit != current.unit:
            raise FinanceHistoryError(
                f"conflicting units for {item.series_id} in {item.country} on "
                f"{item.observation_date}: {current.unit!r} vs {item.unit!r}"
            )
        elif item.known_at > current.known_at:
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
        price = _to_finite_float(raw_price, "prices")
        if price <= 0:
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
        value = _to_finite_float(raw, "returns")
        if value < -1:
            raise FinanceHistoryError("returns must be finite and cannot be below -100%")
        wealth *= 1.0 + value
        peak = max(peak, wealth)
        if peak:
            worst = min(worst, wealth / peak - 1.0)
    return worst


def risk_summary(
    returns: Sequence[float],
    periods_per_year: int = 12,
    risk_free_rate_per_period: float | Sequence[float] = 0.0,
) -> dict[str, float | int | None]:
    """Summarize periodic returns; annualization assumes equally spaced periods.

    `risk_free_rate_per_period` may be a constant float or a sequence aligned
    with `returns` (for regime-changing rates such as 1970-2026 macro history).
    `sharpe` and `sortino` return None when their denominator is zero or when
    fewer than two observations are supplied.
    """
    if not returns:
        raise FinanceHistoryError("at least one return is required")
    if isinstance(periods_per_year, bool) or not isinstance(periods_per_year, int) or periods_per_year <= 0:
        raise FinanceHistoryError("periods_per_year must be a positive integer")
    values = [_to_finite_float(value, "returns") for value in returns]
    if any(value < -1 for value in values):
        raise FinanceHistoryError("returns must be finite and cannot be below -100%")

    if isinstance(risk_free_rate_per_period, (int, float)) and not isinstance(risk_free_rate_per_period, bool):
        rf = _to_finite_float(risk_free_rate_per_period, "risk-free rate")
        rf_series = [rf] * len(values)
    elif isinstance(risk_free_rate_per_period, Sequence) and not isinstance(risk_free_rate_per_period, (str, bytes)):
        if len(risk_free_rate_per_period) != len(values):
            raise FinanceHistoryError("risk-free rate series must match returns length")
        rf_series = [_to_finite_float(r, "risk-free rate") for r in risk_free_rate_per_period]
    else:
        raise FinanceHistoryError("risk-free rate must be numeric or a numeric sequence")

    excess = [value - rf for value, rf in zip(values, rf_series)]
    avg_excess = mean(excess)
    n = len(values)
    volatility = stdev(excess) if n > 1 else 0.0
    downside = (
        sqrt(sum(min(value, 0.0) ** 2 for value in excess) / (n - 1))
        if n > 1
        else 0.0
    )
    wealth = 1.0
    for value in values:
        wealth *= 1.0 + value
    annualized_return = wealth ** (periods_per_year / n) - 1.0
    annualized_volatility = volatility * sqrt(periods_per_year)
    sharpe = (avg_excess / volatility * sqrt(periods_per_year)) if (n > 1 and volatility > 0) else None
    sortino = (avg_excess / downside * sqrt(periods_per_year)) if (n > 1 and downside > 0) else None
    return {
        "observations": n,
        "cumulative_return": wealth - 1.0,
        "annualized_return": annualized_return,
        "annualized_volatility": annualized_volatility,
        "sharpe": sharpe,
        "sortino": sortino,
        "max_drawdown": max_drawdown(values),
    }
