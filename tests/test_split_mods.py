import ast
import pathlib
import unittest

ROOT = pathlib.Path(__file__).parents[1]

def read_tree(filename):
    source = (ROOT / filename).read_text(encoding='utf-8')
    return source, ast.parse(source, filename=filename)

class SplitModBoundaryTests(unittest.TestCase):
    def test_enrollment_mod_contains_only_enrollment_hooks(self):
        source, tree = read_tree('automatic_university_enrollment.py')
        self.assertIn('tracker.enroll(', source)
        self.assertIn('AgingMixin.change_age', source)
        self.assertIn('Zone.do_zone_spin_up', source)
        for forbidden in ('AwayActionTracker', 'CareerBase', 'request_day_off', 'attend_work', 'create_and_apply_away_action', 'Mailbox'):
            self.assertNotIn(forbidden, source)

    def test_notes_mod_contains_only_notes_hook(self):
        source, tree = read_tree('automatic_university_take_notes.py')
        self.assertIn('CareerBase.start_tones', source)
        self.assertIn('create_and_apply_away_action(take_notes_tone)', source)
        for forbidden in ('AgingMixin', 'Zone.do_zone_spin_up', 'tracker.enroll(', 'request_day_off', 'attend_work', 'Mailbox'):
            self.assertNotIn(forbidden, source)

    def test_both_sources_are_valid_python(self):
        for filename in ('automatic_university_enrollment.py', 'automatic_university_take_notes.py'):
            source, _ = read_tree(filename)
            compile(source, filename, 'exec')

if __name__ == '__main__':
    unittest.main()
