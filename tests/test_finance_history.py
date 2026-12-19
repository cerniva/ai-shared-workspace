import unittest

from scripts.finance_history import (
    FinanceHistoryError,
    MacroObservation,
    dated_returns,
    latest_vintage_as_of,
    max_drawdown,
    risk_summary,
)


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

    def test_risk_summary_contains_risk_and_return(self):
        result = risk_summary([0.02, -0.01, 0.03, -0.02], periods_per_year=12)
        self.assertEqual(result["observations"], 4)
        self.assertLess(result["max_drawdown"], 0)
        self.assertIn("annualized_volatility", result)
        self.assertIn("sortino", result)

    def test_invalid_periods_rejected(self):
        with self.assertRaises(FinanceHistoryError):
            risk_summary([0.01], periods_per_year=0)


if __name__ == "__main__":
    unittest.main()
