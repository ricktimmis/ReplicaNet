import typing
from dataclasses import dataclass
from enum import Enum

@dataclass
class Proposal:
    """A proposed update to a Knowledge Unit."""
    content: typing.Any
    source: TruthSource
    timestamp: int
    knowledge_code: str  # The 32-bit Hex code

class TruthSource(Enum):
    LEXICON = 1
    EXTERNAL = 2
    LLM_WEIGHTS = 3
    UNKNOWN = 4

class ConflictResolver:
    """
    Enforces the Truth Hierarchy of the NetLexica protocol.
    Hierarchy: Lexicon > External > LLM Weights.
    """
    def __init__(self):
        # The hierarchy order (lower index = higher authority)
        self.hierarchy = [TruthSource.LEXICON, TruthSource.EXTERNAL, TruthSource.LLM_WEIGHTS]

    def resolve(self, proposals: typing.List[Proposal]) -> typing.Optional[Proposal]:
        """
        Determines the winning Proposal from a list of conflicting updates.
        """
        if not proposals:
            return None
        
        best_proposal = proposals[0]
        
        for i in range(1, len(proposals)):
            current = proposals[i]
            
            best_idx = self.hierarchy.index(best_proposal.source) if best_proposal.source in self.hierarchy else 99
            current_idx = self.hierarchy.index(current.source) if current.source in self.hierarchy else 99
            
            if current_idx < best_idx:
                best_proposal = current
            elif current_idx == best_idx:
                if current.timestamp > best_proposal.timestamp:
                    best_proposal = current
                    
        return best_proposal

if __name__ == "__main__":
    resolver = ConflictResolver()
    # Example: Lexicon update vs External update
    p1 = Proposal(content="Lexicon", source=TruthSource.LEXICON, timestamp=100, knowledge_code="A1")
    p2 = Proposal(content="External", source=TruthSource.EXTERNAL, timestamp=200, knowledge_code="A1")
    
    winner = resolver.resolve([p1, p2])
    print(f"Winner: {winner.source} - {winner.content}")
