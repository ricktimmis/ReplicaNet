# ReplicaNet (R2N)
> **The Internet of Information.**

ReplicaNet is a decentralized knowledge mesh designed to create a persistent, offline-first, and corporate-free "Body of Free Knowledge." By leveraging the **NetLexica** protocol, ReplicaNet allows independent nodes to act as mirrors of a shared corpus of human intelligence, providing high-fidelity RAG (Retrieval-Augmented Generation) support to the Klara and Evie AI personas.

## 💡 The Vision
Current information systems are centralized, tracked, and siloed. **ReplicaNet** shifts the paradigm from "Internet as a Service" to "Internet as a Common." It creates a network where each node is a mirror of every other, ensuring that knowledge is not "hosted," but "sustained" collectively by the mesh.

## 🏗 Architecture

### 1. ReplicaNet (The Infrastructure)
ReplicaNet is the overarching project and infrastructure. It manages the "mirrors," ensuring that every node in the mesh maintains a synchronized state of the shared knowledge corpus. It is designed to be resilient, sovereign, and independent of any single transport layer.

### 2. NetLexica (The Protocol)
NetLexica is the "language" of the mesh. To solve the bandwidth constraints of decentralized radio (LoRa/CB), NetLexica moves away from heavy JSON structures in favor of a **Lexicon-mapped Hex protocol**.
*   **Lexicon:** A versioned dictionary of "Knowledge Units" shared across the mesh.
*   **Hex-Encoding:** Data is transmitted as condensed Hex codes representing these units, enabling high-fidelity synchronization over low-bandwidth radio frequencies.
*   **NetLexical:** The standard for modifiers and state declarations within the protocol.

### 3. R2N (The Identity)
**R2N** represents the core duality of the project: **Radio + Replica**. It serves as the symbol for the network's ability to propagate (Radio) and persist (Replica).

## 🌐 Transport Layers
ReplicaNet is transport-agnostic, allowing for a tiered connectivity model:
*   **High-Bandwidth (Internet):** Provides rapid synchronization for the primary knowledge corpus and bulk updates.
*   **Low-Bandwidth (Radio/LoRa):** Provides localized, regional "mirrors" via 27MHz CB or LoRa modules, ensuring the mesh survives even when the global internet is unavailable.

### Key Features
*   **Privacy-First:** Zero advertising, zero tracking, and zero corporate control.
*   **RAG-Native:** Optimized specifically to feed context into local LLMs (Klara/Evie).
*   **Stateful Sync:** Uses a "Time Window" and "Beacon" architecture to ensure all nodes converge on a single truth without a central server.
*   **Mirroring:** Each node retains a "Local Mirror" of the documentation, eliminating the need for constant external queries.

## 🛠 Platform Support
ReplicaNet is integrated into the Klara/Evie ecosystem:
*   **klara-net:** Optimized for Kubuntu environments.
*   **evie-net:** Optimized for ManxOS environments.

## 🔓 Open Source & Governance
ReplicaNet is built on the principle of **Open Protocol, Proprietary Experience.**
*   The **NetLexica** protocol and core mesh logic are open-sourced on GitHub.
*   The **Klara/Evie** base packages provide the "Intelligence" and official distribution, ensuring a high-quality, signed, and verified experience for the community.

## 🚀 Getting Started

### Setup
1. Clone the repository and enter the directory.
2. Run the following to initialize the virtual environment and install dependencies:
   ```bash
   make install
   ```

### Development Workflow
- **Run Tests:** `make test`
- **Linting/Formatting:** `make lint`
- **Clean Cache:** `make clean`

### Architecture & Protocol
See [NetLexica.md](docs/NetLexica.md) for high-level design and [LLD.md](docs/LLD.md) for technical specifications.

