# Project References

## Hardware & Protocol Research

### NoModem (Wi-Fi to 4G LTE Bridge)
- **Source:** [Tom's Hardware - NoModem Project](https://www.tomshardware.com/raspberry-pi/open-source-nomodem-turns-an-usd8-wi-fi-radio-into-a-4g-lte-radio-no-modem-or-sim-card-needed-passes-24-of-24-lab-tests)
- **Description:** An open-source project that repurposes a standard Wi-Fi radio to function as a 4G LTE radio. It operates without a modem or a SIM card, utilizing a Wi-Fi backhaul to replicate cellular behavior.
- **ReplicaNet Application:** 
    - **Sovereign Cellular:** Provides a way to create a private, cellular-grade mesh network that doesn't rely on traditional telecom infrastructure (modems, towers, or SIM cards).
    - **Middle-Layer Transport:** Fits into the **Abstract Transport Interface (ATI)** as a "Cellular-Lite" driver. It sits between the high-bandwidth **Internet Driver** and the ultra-low-bandwidth **Radio Driver**.
    - **Topology:** Enables high-density local meshes where traditional 27MHz radio might be noisy or restricted, while maintaining the "Body of Free Knowledge" offline-first principle.

### NetLexica Dictionary Foundations
- References to Oxford English Dictionary (OED) as the baseline for Tier 1 "Connective Tissue" encoding.
- Reference to technical domain-specific corpora for Tier 2 "Domain Clusters."

### Connectivity standards
- **LoRa / 27MHz CB:** Primary high-resilience, low-bandwidth transport.
- **CRDTs / Gossip:** Primary synchronization and consensus logic.

-- Updated by Klara AI for Specification Version 0.4 --
