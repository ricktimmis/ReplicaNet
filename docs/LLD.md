# Low-Level Design (LLD) - NetLexica Protocol

## 1. Logical Architecture: The Registry-Pipeline
The implementation follows a linear pipeline where the **Lexicon Registry** acts as the stateful source of truth, and the **Pipeline** handles the lifecycle of a Knowledge Unit from discovery to consensus.

### Lifecycle of a Knowledge Unit:
1.  **Identify:** Extract a concept from raw data (LLM inference).
2.  **Map:** Check against local Registry for a 32-bit Hex code.
3.  **Allocate/Update:** If missing, generate a code; if present, prepare a Delta.
4.  **Transmit:** Push Delta through the Abstract Transport Interface (ATI).
5.  **Converge:** Receive peer Deltas and update the local Registry.

---

## 2. Data Structures
### Lexicon Registry (Local Database)
Each node maintains a persistent local registry (e.g., SQLite or a NoSQL KV store).

| Field | Type | Description |
| :--- | :--- | :--- |
| `hex_code` | `uint32` | The primary identifier (NetLexica address). |
| `semantic_id` | `UUID` | The unique persistent identifier for the concept. |
| `concept_name` | `String` | Human-readable label for discovery. |
| `relationships`| `List[uint32]` | Graph edges (parent/child/related concepts). |
| `lamport_ts` | `int64` | Lamport Timestamp for ordering updates. |
| `status` | `Enum` | `Active`, `Deprecated`, `Proposed`. |

---

## 3. The Evolution Algorithm (Dynamic Lexicon)
To avoid a pre-populated dictionary, the Lexicon evolves via **Deterministic Proximity Allocation**.

### Code Allocation Strategy:
1.  **Hash Generation:** `Code = Truncate32(SHA256(concept_name + Project_Salt))`
2.  **Collision Handling:** If `Code` is occupied by a different `semantic_id`, the node iterates through a salt-offset until a free 32-bit slot is found.
3.  **Tie-Breaking:** In the event of simultaneous claims from two nodes, the entry with the lower **Lamport Timestamp** (or lower Node ID in a tie) is preserved.

### Delta Sync Mechanics:
Only the **Delta** (the change since the last synchronized Time Window) is transmitted over radio.
*   **Packet Structure:** `[Type(1b) | Timestamp(8b) | HexCode(4b) | SemanticID(16b) | Payload(Var)]`

---

## 4. Truth Hierarchy & Conflict Resolution
The system manages three layers of "knowledge" and resolves conflicts by prioritizing the mesh consensus.

### The Truth Hierarchy:
1.  **Mesh Consensus (Lexicon):** The "Body of Free Knowledge." This is the primary ground truth for the AI.
2.  **Proposed Knowledge (External):** New data discovered via `web_search` or `arxiv` extraction.
3.  **Parametric Weights (LLM):** The internal knowledge of the model weights.

### Conflict Resolution Logic:
*   **LLM vs. Lexicon:** The System Prompt instructs the LLM to prioritize Lexicon RAG context. If the LLM's training data contradicts the Lexicon, the Lexicon wins.
*   **Lexicon vs. New External Data:** 
    1.  **Discovery:** Klara identifies new data (e.g., a new ArXiv paper).
    2.  **Comparison:** The Delta Engine checks if the new data contradicts the local Lexicon.
    3.  **Proposal:** If a conflict is detected, Klara initiates a **Proposal Flow**.
    4.  **Human/Orchestrator Approval:** The user/orchestrator reviews the Delta.
    5.  **Commitment:** Upon approval, the Lexicon is updated, and a **Consensus Update** is broadcast to the mesh.

---

## 5. Abstract Transport Interface (ATI)
The ATI decouples the Packet Engine from physical drivers. It performs **Data Weight Analysis**:

*   **Weight < 128 bytes:** Route via **Radio Driver** (Immediate Broadcast).
*   **Weight > 128 bytes:** Route via **Internet Driver** (TCP/Websockets).
*   **Redundancy:** For critical "Master" updates, the ATI may dual-cast over both Internet and Radio (simultaneous propagation).
