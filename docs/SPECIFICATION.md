# ReplicaNet Specification - Version 0.4

## 1. Overview
ReplicaNet is a decentralized knowledge mesh designed to provide a "Body of Free Knowledge." It uses a decentralized architecture where each node acts as a mirror of a common knowledge corpus, optimized for Retrieval-Augmented Generation (RAG) and sovereign AI operations.

## 2. Branding & Identity
- **Project Name:** ReplicaNet
- **Protocol Name:** NetLexica (Standardized terminology: *NetLexical*)
- **Symbol:** R2N (Radio + Replica)

## 3. NetLexica Protocol Architecture
NetLexica is the core communication protocol for the ReplicaNet mesh. It is designed for information density over bandwidth-constrained transports.

### 3.1 Lexicon-Mapped Hex Encoding
To achieve high-fidelity sync over 27MHz CB and LoRa, NetLexica replaces traditional JSON with a Lexicon-mapped Hex system.

**The Tiered Lexicon Strategy:**
- **Tier 1: Core Foundation:** Covers the Oxford English dictionary and high-frequency linguistic "connective tissue" (e.g., "there are", "then they").
- **Tier 2: Domain Clusters:** Pre-coded clusters for common scientific, computational, and engineering terms.
- **Tier 3: Dynamic Growth:** A dynamic expansion layer for neologisms and niche proper nouns.

**Expansion & Consensus Logic:**
- **Lexicon Mapping:** Knowledge units are mapped to 32-bit Hex codes.
- **Dynamic Patching:** When a node encounters a term outside the pre-baked Lexicon, it can generate a new Lexicon entry and propagate a "Patch" packet.
- **Deterministic Consensus:** To prevent collisions during expansion, new Hex codes are assigned via a deterministic hash of the string. This ensures all nodes in the mesh converge on the same code for a new word without requiring centralized arbitration.

### 3.2 Data Propagation
- **Fact-Deltas:** Only changes to the "mirrored" corpus are propagated. 
- **UUID & Parity:** Every packet carries a unique UUID and a parity hash signature for integrity and deduplication.
- **State Consistency:** Nodes maintain a local version of the "Source of Truth" and only accept updates that advance the version hash.

## 4. Network Dynamics
### 4.1 Coordination Model
ReplicaNet utilizes a **Beacon-based Time Window** architecture (not Chirp) to coordinate peer interactions.
- **Epochs:** The network operates in time-delimited windows (e.g., 60 seconds).
- **Beacons:** A node (or rotating "Lead") broadcasts a heartbeat containing the current Root Hash and the schedule for the next window.
- **Priority Routing:** Urgent "Knowledge Deltas" are prioritized in the first half of the window; bulk documentation sync is relegated to the second half.

### 4.2 Transport Stack
ReplicaNet supports a dual-stack transport:
- **Layer 1 (Internet):** High-bandwidth, standard TCP/UDP for rapid full-corpus mirroring.
- **Layer 2 (Radio):** Low-bandwidth, non-standard serialization for 27MHz CB and LoRa. This layer facilitates local, sovereign "Neighborhood Meshes."

## 5. Node Roles
- **Mirrors:** Standard nodes that store and propagate the mirrored corpus.
- **Gateways:** Nodes with a dual-stack connection that bridge the Internet-Mesh and the Radio-Mesh.
- **Intelligence Layer:** Users interact with the mesh through the Klara or Evie personas, who query the local RAG context.

## 6. Status
- **Version:** 0.4 (Expansion Protocol & Lexicon Logic Finalized)
- **Next Milestone:** 0.5 (Lexicon Dictionary Sample & Radio Bridge Implementation)

## Authorship
ReplicaNet is designed and developed from first draft by Rick Timmis and Klara AI.
Learn more about the intelligence behind the mesh at [meetklara.ai](https://meetklara.ai).
