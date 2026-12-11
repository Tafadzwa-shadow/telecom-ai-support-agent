import unittest
from engine import route

class TestRouting(unittest.TestCase):
    def test_slow(self): self.assertEqual(route('My internet is slow')[1][0]['id'], 'KB01')
    def test_signal(self): self.assertEqual(route('I have no signal')[1][0]['id'], 'KB02')
    def test_bundle(self): self.assertEqual(route('What weekly bundle is available?')[1][0]['id'], 'KB03')
    def test_billing(self): self.assertEqual(route('I was charged twice')[0], 'Escalation recommended')
    def test_unknown(self): self.assertEqual(route('What is the capital of France?')[0], 'Needs clarification')
    def test_followup(self): self.assertEqual(route('Still not working', 'slow internet')[0], 'Escalation recommended')

if __name__ == '__main__': unittest.main()
