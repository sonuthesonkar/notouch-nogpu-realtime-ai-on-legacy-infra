#-------------------------------------------------------------------#
# Copyright (c) 2026 Sonu Sonkar.                                   #
# This source code is licensed under the MIT license found in the   #
# LICENSE file in the root directory of this source tree.           #
#-------------------------------------------------------------------#

import time
import multiprocessing
import random
from collections import deque
from utils.ledger import ImmutableControlLedger

class CXLInferenceEngine:
    def __init__(self, threshold: float, base_latency: int, action_type: str, sector: str):
        self.threshold = threshold
        self.base_latency = base_latency 
        self.action_type = action_type
        self.ledger = ImmutableControlLedger(sector=sector)
        self.processed_packet_count = 0
        
        # O(1) Rolling Window Parameters
        self.max_window_size = 500
        self.history_window = deque()
        self.running_sum = 0.0
        self.running_sq_sum = 0.0
        self._initialize_baseline()

    def _initialize_baseline(self):
        """Pre-seeds the rolling window tracking parameters to avoid cold starts."""
        for _ in range(300):
            val = 100.0 + random.normalvariate(0, 1.2)
            self.history_window.append(val)
            self.running_sum += val
            self.running_sq_sum += val ** 2

    def execute_inference(self, cxl_ring: multiprocessing.Queue, dt_state: dict, telemetry_metrics: multiprocessing.List, legacy_control_callback):
        """Simulates complete inline path tracking using a universally hardened crypto-offloaded model."""
        print(f"[Inference Engine] Unified Silicon-Hardened Emulator Active [{self.action_type}].")
        
        while True:
            if not cxl_ring.empty():
                self.processed_packet_count += 1
                current_queue_depth = cxl_ring.qsize()
                packet = cxl_ring.get()
                
                val = packet["payload_value"]
                n = len(self.history_window)
                
                # --- OPTIMIZED O(1) STATISTICAL COMPUTATION ---
                mean = self.running_sum / n
                variance = (self.running_sq_sum / n) - (mean ** 2)
                std = (max(0.0, variance) ** 0.5) if variance > 0.5 else 2.5
                
                cxl_hub_snoop_stall_ns = 0
                if random.random() > 0.85:
                    cxl_hub_snoop_stall_ns = int(random.lognormvariate(5.2, 0.25)) 
                
                dt_factor = dt_state.get("risk_multiplier", 1.0)
                z_score = abs(val - mean) / std
                effective_z = z_score * dt_factor
                is_anomaly_detected = (effective_z > self.threshold) and (val > 150.0)
                
                if not is_anomaly_detected:
                    self.history_window.append(val)
                    self.running_sum += val
                    self.running_sq_sum += val ** 2
                    if len(self.history_window) > self.max_window_size:
                        old_val = self.history_window.popleft()
                        self.running_sum -= old_val
                        self.running_sq_sum -= old_val ** 2

                # ====================================================================
                # PATH 1: PURE QUANTIZED MODEL INFERENCE TIME
                # ====================================================================
                cxl_bus_ns = 65 + int(random.lognormvariate(2.2, 0.4))
                processing_ns = current_queue_depth * int(random.normalvariate(12, 1.5))
                hardware_base_jitter = int(random.normalvariate(self.base_latency, self.base_latency * 0.02))
                
                # Quantized Model Matrix Processing Bounds
                # Finance uses a 4-layer model (~2.0μs); Telecom uses a heavier 8-layer model (~4.0μs)
                is_hft = (self.action_type == "CANCEL_ALL_PENDING_LIMIT_ORDERS")
                model_layer_depth = 4 if is_hft else 8
                model_matrix_compute_ns = model_layer_depth * int(random.normalvariate(500, 25.0))
                
                path1_inference_ns = hardware_base_jitter + cxl_bus_ns + processing_ns + model_matrix_compute_ns + cxl_hub_snoop_stall_ns

                # ====================================================================
                # PATH 2: HARDWARE-ACCELERATED L2 MACSEC + HAL CONTROL PATH
                # ====================================================================
                combined_remediation_ns = 0
                if is_anomaly_detected:
                    # Silicon Hard IP Block execution speed (Immutable ledger sync)
                    ledger_commit_ns = 250 + int(random.normalvariate(15, 2.0))
                    
                    # NEW: Hardware-accelerated MACsec L2 Frame Encap/Encryption (Near Zero Overhead)
                    macsec_l2_framing_ns = int(random.normalvariate(45 if is_hft else 60, 5))
                    
                    # NEW: COTs Gateway Crypto Termination + HAL Translation Delay
                    # Hardware decrypts MACsec at wire speed and acts via physical interfaces instantly
                    cots_gw_hal_delay_ns = int(random.normalvariate(180 if is_hft else 350, 15))
                    
                    # Physical transceiver wire propagation delay profiles
                    wire_transit_base = 500 if is_hft else 1100
                    wire_propagation_ns = int(random.lognormvariate(5.8 if is_hft else 7.0, 0.18))
                    
                    # Parallel Execution: Ledger write runs concurrently with hardware MACsec framing
                    pure_action_overhead_ns = max(ledger_commit_ns, macsec_l2_framing_ns) + wire_propagation_ns + cots_gw_hal_delay_ns
                    combined_remediation_ns = path1_inference_ns + pure_action_overhead_ns

                # ====================================================================
                # WARM-UP COLD-START TIMING SPIKE (Applies uniformly to both profiles)
                # ====================================================================
                if self.processed_packet_count <= 15:
                    cold_start_multiplier = random.uniform(6.5, 9.5)
                    path1_inference_ns = int(path1_inference_ns * cold_start_multiplier)
                    if is_anomaly_detected:
                        combined_remediation_ns = int(combined_remediation_ns * cold_start_multiplier)

                # Background Path 3 (UET Fabric)
                uet_encapsulation_ns = 45     
                fabric_congestion_factor = 1.0 + (current_queue_depth * 0.08)
                uec_switch_transit_ns = int(120 * fabric_congestion_factor) + int(random.lognormvariate(4.2, 0.35))
                path3_async_loop_ns = uet_encapsulation_ns + uec_switch_transit_ns + (145 + cxl_hub_snoop_stall_ns)

                telemetry_metrics.append({
                    "packet_id": packet["metric_id"],
                    "is_anomaly": packet["ground_truth"],
                    "detected": is_anomaly_detected,
                    "inference_latency_ns": path1_inference_ns,
                    "combined_remediation_latency_ns": combined_remediation_ns,
                    "async_loop_latency_ns": path3_async_loop_ns
                })
                
                if is_anomaly_detected:
                    print(f"⚠️ [Silicon Offload Active] Inference: {path1_inference_ns/1000:.2f}μs | Combined Action Total: {combined_remediation_ns / 1000:.2f}μs.")
                    self.ledger.commit_action(action_type=self.action_type, z_score=effective_z)
                    legacy_control_callback(self.action_type)
