import unittest
from contextlib import redirect_stdout
from io import StringIO

import pandas as pd

from scripts.explore_data import print_profile, profile


class DataProfileTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame(
            {
                "timestamp": ["2021-01-01", "2021-01-02", "invalid"],
                "vehicle_gps_latitude": [35.0, None, 35.0],
            }
        )

    def test_profile_counts_null_and_distinct_values(self):
        result = profile(self.frame)
        latitude = result.loc["vehicle_gps_latitude"]
        self.assertEqual(latitude["missing"], 1)
        self.assertEqual(latitude["distinct"], 1)
        self.assertAlmostEqual(latitude["missing_pct"], 33.33)

    def test_report_includes_timestamp_validation(self):
        output = StringIO()
        with redirect_stdout(output):
            print_profile(self.frame)
        report = output.getvalue()
        self.assertIn("Rows: 3", report)
        self.assertIn("Unparseable non-null timestamps: 1", report)
        self.assertIn("Numeric summary:", report)


if __name__ == "__main__":
    unittest.main()
