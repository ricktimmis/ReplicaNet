import unittest
from src.l10_registry import Registry

class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.reg = Registry(salt="test-salt")

    def test_initialization(self):
        self.assertEqual(len(self.reg._content_to_id), 0)
        self.assertEqual(len(self.reg._id_to_content), 0)

    def test_register_unit_new(self):
        content = "Test Knowledge Unit"
        code = self.reg.register_unit(content)
        self.assertIsInstance(code, int)
        self.assertTrue(0 <= code <= 0xFFFFFFFF)
        self.assertEqual(self.reg.get_content_by_code(code), content)

    def test_register_unit_duplicate(self):
        content = "Duplicate Content"
        code1 = self.reg.register_unit(content)
        code2 = self.reg.register_unit(content)
        self.assertEqual(code1, code2)

    def test_get_unit_code_missing(self):
        self.assertEqual(self.reg.get_unit_code("Missing"), -1)

    def test_get_content_by_code_missing(self):
        # Ensure a code that definitely isn't assigned returns None
        self.assertIsNone(self.reg.get_content_by_code(0xDEADBEEF))

    def test_dpa_consistency(self):
        # Test that two different registry instances with same salt produce same code
        content = "Consistent Content"
        reg2 = Registry(salt="test-salt")
        code1 = self.reg.register_unit(content)
        code2 = reg2.register_unit(content)
        self.assertEqual(code1, code2)

if __name__ == "__main__":
    unittest.main()
