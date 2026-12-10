import json
import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

import purdue_evidence


class RecordedReviewTest(unittest.TestCase):
    def test_fresh_app_shows_saved_review_and_defers_allocation(self):
        with patch.dict(os.environ, {"GENAI_API_KEY": ""}):
            app_path = Path(__file__).resolve().parents[1] / "app.py"
            app = AppTest.from_file(str(app_path), default_timeout=30).run()
            app.sidebar.radio[0].set_value(app.sidebar.radio[0].options[1]).run()
            app.main.radio[0].set_value("Five-year model").run()
            self.assertFalse(app.exception)
            self.assertTrue(any("53.27" in table.value.to_string() for table in app.table))
            self.assertTrue(any("Qualify" in item.value for item in app.success))
            self.assertTrue(any("defer approval for allocation decisions" in item.value for item in app.info))

            app.main.radio[0].set_value("AI evidence").run()
            self.assertFalse(app.exception)
            self.assertEqual(app.main.radio[1].value, "Saved capstone review")
            self.assertTrue(any("Citation check passed" in item.value for item in app.success))
            self.assertTrue(any("gpt-oss:120b" in item.value for item in app.text))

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
