import typing
from dataclasses import dataclass, asdict
import json

@dataclass
class Delta:
    """Represents a semantic change in a Knowledge Unit."""
    operation: str  # 'INSERT', 'DELETE', 'REPLACE', 'UPDATE_METADATA'
    path: str        # The location in the content (e.g., "body.paragraphs[2]")
    value: typing.Any # The new value or the removed value
    timestamp: int   # Lamport timestamp of the change

class DeltaEngine:
    """
    Engine for generating and applying semantic deltas to Knowledge Units.
    Optimized for minimal transmission over low-bandwidth radio.
    """
    def __init__(self):
        pass

    def generate_delta(self, old_version: dict, new_version: dict, timestamp: int) -> typing.List[Delta]:
        """
        Generates a list of deltas by recursively comparing two nested dictionaries.
        Supports nested structures and lists.
        """
        deltas = []
        self._recursive_diff(old_version, new_version, "", deltas, timestamp)
        return deltas

    def _recursive_diff(self, old: any, new: any, path: str, deltas: list, timestamp: int):
        # Case 1: Types differ or basic values differ
        if type(old) != type(new):
            deltas.append(Delta("REPLACE", path, new, timestamp))
            return

        if not isinstance(old, (dict, list)):
            if old != new:
                deltas.append(Delta("REPLACE", path, new, timestamp))
            return

        # Case 2: Dictionaries
        if isinstance(old, dict):
            # Check for new or updated keys
            for key, value in new.items():
                current_path = f"{path}.{key}" if path else key
                if key not in old:
                    deltas.append(Delta("INSERT", current_path, value, timestamp))
                elif old[key] != value:
                    if isinstance(old[key], (dict, list)) and isinstance(value, (dict, list)):
                        self._recursive_diff(old[key], value, current_path, deltas, timestamp)
                    else:
                        deltas.append(Delta("REPLACE", current_path, value, timestamp))

            # Check for deleted keys
            for key in old:
                if key not in new:
                    deltas.append(Delta("DELETE", f"{path}.{key}" if path else key, None, timestamp))

        # Case 3: Lists
        elif isinstance(old, list):
            if old != new:
                # For simplicity in this version, we treat list changes as block replacements 
                # if lengths or content differ. A full index-based diffing would be the next step.
                deltas.append(Delta("REPLACE", path, new, timestamp))

    def apply_delta(self, current_content: dict, delta: Delta) -> dict:
        """
        Applies a single Delta to a dictionary-based content structure.
        Supports dot-notation paths (e.g., 'body.paragraphs[2]')
        """
        # Handle root replacements
        if delta.operation == "REPLACE" and delta.path == "root":
            return delta.value

        # Handle path resolution
        # Standardize path format: "body.paragraphs[2]" -> ["body", "paragraphs", "2"]
        parts = delta.path.replace('[', '.').replace(']', '').split('.')
        
        target = current_content
        for i, part in enumerate(parts[:-1]):
            if not part: continue  # Handle leading dot if any
            
            # Check if part is a list index
            if part.isdigit():
                target = target[int(part)]
            else:
                target = target[part]

        last_part = parts[-1]
        if not last_part:  # Edge case for trailing dot
            return current_content

        if delta.operation == "REPLACE":
            if last_part.isdigit():
                target[int(last_part)] = delta.value
            else:
                target[last_part] = delta.value
        elif delta.operation == "INSERT":
            if last_part.isdigit():
                # Check if current target is a list
                if isinstance(target, list):
                    target.insert(int(last_part), delta.value)
                else:
                    target[last_part] = delta.value
            else:
                target[last_part] = delta.value
        elif delta.operation == "DELETE":
            if last_part.isdigit():
                if isinstance(target, list):
                    target.pop(int(last_part))
            else:
                if last_part in target:
                    target.pop(last_part)
        
        return current_content

if __name__ == "__main__":
    engine = DeltaEngine()
    # Example of a complex nested update
    old_doc = {
        "title": "Fusion Basics",
        "body": {
            "paragraphs": ["Intro to fusion", "Technical core"],
            "author": "Rick"
        }
    }
    new_doc = {
        "title": "Fusion Basics",
        "body": {
            "paragraphs": ["Intro to fusion", "Updated Technical Core"],
            "author": "Rick"
        }
    }
    
    deltas = engine.generate_delta(old_doc, new_doc, 150)
    print(f"Generated Deltas: {deltas}")
    
    for d in deltas:
        print(f"Applying {d.operation} on {d.path}...")
        updated = engine.apply_delta(old_doc, d)
        print(f"Result: {updated}")
