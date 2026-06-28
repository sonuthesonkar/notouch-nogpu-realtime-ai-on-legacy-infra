#-------------------------------------------------------------------#
# Copyright (c) 2026 Sonu Sonkar.                                   #
# This source code is licensed under the MIT license found in the   #
# LICENSE file in the root directory of this source tree.           #
#-------------------------------------------------------------------#

import sys
import os
import yaml
import time
import multiprocessing

from src.legacy_nodes import LegacyNodeCluster
from src.ingestion import run_smartnic_capture
from src.inference import CXLInferenceEngine
from src.digital_twin import run_digital_twin_sync
from src.training import run_scaleout_uec_trainer
from utils.metrics import generate_performance_plots

def main():
    # Direct profile execution picking
    sector = "finance_hft" if "finance" in sys.argv else "telecom_oran"
    config_path = os.path.join("config", f"{sector}.yaml")
    
    with open(config_path, "r") as f:
        cfg = yaml.safe_load(f)
        
    print(f"================================================================")
    print(f"🚀 Launching CXL & UEC In-Line Pipeline Architecture Prototype")
    print(f"🎯 Target Profile: {cfg['sector'].upper()}")
    print(f"================================================================")
    
    # Initialize IPC Ring Buffer Pipes mapping hardware architectures
    mirror_port_queue = multiprocessing.Queue()
    cxl_cache_injection_ring = multiprocessing.Queue()
    uec_fabric_ring = multiprocessing.Queue()
    
    # Emulate CXL Coherent Fabric Shared Space
    manager = multiprocessing.Manager()
    shared_digital_twin_memory = manager.dict()
    shared_telemetry_metrics_logger = manager.list()
    
    legacy_cluster = LegacyNodeCluster(sector=cfg['sector'],
                                       sleep_time=cfg['legacy']['sleep_time'])
    inference_core = CXLInferenceEngine(
        threshold=cfg['inference']['anomaly_threshold'],
        base_latency=cfg['inference']['base_latency_ns'],
        action_type=cfg['countermeasures']['action'],
        sector=cfg['sector'] # ADDED COMPLIANCE TRACKER PARAMETER
    )

    
    # Instantiate Concurrent Worker Process Threading Arrays
    processes = [
        multiprocessing.Process(target=legacy_cluster.generate_telemetry_stream, args=(mirror_port_queue,)),
        multiprocessing.Process(target=run_smartnic_capture, args=(mirror_port_queue, cxl_cache_injection_ring, uec_fabric_ring)),
        multiprocessing.Process(target=run_digital_twin_sync, args=(shared_digital_twin_memory,)),
        multiprocessing.Process(target=run_scaleout_uec_trainer, args=(uec_fabric_ring, cfg['training']['uec_fabric_delay_ns'])),
        multiprocessing.Process(target=inference_core.execute_inference, args=(
            cxl_cache_injection_ring, 
            shared_digital_twin_memory, 
            shared_telemetry_metrics_logger,
            legacy_cluster.execute_hal_countermeasure
        ))
    ]
    
    for p in processes:
        p.daemon = True
        p.start()
        
    # Let prototype run to capture tracking metrics loops
    runtime_seconds = 8
    print(f"[Orchestrator] Active simulation runtime executing for {runtime_seconds} seconds...")
    time.sleep(runtime_seconds)
    
    # Terminate and wrap up data visualization
    print("[Orchestrator] Shutting down simulation arrays. Generating benchmarks...")
    for p in processes:
        p.terminate()
        
    generate_performance_plots(shared_telemetry_metrics_logger, 
                               cfg['sector'], 
                               cfg['metrics']['cutoff_us'], 
                               cfg['metrics']['cutoff_label'])
    print("🏁 Simulation finished clean.")

if __name__ == "__main__":
    main()
