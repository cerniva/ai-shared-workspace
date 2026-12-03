import json
from pathlib import Path
import re
import unittest

from scripts.finance_history import (
    FinanceHistoryError,
    MacroObservation,
    dated_returns,
    latest_vintage_as_of,
    max_drawdown,
    risk_summary,
)

ROOT = Path(__file__).resolve().parents[1]


class PointInTimeTests(unittest.TestCase):
    def test_revised_value_is_not_visible_before_vintage(self):
        original = MacroObservation.from_dict({
            "series_id": "CPI", "country": "US",
            "observation_date": "2020-01-01", "release_date": "2020-02-15",
            "value": 2.1, "unit": "percent", "source_id": "src_official",
        })
        revised = MacroObservation.from_dict({
            "series_id": "CPI", "country": "US",
            "observation_date": "2020-01-01", "release_date": "2020-02-15",
            "value": 2.0, "unit": "percent", "source_id": "src_official",
            "vintage_date": "2020-04-01",
        })
        february = latest_vintage_as_of([original, revised], "2020-03-01", "CPI")
        april = latest_vintage_as_of([original, revised], "2020-04-02", "CPI")
        self.assertEqual([row.value for row in february], [2.1])
        self.assertEqual([row.value for row in april], [2.0])

    def test_exact_cutoff_boundary_includes_known_on_same_day(self):
        row = MacroObservation.from_dict({
            "series_id": "CPI", "country": "US",
            "observation_date": "2020-01-01", "release_date": "2020-02-15",
            "value": 2.1, "unit": "percent", "source_id": "src_official",
        })
        self.assertEqual(latest_vintage_as_of([row], "2020-02-14"), [])
        self.assertEqual([r.value for r in latest_vintage_as_of([row], "2020-02-15")], [2.1])

    def test_future_release_is_excluded(self):
        row = MacroObservation.from_dict({
            "series_id": "GDP", "country": "US",
            "observation_date": "2020-01-01", "release_date": "2020-04-30",
            "value": -5.0, "unit": "percent_qoq", "source_id": "src_official",
        })
        self.assertEqual(latest_vintage_as_of([row], "2020-03-01"), [])

    def test_same_observation_date_keeps_distinct_series_and_countries(self):
        rows = []
        for series, country, value in (("CPI", "US", 2.0), ("GDP", "US", 1.0), ("CPI", "TR", 40.0)):
            rows.append(MacroObservation.from_dict({
                "series_id": series, "country": country,
                "observation_date": "2020-01-01", "release_date": "2020-02-01",
                "value": value, "unit": "percent", "source_id": "src_official",
            }))
        selected = latest_vintage_as_of(rows, "2020-03-01")
        self.assertEqual(len(selected), 3)
        only_tr = latest_vintage_as_of(rows, "2020-03-01", series_id="CPI", country="TR")
        self.assertEqual([r.value for r in only_tr], [40.0])

    def test_conflicting_same_known_at_values_rejected(self):
        a = MacroObservation("CPI", "US", "2020-01-01", "2020-02-01", 2.0, "percent", "src_a")
        b = MacroObservation("CPI", "US", "2020-01-01", "2020-02-01", 2.2, "percent", "src_b")
        with self.assertRaises(FinanceHistoryError):
            latest_vintage_as_of([a, b], "2020-03-01")

    def test_conflicting_units_for_same_series_rejected(self):
        a = MacroObservation("CPI", "US", "2020-01-01", "2020-02-01", 2.0, "percent_yoy", "src_a")
        b = MacroObservation("CPI", "US", "2020-01-01", "2020-02-01", 2.0, "index", "src_b")
        with self.assertRaises(FinanceHistoryError):
            latest_vintage_as_of([a, b], "2020-03-01")

    def test_vintage_cannot_precede_release(self):
        with self.assertRaises(FinanceHistoryError):
            MacroObservation.from_dict({
                "series_id": "CPI", "country": "US",
                "observation_date": "2020-01-01", "release_date": "2020-02-01",
                "vintage_date": "2020-01-15",
                "value": 2.0, "unit": "percent", "source_id": "src_official",
            })

    def test_release_cannot_precede_observation(self):
        with self.assertRaises(FinanceHistoryError):
            MacroObservation.from_dict({
                "series_id": "GDP", "country": "US",
                "observation_date": "2020-04-01", "release_date": "2020-03-01",
                "value": 1.0, "unit": "percent", "source_id": "src_official",
            })

    def test_direct_constructor_enforces_invariants(self):
        with self.assertRaises(FinanceHistoryError):
            MacroObservation("GDP", "US", "2020-04-01", "2020-02-01", 1.0, "percent", "src")
        with self.assertRaises(FinanceHistoryError):
            MacroObservation("GDP", "US", "2020-01-01", "2020-02-01", True, "percent", "src")

    def test_whitespace_only_required_fields_rejected(self):
        with self.assertRaises(FinanceHistoryError):
            MacroObservation.from_dict({
                "series_id": "   ", "country": "US",
                "observation_date": "2020-01-01", "release_date": "2020-02-01",
                "value": 1.0, "unit": "percent", "source_id": "src_official",
            })

    def test_non_finite_values_rejected(self):
        with self.assertRaises(FinanceHistoryError):
            MacroObservation.from_dict({
                "series_id": "CPI", "country": "US",
                "observation_date": "2020-01-01", "release_date": "2020-02-01",
                "value": float("nan"), "unit": "percent", "source_id": "src_official",
            })

    def test_prices_sorted_and_returns_calculated(self):
        result = dated_returns([("2020-02-01", 110), ("2020-01-01", 100)])
        self.assertEqual(result[0][0], "2020-02-01")
        self.assertAlmostEqual(result[0][1], 0.10)

    def test_duplicate_price_dates_rejected(self):
        with self.assertRaises(FinanceHistoryError):
            dated_returns([("2020-01-01", 100), ("2020-01-01", 101)])

    def test_drawdown_is_peak_to_trough(self):
        self.assertAlmostEqual(max_drawdown([0.10, -0.20, 0.05]), -0.20)
        self.assertAlmostEqual(max_drawdown([-0.10, -0.10]), -0.19)
        self.assertAlmostEqual(max_drawdown([0.20, -0.10, 0.30, -0.25, -0.10]), -0.325)
        self.assertAlmostEqual(max_drawdown([0.10, -1.0, 0.50]), -1.0)

    def test_non_numeric_returns_raise_finance_history_error(self):
        with self.assertRaises(FinanceHistoryError):
            max_drawdown(["bad"])  # type: ignore[list-item]
        with self.assertRaises(FinanceHistoryError):
            risk_summary(["bad"])  # type: ignore[list-item]
        with self.assertRaises(FinanceHistoryError):
            risk_summary([-1.05])

    def test_risk_summary_contains_risk_and_return(self):
        result = risk_summary([0.02, -0.01, 0.03, -0.02], periods_per_year=12)
        self.assertEqual(result["observations"], 4)
        self.assertLess(result["max_drawdown"], 0)
        self.assertIn("annualized_volatility", result)
        self.assertIn("sortino", result)
        self.assertIsNotNone(result["sharpe"])
        self.assertIsNotNone(result["sortino"])

    def test_risk_summary_edge_cases_and_time_varying_rf(self):
        all_pos = risk_summary([0.02, 0.04, 0.01], periods_per_year=12)
        self.assertIsNotNone(all_pos["sharpe"])
        self.assertIsNone(all_pos["sortino"])

        single = risk_summary([-0.05], periods_per_year=12)
        self.assertIsNone(single["sharpe"])
        self.assertIsNone(single["sortino"])

        varying_rf = risk_summary(
            [0.02, -0.01, 0.03, 0.00],
            periods_per_year=12,
            risk_free_rate_per_period=[0.005, 0.01, 0.012, 0.008],
        )
        self.assertIsNotNone(varying_rf["sharpe"])
        self.assertIsNotNone(varying_rf["sortino"])
        with self.assertRaises(FinanceHistoryError):
            risk_summary([0.01, 0.02], risk_free_rate_per_period=[0.001])

    def test_invalid_periods_rejected(self):
        with self.assertRaises(FinanceHistoryError):
            risk_summary([0.01], periods_per_year=0)
        with self.assertRaises(FinanceHistoryError):
            risk_summary([0.01], periods_per_year=True)  # type: ignore[arg-type]

    def test_events_core_json_schema_and_urls(self):
        path = ROOT / "research/finance_history/events_core.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data.get("schema_version"), 1)
        events = data.get("events") or []
        self.assertGreaterEqual(len(events), 4)
        seen_ids: set[str] = set()
        date_re = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
        for ev in events:
            eid = ev["event_id"]
            self.assertNotIn(eid, seen_ids)
            seen_ids.add(eid)
            self.assertRegex(ev["date"], date_re)
            self.assertIn(ev["date_precision"], ("year", "month", "day"))
            urls = ev.get("source_urls") or []
            self.assertTrue(urls)
            for u in urls:
                self.assertTrue(u.startswith("https://"), f"non-https URL in {eid}: {u}")


if __name__ == "__main__":
    unittest.main()
