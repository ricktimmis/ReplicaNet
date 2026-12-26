# ReplicaNet - High-Level Design (HLD)

## 1. System Overview
ReplicaNet is a decentralized "Internet of Information" built on a multi-layered architecture that separates **Intelligence**, **Protocol Logic**, and **Physical Transport**. This separation allows the network to remain transport-agnostic and highly scalable.

## 2. Layered Architecture

### 2.1 Intelligence Layer (Klara/Evie)
*   **Function:** Local RAG (Retrieval-Augmented Generation) context management.
*   **Role:** The persona interacts with the "Body of Knowledge" provided by the local mirror. It handles high-level intent, query formulation, and reasoning.

### 2.2 Mesh Logic Layer (The "Brain" of the Network)
*   **Function:** Manages states, consistency, and coordination.
*   **Core Components:**
    *   **CRDTs:** For conflict-free data synchronization.
    *   **Gossip Protocol:** For peer-to-peer information propagation.
    *   **Time Windows/Beacons:** For coordinating synchronization without a central clock or server.
    *   **Content Addressing:** Borrowing from **IPFS**, every piece of knowledge is identified by a unique Content Identifier (CID) based on its hash.

### 2.3 Packet Engine (NetLexica)
*   **Function:** Serialization and "Lexicalization" of knowledge.
*   **Components:**
    *   **Lexicon Mapping:** Converts human language into 32-bit Hex codes.
    *   **Delta Compression:** Only sends the changes (deltas) between knowledge states.
    *   **Dynamic Expansion:** Allows the network to "learn" new terms and propagate them as patches.

### 2.4 Abstract Transport Interface (ATI)
*   **Function:** The "Bus" that decouples the Packet Engine from the network.
*   **Logic:** The Mesh Logic Layer sends a "Transmission Request" to the ATI. The ATI determines the best route based on:
    *   **Data Weight:** (e.g., Full dump vs. tiny delta)
    *   **Channel Affinity:** (e.g., Internet-active, Radio-only, or Multi-channel redundant)
    *   **Node Availability:** (Current state of peer connections)

### 2.5 Transport Drivers (Pluggable)
*   **Internet Driver:** Standard TCP/UDP/Websockets for full-speed syncing.
*   **Radio Driver:** Serialized data over 27MHz CB or LoRa.
*   **Future Drivers:** Satellite, Bluetooth, or Mesh-WiFi modules.

## 3. Influences & Design Philosophy
*   **Freenet Philosophy:** Adopted "Store-and-Forward" and "hop-based" routing to ensure that data can navigate a moving mesh of peers.
*   **IPFS Philosophy:** Content-addressable storage ensures that "Truth" is verified by the data itself, not by the node sending it.
*   **Token-Parity:** The Lexicon is designed to align with LLM tokenization, ensuring that the distance between concepts in the mesh mirrors their semantic distance in the AI's latent space.

## 4. Data Flow Example: Adding a Knowledge Delta
1.  **Input:** A user adds a new piece of documentation to a node.
2.  **Processing:** The **Intelligence Layer** validates the content; the **Mesh Logic** detects the delta.
3.  **Encoding:** The **Packet Engine** maps the new info to its Hex representation.
4.  **Routing:** The **ATI** sees a "Low-Weight Delta" and queues it for the **Radio Driver**.
5.  **Propagation:** The **Radio Driver** broadcasts the hex-packet over 27MHz; neighboring nodes receive it, verify the CID, and update their local mirror.
