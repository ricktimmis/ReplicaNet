import unittest
from src.l11_lamport import LamportClock

class TestLamportClock(unittest.TestCase):
    def setUp(self):
        self.clock = LamportClock()

    def test_initial_time(self):
        self.assertEqual(self.clock.timestamp, 0)

    def test_tick(self):
        self.assertEqual(self.clock.tick(), 1)
        self.assertEqual(self.clock.tick(), 2)
        self.assertEqual(self.clock.timestamp, 2)

    def test_sync_greater(self):
        # Local time is 0, receive 5
        self.clock.sync(5)
        self.assertEqual(self.clock.timestamp, 6)

    def test_sync_smaller(self):
        # Local time is 10, receive 5
        self.clock.tick() # 1
        self.clock.tick() # 2 ... let's just set local to 10 manually via sync
        self.clock.sync(10)
        self.clock.sync(5)
        # Should stay at 11 (max(11, 5) + 1)
        self.assertEqual(self.clock.timestamp, 12)

    def test_concurrency(self):
        # Basic check that it handles sequential updates correctly
        # (Thread-safety is checked by the lock, but we check logic here)
        t1 = self.clock.tick()
        self.clock.sync(t1 + 10)
        t2 = self.clock.tick()
        self.assertTrue(t2 > (t1 + 10))

if __name__ == "__main__":
    unittest.main()
