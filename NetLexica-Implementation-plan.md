# NetLexica Implementation Plan

This document outlines the Test-Driven Development (TDD) roadmap for the NetLexica protocol. Each step is designed to be modular, verifiable, and testable before proceeding to the next layer of the stack.

## 🎯 Philosophy
- **Test-First:** No feature is added without an accompanying unit or integration test verifying the LLD logic.
- **Incremental Build:** We build the "Registry" first, then the "logic," then the "transmission."
- **Mock-Driven:** We will use mock drivers for early testing and only move to real hardware (Radio) in the final phase.

---

## 🛠 Development Roadmap

### Phase 1: Foundation & Lexicon Registry
*Goal: Establish the persistent state and the ability to store/retrieve knowledge units.*

- [ ] #18 **1.1 Environment Setup**
    - [ ] Initialize `ReplicaNet` directory structure.
    - [ ] Setup Python virtual environment and base dependencies.
    - [ ] Create the project root `tests/` directory.
- [ ] #10 **1.2 Registry Core**
    - [ ] Create `Registry` class to manage `lexicon_registry.db`.
    - [ ] **Test:** Verify CRUD operations for a single `KnowledgeUnit`.
    - [ ] **Test:** Verify that `semantic_id` and `hex_code` remain immutable once committed.
- [ ] #3 **1.3 Concept Mapping Logic**
    - [ ] Implement the "Proximity Allocation" algorithm (SHA256 Hash + Salt).
    - [ ] **Test:** Verify that new concepts generate unique 32-bit Hex codes.
    - [ ] **Test:** Verify collision handling (salt-offset iteration).

### Phase 2: The "Brain" (Logic & Evolution)
*Goal: Implement the logic for merging data and managing state.*

- [ ] #11 **2.1 Lamport Timestamp Implementation**
    - [ ] Implement the `update_timestamp` logic for concurrent updates.
    - [ ] **Test:** Verify that higher/newer timestamps override older ones in the Registry.
- [ ] #12 **2.2 Delta Engine**
    - [ ] Create `DeltaEngine` to compare "Current State" vs "Intended Update."
    - [ ] Implement the logic to generate [ADD, UPDATE, DELETE] commands.
    - [ ] **Test:** Verify that only changed fields are included in a Delta.
- [ ] #13 **2.3 Conflict Resolution Pipeline**
    - [ ] Implement the "Truth Hierarchy" logic (Lexicon > External > LLM).
    - [ ] **Test:** Verify that an LLM prompt effectively defers to a Lexicon-provided fact.

### Phase 3: The Packet Engine (Serialization)
*Goal: Convert internal logic into transmittable bytes.*

- [ ] #14 **3.1 Encoder/Decoder**
    - [ ] Implement [Type | Timestamp | Code | ID | Payload] frame serialization.
    - [ ] **Test:** Verify that a Delta object can be serialized to a byte array and reconstructed perfectly.
- [ ] #14 **3.2 Network Consistency Checks**
    - [ ] Implement Checksum/Hash verification for every packet.
    - [ ] **Test:** Verify that corrupted packets are caught and discarded/requested for retransmit.
- [ ] #4 **3.3 Time Window / Beacon Logic**
    - [ ] Implement the "Beacon" sync to align node clocks/timestamps.

### Phase 4: Abstract Transport Interface (ATI)
*Goal: Route packets based on data weight.*

- [ ] #15 **4.1 Routing Dispatcher**
    - [ ] Create the `ATI` class to inspect `DataWeight`.
    - [ ] Implement Routing Rules (Internet vs. Radio thresholds).
    - [ ] **Test:** Verify that small Deltas are routed to Radio and large payloads to Internet.
- [ ] #16 **4.2 Mock Drivers**
    - [ ] Create a `MockInternetDriver` (simulated TCP).
    - [ ] Create a `MockRadioDriver` (simulated serial broadcast).
    - [ ] **Test:** Verify a full cycle from `DeltaEngine` $\rightarrow$ `ATI` $\rightarrow$ `MockDriver`.

### Phase 5: Hardware & Integration
*Goal: Connect to real hardware and the Klara/Evie personas.*

- [ ] #5, #6, #2 **5.1 Physical Drivers**
    - [ ] Implement `InternetDriver` (Real TCP/Websockets).
    - [ ] Implement `RadioDriver` (Real 27MHz/LoRa serial).
    - [ ] **Test:** Verification of raw packet transmission over actual hardware.
- [ ] #7 **5.2 Persona Integration**
    - [ ] Integrate `klara-net` / `evie-net` with the `Registry` query system.
    - [ ] **Test:** Verify that Klara's RAG output changes based on Lexicon updates.
- [ ] #17 **5.3 Final Mesh Sync**
    - [ ] End-to-end test with two nodes syncing a "Fusion" knowledge update via Radio.

---

## 📜 Progress Tracker
- **Current Phase:** [Pending]
- **Last Verified Step:** None
- **Blockers:** None
