import hashlib
import typing
from dataclasses import dataclass

@dataclass(frozen=True)
class KnowledgeUnit:
    """Represents a unique unit of knowledge in the mesh."""
    id: int  # The 32-bit Hex code
    content: str
    metadata: typing.Dict[str, typing.Any]

class Registry:
    """
    The Registry manages the mapping between Knowledge Units (content) 
    and their 32-bit Hex codes using Deterministic Proximity Allocation (DPA).
    """
    def __init__(self, salt: str = "replica-net-default-salt"):
        self._salt = salt
        self._content_to_id: typing.Dict[str, int] = {}
        self._id_to_content: typing.Dict[int, str] = {}

    def _generate_dpa_code(self, content: str) -> int:
        """
        Deterministically generates a 32-bit integer from the content 
        using a salted SHA-256 hash.
        """
        hash_input = f"{self._salt}{content}".encode('utf-8')
        full_hash = hashlib.sha256(hash_input).digest()
        # Use the first 4 bytes (32 bits) of the hash
        # We use a positive integer for the Hex code
        code = int.from_bytes(full_hash[:4], byteorder='big')
        return code & 0xFFFFFFFF

    def register_unit(self, content: str) -> int:
        """Registers a piece of content and returns its Hex code."""
        if content in self._content_to_id:
            return self._content_to_id[content]
        
        code = self._generate_dpa_code(content)
        self._content_to_id[content] = code
        self._id_to_content[code] = content
        return code

    def get_unit_code(self, content: str) -> int:
        """Retrieves the Hex code for given content; returns -1 if not registered."""
        return self._content_to_id.get(content, -1)

    def get_content_by_code(self, code: int) -> typing.Optional[str]:
        """Retrieves the content associated with a Hex code; returns None if not found."""
        return self._id_to_content.get(code)

# Example Usage/Test
if __name__ == "__main__":
    reg = Registry()
    code = reg.register_unit("Example Knowledge")
    print(f"Registered Code: {code}")
    print(f"Verification: {reg.get_content_by_code(code)}")
