import unittest
from event_registration import Event

class TestEvent(unittest.TestCase):
    def test_register(self):
        e = Event("Workshop", 1)
        self.assertEqual(e.register("S1"), "Registered")
        self.assertEqual(e.register("S2"), "Seats Full")

if __name__ == "__main__":
    unittest.main()
