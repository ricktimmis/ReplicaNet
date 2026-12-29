# NetLexica Protocol Specification (v0.1 - Draft)

## Overview
NetLexica is the primary communication and state-synchronization protocol for the **ReplicaNet (R2N)** mesh. It is designed to solve the fundamental conflict between **Knowledge Density** (the need for high-fidelity AI context) and **Transport Constraints** (the reality of low-bandwidth radio frequencies like 27MHz CB and LoRa).

Instead of transmitting raw text files, NetLexica transmits a **Lexicon-mapped Hex stream**. It treats the "Body of Free Knowledge" as a synchronized graph of semantic units rather than a collection of static documents.

---

## Comparative Analysis: NetLexica vs. Standard Compression

To justify the shift from standard file delivery to a semantic protocol, we compare their performance on a standard Wikipedia-style technical summary (e.g., "Nuclear Fusion").

| Metric | Compressed Zip (Lossless) | NetLexica (Semantic Mapping) |
| :--- | :--- | :--- |
| **Data Model** | Linear Text (Bytes) | Semantic Units (32-bit Hex) |
| **Payload (Full)** | ~2,500 bytes | ~1,200 bytes |
| **Payload (Delta)** | ~250–500 bytes | **~8–16 bytes** |
| **Redundancy** | Removed via Lempel-Ziv | Eliminated via Lexicon Mapping |
| **Ideal Transport** | High-Bandwidth (Internet) | Low-Bandwidth (Radio/LoRa) |
| **Primary Strength** | Preservation of original source. | **Stateful Convergence.** |

**Conclusion:** While Zip is sufficient for initial "Seed" downloads, NetLexica is mandatory for **Delta Sync** over radio. NetLexica reduces the "Data Weight" of updates by >90% by isolating the change to specific semantic coordinates in the knowledge graph.

---

## Rationale for 32-bit Hex Mapping

The choice of a 32-bit (4-byte) instruction set was selected based on the following "Sweet Spot" analysis:

1.  **Address Space:** A 32-bit space provides over 4.2 billion unique identifiers. This is more than sufficient to map every distinct concept, modifier, and state declaration in a comprehensive human knowledge corpus.
2.  **Bandwidth Efficiency:** On LoRa/CB, 4 bytes is a highly efficient "atom." It is significantly lighter than 64-bit integers while providing much higher granularity than 16-bit codes (which would limit the lexicon to 65,536 entries, potentially causing collisions in complex domains).
3.  **Hardware Alignment:** 32-bit operations are native to standard processor architectures, ensuring that the **Packet Engine** can perform serialization and "Lexicalization" with minimal CPU overhead.

---

## High-Level Design (HLD) Pattern

The NetLexica protocol follows a **Layered Pipeline Architecture** to decouple the intention of the intelligence from the reality of the radio waves.

### 1. Component Architecture
*   **Lexicon Registry:** A versioned, content-addressable dictionary of Knowledge Units. Each entry maps a unique semantic concept to a 32-bit Hex code.
*   **Semantic Interpreter (Intelligence Layer):** The entry point (Klara/Evie). It receives user intent and identifies which "Knowledge Units" need to be updated or queried.
*   **Delta Engine (Mesh Logic):** Compares the current local mirror against the requested change. It generates a "Semantic Patch" consisting only of the changed Hex codes.
*   **Packet Engine:** The serialization layer. It wraps Hex codes into NetLexical-compliant packets, including Time Window beacons and checksums.
*   **Abstract Transport Interface (ATI):** The "Bus" that determines the optimal path based on **Data Weight** and **Channel Affinity**.
*   **Transport Drivers:** The physical implementations (Internet, 27MHz CB, LoRa).

### 2. Data Flow: "The Knowledge Delta"
1.  **Input:** A change is detected in the local Knowledge Corpus.
2.  **Identification:** The **Delta Engine** identifies the specific 32-bit Hex codes affected by the change.
3.  **Encoding:** The **Packet Engine** packs these codes into a minimal transmission frame.
4.  **Routing:** The **ATI** identifies the change as a "Low-Weight Delta" and selects the **Radio Driver**.
5.  **Propagation:** The **Radio Driver** broadcasts the hex-packet.
6.  **Convergence:** Peer nodes receive the frame, use the **Time Window** to verify the version, and update their local mirrors.

---

## Implementation Design Pattern: "Registry-Pipeline"
We will implement NetLexica using a **Registry-Pipeline** pattern:
*   **Registry:** A singleton-style service managing the Lexicon and CIDs.
*   **Pipeline:** A series of functional transforms: `IdentifyDelta` $\rightarrow$ `MapToLexicon` $\rightarrow$ `FramePacket` $\rightarrow$ `Transmit`.
*   **State Management:** Use **CRDTs** (Conflict-free Replicated Data Types) within the Mesh Logic to ensure that even if packets arrive out of order over radio, the local mirror eventually converges to the correct state.
