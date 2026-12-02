import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build import contest_stage  # noqa: E402

ENTRY = '2026-11-25T18:00+09:00'
DOCS = '2026-11-27T12:00+09:00'


class BuildStageTest(unittest.TestCase):
    def test_boundaries_match_the_page_and_mcp(self):
        for stamp, stage in [('2026-11-25T17:59:59+09:00', 'open'),
                             ('2026-11-25T18:00:00+09:00', 'docs_only'),
                             ('2026-11-27T11:59:59+09:00', 'docs_only'),
                             ('2026-11-27T12:00:00+09:00', 'closed'),
                             ('2026-12-02T03:00:00+00:00', 'closed')]:
            with self.subTest(stamp=stamp):
                self.assertEqual(contest_stage(datetime.datetime.fromisoformat(stamp), ENTRY, DOCS), stage)


if __name__ == '__main__':
    unittest.main()
