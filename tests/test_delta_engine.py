import unittest
from src.l12_delta_engine import DeltaEngine, Delta

class TestDeltaEngineRecursive(unittest.TestCase):
    def setUp(self):
        self.engine = DeltaEngine()

    def test_no_change_delta(self):
        content = {"title": "Knowledge"}
        deltas = self.engine.generate_delta(content, content, 1)
        self.assertEqual(len(deltas), 0)

    def test_nested_dictionary_replacement(self):
        old = {"meta": {"id": 1, "author": "Rick"}, "content": "hi"}
        new = {"meta": {"id": 1, "author": "Klara"}, "content": "hi"}
        deltas = self.engine.generate_delta(old, new, 100)
        
        # Expecting a replacement on meta.author
        self.assertTrue(any(d.path == "meta.author" and d.value == "Klara" for d in deltas))
        
        # Test applying the delta
        for d in deltas:
            self.engine.apply_delta(old, d)
        
        self.assertEqual(old["meta"]["author"], "Klara")

    def test_nested_list_replacement(self):
        # Note: Our current implementation treats list changes as block replacements 
        # if lengths or content differ.
        old = {"items": [1, 2, 3]}
        new = {"items": [1, 2, 4]}
        deltas = self.engine.generate_delta(old, new, 100)
        
        self.assertTrue(any(d.path == "items" and d.value == [1, 2, 4] for d in deltas))
        
        for d in deltas:
            self.engine.apply_delta(old, d)
        
        self.assertEqual(old["items"], [1, 2, 4])

    def test_insertion(self):
        old = {"data": {"a": 1}}
        new = {"data": {"a": 1, "b": 2}}
        deltas = self.engine.generate_delta(old, new, 100)
        
        self.assertTrue(any(d.operation == "INSERT" and d.path == "data.b" and d.value == 2 for d in deltas))
        
        for d in deltas:
            self.engine.apply_delta(old, d)
            
        self.assertEqual(old["data"]["b"], 2)

    def test_deletion(self):
        old = {"data": {"a": 1, "b": 2}}
        new = {"data": {"a": 1}}
        deltas = self.engine.generate_delta(old, new, 100)
        
        self.assertTrue(any(d.operation == "DELETE" and d.path == "data.b" for d in deltas))
        
        for d in deltas:
            self.engine.apply_delta(old, d)
            
        self.assertNotIn("b", old["data"])

if __name__ == "__main__":
    unittest.main()
