#-------------------------------------------------------------------#
# Copyright (c) 2026 Sonu Sonkar.                                   #
# This source code is licensed under the MIT license found in the   #
# LICENSE file in the root directory of this source tree.           #
#-------------------------------------------------------------------#

import time
import random
import multiprocessing

class LegacyNodeCluster:
    def __init__(self, sector: str, sleep_time: float):
        self.sector = sector
        self.is_running = True
        self.sleep_time = sleep_time
        
    def generate_telemetry_stream(self, data_queue: multiprocessing.Queue):
        """Simulates raw infrastructure network traffic passing through the mirror port."""
        print(f"[Legacy Node] Initializing mirrored output stream for {self.sector}...")
        tick = 0
        while self.is_running:
            tick += 1
            # Normal distribution with injected occasional anomalies
            base_value = 100.0
            #if tick % 150 == 0:  # Inject structural anomaly
            if random.random() < (1 / 150):  # Inject structural anomaly every ~150 packets
                metric = base_value * random.uniform(2.5, 5.0)
                is_anomaly = True
            else:
                metric = base_value + random.normalvariate(0, 2)
                is_anomaly = False
                
            payload = {
                "timestamp_ns": time.time_ns(),
                "metric_id": tick,
                "payload_value": metric,
                "ground_truth": is_anomaly
            }
            data_queue.put(payload)
            # Control flow pacing based on sector
            time.sleep(self.sleep_time)

    def execute_hal_countermeasure(self, action: str):
        """Simulates receiving a MACsec L2 stream + HAL response back to legacy nodes."""
        exec_time = time.time_ns()
        print(f"🚨 [MACsec L2 -> HAL]->[LEGACY NODE CRITICAL ACK] Countermeasure triggered: {action}")
        #print(f"📌 Execution timestamp: {exec_time} ns\n")
