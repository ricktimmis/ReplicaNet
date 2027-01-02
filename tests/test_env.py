import unittest
import os

class TestEnvironment(unittest.TestCase):
    def test_imports(self):
        # Verify that basic modules are importable
        self.assertTrue(os.path.exists('/'))

if __name__ == "__main__":
    unittest.main()
