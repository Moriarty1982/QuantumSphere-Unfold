import unittest
from unittest.mock import patch

from tools import issue_sync


class CommentRoundTests(unittest.TestCase):
    def test_future_number_formulations_do_not_count(self):
        bodies = [
            'Nächste freie Nummern: H725, k1000, v5-r239.',
            'Nächste freie Nummern weiter H725, k1000, v5-r239; kein H725 unilateral.',
            'Nächster Test H726/k1001/v5-r240.',
            'Next free numbers: H726, k1001, v5-r240.',
            'Next step: v5-r240.',
        ]
        for body in bodies:
            with self.subTest(body=body):
                self.assertEqual(issue_sync.comment_rounds(body), [])

    def test_reported_round_before_future_numbers_is_preserved(self):
        body = ('**Nachtrag, v5-r239.** H725 ist bearbeitet. '
                'Nächste freie Nummern: H726, k1001, v5-r240.')
        self.assertEqual(issue_sync.comment_rounds(body), [239])

    def test_issue_max_round_ignores_only_the_future_mention(self):
        bodies = [
            'Register-Nachtrag zu v5-r238. Nächste freie Nummern bleiben H725, k1000, v5-r239.',
            'Älterer Bericht zu v5-r237.',
        ]
        with patch.object(issue_sync, 'issue_bodies', return_value=bodies):
            self.assertEqual(issue_sync.issue_max_round(17, 'example/repo'), 238)

    def test_register_is_missing_round_despite_future_mention_elsewhere(self):
        rounds = {239: {'ops': {'OP1'}, 'lines': []}}

        def fake_max(issue, gh_repo):
            return 238 if issue == issue_sync.REGISTER_ISSUE else 239

        with patch.object(issue_sync, 'issue_max_round', side_effect=fake_max):
            self.assertEqual(
                issue_sync.missing_per_issue(rounds, 'example/repo'),
                {issue_sync.REGISTER_ISSUE: [239]},
            )


if __name__ == '__main__':
    unittest.main()
