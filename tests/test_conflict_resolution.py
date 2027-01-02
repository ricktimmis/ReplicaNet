import unittest
from src.l13_conflict_resolution import ConflictResolver, Proposal, TruthSource

class TestConflictResolution(unittest.TestCase):
    def setUp(self):
        self.resolver = ConflictResolver()

    def test_lexicon_wins_over_external(self):
        p1 = Proposal(content="Lexicon", source=TruthSource.LEXICON, timestamp=100, knowledge_code="A1")
        p2 = Proposal(content="External", source=TruthSource.EXTERNAL, timestamp=200, knowledge_code="A1")
        
        winner = self.resolver.resolve([p1, p2])
        self.assertEqual(winner.source, TruthSource.LEXICON)

    def test_higher_timestamp_wins_same_authority(self):
        p1 = Proposal(content="Old", source=TruthSource.EXTERNAL, timestamp=100, knowledge_code="A1")
        p2 = Proposal(content="New", source=TruthSource.EXTERNAL, timestamp=200, knowledge_code="A1")
        
        winner = self.resolver.resolve([p1, p2])
        self.assertEqual(winner.source, TruthSource.EXTERNAL)
        self.assertEqual(winner.timestamp, 200)

    def test_llm_weights_is_lowest(self):
        p1 = Proposal(content="Lexicon", source=TruthSource.LEXICON, timestamp=50, knowledge_code="A1")
        p2 = Proposal(content="LLM", source=TruthSource.LLM_WEIGHTS, timestamp=500, knowledge_code="A1")
        
        winner = self.resolver.resolve([p1, p2])
        self.assertEqual(winner.source, TruthSource.LEXICON)

    def test_empty_proposals(self):
        self.assertIsNone(self.resolver.resolve([]))

if __name__ == "__main__":
    unittest.main()
