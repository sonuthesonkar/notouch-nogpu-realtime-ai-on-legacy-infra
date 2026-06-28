![Indepenent Applied Research](https://img.shields.io/badge/Research-Independent_Applied-blue?logo=pytorch&logoColor=white&style=flat-square)
![Open for Collaborations](https://img.shields.io/badge/Collaborations-Open-9966cc?logo=github&logoColor=white&style=flat-square)
![Open for Research Grants](https://img.shields.io/badge/Grants-Open_for_Research-ffbf00?logo=handshake&logoColor=white&style=flat-square)
![MIT License](https://shields.io/badge/License-MIT-green?logo=opensourceinitiative&logocolor=white&style=flat-square)

# No-Touch No-GPU Real-Time AI on Legacy Infrastructure (`notouch-nogpu-realtime-ai-on-legacy-infra`)

A production-grade algorithmic simulation prototype proving how high-throughput legacy systems (Telecom O-RAN and Finance HFT) can be retrofitted with **real-time AI anomaly detection and deterministic, closed-loop countermeasures** with **zero modifications to the existing production stack** and **zero dependency on GPU/HBM hardware**.

By leveraging passive Network Load Balancing (NLB) mirror ports, live traffic is captured at wire-speed and injected directly into a parallel, cache-coherent CPU pipeline (**CXL 3.1 + Ultra Ethernet Transport**). This completely bypasses OS network stack overheads and memory bus bottlenecks, delivering sub-microsecond AI processing. 

Crucially, application-layer control overheads (such as gRPC/HTTP) are completely eliminated by dispatching remediation actions over **line-rate, hardware-encrypted Layer 2 MACsec packets** to a dedicated COTS Gateway. This gateway decrypts the frame at wire speed and interacts directly with the legacy infrastructure via a low-level **Hardware Abstraction Layer (HAL)**—ensuring the entire closed-loop detection and mitigation cycle remains entirely in hardware and bounded under microsecond limits.

---

## Core System Architecture

This architecture bypasses standard operating system networking boundaries and vendor-locked accelerators via 6 COTs hardware-accelerated pillars:

1. **Zero-Copy Ingestion**: Line-rate packet capture mirroring utilizing DPDK/SmartNIC ring abstractions.

2. **CXL Cache Injection**: Pushing mirrored data arrays via cache-coherent links directly to CPU L3 cache, completely bypassing system RAM buses.

3. **Accelerator-Free Training (CXL Memory Pool)**: Eliminates GPU/HBM dependency by using a high-clock CPU cluster mapped to a **CXL Hub Shared Memory Pool**. This enables multi-node, non-blocking asynchronous training updates with zero host-to-device copy overhead.

4. **Scale-Out UET Fabric**: Interconnecting the ingestion pipeline and the training cluster via an **Ultra Ethernet Transport (UET)** fabric, providing reliable packet delivery optimized for high-performance AI data synchronization without proprietary fabric lock-in.

5. **Line-Rate L2 MACsec Control**: Unidirectional, hardware-encrypted link-layer command dispatching that eliminates L4–L7 protocol serialization overhead and OS jitter.

6. **Hardware Abstraction Layer (HAL)**: Direct, bare-metal physical interfaces (such as FPGA register writes, BMC IPMI pins, or hardware port isolation lanes) mapping control actions to legacy assets instantly.

<p align="center">
      <img src="mmd/ai-on-legacy-infra-v4.svg" width="80%" alt="No-touch No-GPU Real-Time AI Architecture for Legacy Infra">
      <br>
      <a href="mmd/ai-on-legacy-infra-v4.mmd">Download mmd file for this architecture</a>
</p>

---

## Targeted Industrial Sectors

This architecture is built explicitly for sectors requiring deterministic, sub-microsecond bridging of high-velocity data streams with closed-loop remediation:

### 1. Telecom (Open RAN)

* **Objective**: Intercept and neutralize real-time RIC control loop attacks.

* **Ingestion Profile**: 9000-byte Jumbo frames (O-RAN Fronthaul user-plane traffic).

* **Automated Mitigation**: Link-layer port shutdown on the physical interface connecting the compromised `E2_Node`.

* **The Problem & Solution**: Standard Near-RT RIC platforms handle anomalies over software-layer messaging (E2AP over SCTP/IP). If an xApp is compromised and floods the network, software-based reconnects fail due to stack exhaustion. This architecture bypasses the broken software stack. Upon anomaly detection, it dispatches a raw Layer 2 MACsec packet to a COTS Gateway, which acts through a Hardware Abstraction Layer (HAL) to instantly cut the physical link-layer transmission line—silencing the attack without interrupting radio user-plane subscriber traffic.

```
================================================================
🚀 Launching CXL & UEC In-Line Pipeline Architecture Prototype
🎯 Target Profile: TELECOM_ORAN
================================================================
[Orchestrator] Active simulation runtime executing for 8 seconds...
[Legacy Node] Initializing mirrored output stream for telecom_oran...
[Digital Twin] Digital Twin tracking synchronized via shared memory mapping.
[SmartNIC Ingestion] DPDK Core initialised. Enforcing Hardware-Level Header Stripping...
[Scale-Out Trainer] Listening to UEC Fabric shared memory pools...
[Inference Engine] Unified Silicon-Hardened Emulator Active [HARD_ISOLATE_COMPROMISED_E2_TERMINATION_PORT].
⚠️ [Silicon Offload Active] Inference: 4.49μs | Combined Action Total: 6.46μs.
🔒 [COMPLIANCE LEDGER COMMITTED] Event securely chained to disk inside 'audit\compliance_telecom_oran_audit_ledger.log'
🚨 [MACsec L2 -> HAL]->[LEGACY NODE CRITICAL ACK] Countermeasure triggered: HARD_ISOLATE_COMPROMISED_E2_TERMINATION_PORT
```
<p align="center">
      <image src="benchmarks\standardized_viability_telecom_oran.png" width="90%" alt="Standardized Architectural Compliance Analysis - Simulation [Profile Type: Telecom_ORAN]">
</p>

### 2. Quantitative Finance (High-Frequency Trading)

* **Objective**: Intercept and neutralize predatory market manipulation algorithms (e.g., spoofing liquidity drops).

* **Ingestion Profile**: Ultra-dense, 64-byte market data ticks.

* **Automated Mitigation**: Real-time Layer 2 MACsec packet broadcast to an exchange gateway to instantly purge outstanding order-book risk.

* **The Problem & Solution**: Waiting for an application-layer risk management framework or a human officer to flag a market anomaly exposes firm capital to toxic execution fills. This infrastructure intercepts the market event via a passive optical tap in under 2.5 microseconds. It shoots a line-rate, hardware-encrypted L2 MACsec command to the COTS Gateway switch, which uses native register writes (HAL) to immediately clear all outstanding resting order-book exposure, pulling capital out of harm's way before the toxic fills execute.

```
================================================================
🚀 Launching CXL & UEC In-Line Pipeline Architecture Prototype
🎯 Target Profile: FINANCE_HFT
================================================================
[Orchestrator] Active simulation runtime executing for 8 seconds...
[SmartNIC Ingestion] DPDK Core initialised. Enforcing Hardware-Level Header Stripping...
[Scale-Out Trainer] Listening to UEC Fabric shared memory pools...
[Legacy Node] Initializing mirrored output stream for finance_hft...
[Inference Engine] Unified Silicon-Hardened Emulator Active [CANCEL_ALL_PENDING_LIMIT_ORDERS].
[Digital Twin] Digital Twin tracking synchronized via shared memory mapping.
⚠️ [Silicon Offload Active] Inference: 2.17μs | Combined Action Total: 2.98μs.
🔒 [COMPLIANCE LEDGER COMMITTED] Event securely chained to disk inside 'audit\compliance_finance_hft_audit_ledger.log'
🚨 [MACsec L2 -> HAL]->[LEGACY NODE CRITICAL ACK] Countermeasure triggered: CANCEL_ALL_PENDING_LIMIT_ORDERS
```
<p align="center">
      <image src="benchmarks\standardized_viability_finance_hft.png" width="90%" alt="Standardized Architectural Compliance Analysis - Simulation [Profile Type: Finance_HFT]">
</p>

### 3. Tactical Defense Systems

* **Objective**: Real-time signal classification and electronic countermeasure deployment (Radar/Sonar processing).

* **Application**: Bypassing OS kernel-bypass networking bottlenecks to execute electronic jam/spoof overrides on bare-metal transceivers instantly upon identifying incoming threat signatures.

---

## Non-Applicable Workloads

This architecture is **not** intended for:
* **Millisecond-Tolerant Operations**: Standard enterprise IT, web apps, or e-commerce where microsecond latency optimization yields diminishing returns.
* **Massive Parameter Models**: Generative AI, LLMs, or heavy computer vision models that fundamentally require deep parallel matrix compute engines found on dedicated GPUs/TPUs.

---

## Regulatory Compliance & Hardware Governance

While a passive mirror architecture protects network availability by decoupling the pipeline from the live execution path, deep network state tracking and closed-loop hardware mitigations trigger critical regulatory hurdles that must be architected for in production.

### Telecom Constraints (GDPR, CPNI, ENISA)

* **Data Privacy Boundaries**: Copying continuous, raw line-rate user payload traffic breaches strict data privacy frameworks (**GDPR** / **FCC CPNI**). Capturing unmasked payload data violates structural user rights.

* **Geographical Sovereignty**: Scaling raw metrics over a public **Ultra Ethernet Transport (UET)** fabric to cloud training clusters breaches data residency rules if the telemetry maps to cross-border nodes.

### Financial Constraints (MiFID II, SEC Reg SCI, RTS 25)

* **Clock Synchronization**: Automated high-frequency inference loops must comply with strict microsecond clock synchronization mandates (**RTS 25** requires precision alignment to UTC).

* **Deterministic Auditing**: Under **SEC Regulation SCI**, any automated link-layer loop dropping or purging resting orders based on anomaly inference must generate tamper-proof audit trails. The system must prove to regulators that the mitigation step did not trigger systemic market distortion.

### Enforced Compliance Design Patterns
To achieve production compliance sign-off, the framework enforces three COTS hardware-level design constraints:

1. **Hardware-Level Header Stripping**: SmartNIC/DPDK pipelines truncate incoming packets at the physical layer, dropping raw user payloads instantly and passing *only* structural metadata headers (L2/L3/L4 network metrics) to the CXL inference cache.

2. **Confidential Compute Isolation**: Leveraging hardware-enforced CPU secure enclaves (**Intel TDX** or **AMD SEV-SNP**) to isolate the CXL shared memory pools, ensuring asynchronous training workloads cannot leak or expose production secrets.

3. **Immutable Layer 2 Ledger Logs**: Every automated MACsec control path trigger writes instantly to a hardware-timestamped, write-once ledger for regulatory post-trade and network forensic analysis.

---

## Execution & Verification Sandbox

### Prerequisites
Ensure standard configuration utilities are mapped inside your native runtimes:
```bash
pip install -r requirements.txt
```

### Run Telecom O-RAN Simulation Target Profile
```bash
python -m src.main telecom
```

### Run Finance HFT Simulation Target Profile
```bash
python -m src.main finance
```

---

## License

Distributed directly under the terms and definitions of the **MIT License**. For complete criteria specifications, reference the [`LICENSE`](LICENSE) document file inside this workspace directory tree.

---

## Contact & Collaboration
This research work is an independent initiative. I welcome discussions regarding **institutional partnerships, pilot deployments, or research grants** to advance this `notouch-nogpu-realtime-ai-on-legacy-infra` architecture proposal into a deployed, multi-sector real-world system.

Connect via: [Email](sonusonkar@gmail.com) or [Linkedin](https://www.linkedin.com/in/sonusonkar/)