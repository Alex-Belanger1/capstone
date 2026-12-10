import json
import os
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

import purdue_evidence
from screen import Valuation, screen_position


class RecordedReviewTest(unittest.TestCase):
    def test_fresh_app_shows_saved_review_and_defers_allocation(self):
        with patch.dict(os.environ, {"GENAI_API_KEY": ""}):
            app_path = Path(__file__).resolve().parents[1] / "app.py"
            app = AppTest.from_file(str(app_path), default_timeout=30).run()
            app.sidebar.radio[0].set_value(app.sidebar.radio[0].options[1]).run()
            app.main.radio[0].set_value("Five-year model").run()
            self.assertFalse(app.exception)
            self.assertTrue(any("53.27" in table.value.to_string() for table in app.table))
            self.assertEqual(app.metric[0].value, "1.13%")
            self.assertTrue(any("Qualify" in item.value for item in app.success))
            self.assertTrue(any("defer approval for allocation decisions" in item.value for item in app.info))

            app.main.radio[0].set_value("AI evidence").run()
            self.assertFalse(app.exception)
            self.assertEqual(app.main.radio[1].value, "Saved capstone review")
            self.assertTrue(any("Citation check passed" in item.value for item in app.success))
            self.assertTrue(any("gpt-oss:120b" in item.value for item in app.text))

    def test_lower_take_rate_shows_usable_weight_below_calculated_cap(self):
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path), default_timeout=30).run()
        app.sidebar.radio[0].set_value(app.sidebar.radio[0].options[1]).run()
        app.main.radio[0].set_value("Five-year model").run()
        app.number_input[0].set_value(2.90).run()
        self.assertFalse(app.exception)
        self.assertTrue(any("50.32" in table.value.to_string() for table in app.table))
        self.assertTrue(any("Consider initiation after evidence review" in item.value for item in app.markdown))
        self.assertEqual(app.metric[0].value, "1.12%")
        self.assertTrue(any("Calculated cap: 1.125776%" in item.value for item in app.caption))
        cutoff = date(2026, 11, 16)
        screen = screen_position(Valuation("FIGR", cutoff, 25.36, 225.538407, cutoff, 2.83332130117841, 31.24, 40))
        self.assertLessEqual(screen.usable_weight * screen.downside_loss, 0.01)
        self.assertGreater(0.0113 * screen.downside_loss, 0.01)

    def test_missing_or_altered_record_fails_evidence_check(self):
        original = json.loads(purdue_evidence.REVIEW_PATH.read_text(encoding="utf-8"))
        response = json.loads(original["raw_response"])
        response["citations"][0]["quote"] = "Unsupported quotation for the validation test."
        altered = {**original, "raw_response": json.dumps(response)}
        with TemporaryDirectory() as folder:
            record_path = Path(folder) / "review.json"
            with patch.object(purdue_evidence, "REVIEW_PATH", record_path):
                self.assertIsNone(purdue_evidence.load_recorded_review())
                record_path.write_text(json.dumps(altered), encoding="utf-8")
                self.assertIsNone(purdue_evidence.load_recorded_review())


if __name__ == "__main__":
    unittest.main()
