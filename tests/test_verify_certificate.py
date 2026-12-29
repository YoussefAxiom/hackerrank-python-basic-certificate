import copy
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import verify_certificate  # noqa: E402

GOOD = {
    "certificate_id": "e6447a6cb055",
    "url": "https://www.hackerrank.com/certificates/e6447a6cb055",
    "issuer": "HackerRank",
    "title": "Python (Basic) Certificate",
    "skill": "python_basic",
    "holder": "Youssef Ahmed",
    "status": "earned",
    "status_raw": "test_passed",
    "score": 100,
    "completed_at": "2026-12-29",
    "source": "the certificate page, read on 29 December 2026",
}
NOW = datetime(2026, 12, 30, tzinfo=timezone.utc)


class CertificateTest(unittest.TestCase):
    def test_the_shipped_record_passes(self):
        self.assertEqual(verify_certificate.check(GOOD, NOW), [])

    def test_missing_field_is_reported(self):
        record = copy.deepcopy(GOOD)
        del record["skill"]
        self.assertIn("missing field: skill", verify_certificate.check(record, NOW))

    def test_url_that_does_not_carry_the_id_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, url="https://www.hackerrank.com/certificates/aaaaaaaaaaaa"), NOW)
        self.assertTrue(any("the url carries aaaaaaaaaaaa" in p for p in problems), problems)

    def test_non_hackerrank_url_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, url="https://example.com/certificates/e6447a6cb055"), NOW)
        self.assertTrue(any("not a HackerRank certificate url" in p for p in problems), problems)

    def test_status_other_than_earned_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, status="test_passed"), NOW)
        self.assertTrue(any("not an earned certificate" in p for p in problems), problems)

    def test_skill_with_a_space_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, skill="Python (Basic)"), NOW)
        self.assertTrue(any("should be the platform's slug" in p for p in problems), problems)

    def test_score_outside_percentage_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, score=-5), NOW)
        self.assertTrue(any("not an integer percentage" in p for p in problems), problems)

    def test_future_date_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, completed_at="2027-01-01"), NOW)
        self.assertTrue(any("in the future" in p for p in problems), problems)

    def test_bad_timestamp_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, completed_at="29/12/2026"), NOW)
        self.assertTrue(any("not an ISO date or timestamp" in p for p in problems), problems)

    def test_empty_source_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, source="  "), NOW)
        self.assertTrue(any("source is empty" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
