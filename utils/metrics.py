#-------------------------------------------------------------------#
# Copyright (c) 2026 Sonu Sonkar.                                   #
# This source code is licensed under the MIT license found in the   #
# LICENSE file in the root directory of this source tree.           #
#-------------------------------------------------------------------#

import os
import matplotlib.pyplot as plt

def generate_performance_plots(shared_telemetry_list, sector_name, cutoff_us, cutoff_label):
    """
    Plots pure inference stream parameters independently, while calculating
    and mapping combined sequential actions against standard regulatory cutoffs.
    """
    if not shared_telemetry_list:
        print("[Metrics Plotter] ⚠️ Telemetry log list is empty. Skipping chart generation.")
        return

    local_data = list(shared_telemetry_list)
    
    packet_ids = [entry["packet_id"] for entry in local_data]
    inference_stream_us = [entry["inference_latency_ns"] / 1000 for entry in local_data]
    
    # Isolate combined operational incidents
    anomaly_packet_ids = []
    combined_total_action_us = []
    
    for entry in local_data:
        if entry["combined_remediation_latency_ns"] > 0:
            anomaly_packet_ids.append(entry["packet_id"])
            combined_total_action_us.append(entry["combined_remediation_latency_ns"] / 1000)

    plt.figure(figsize=(14, 7))
    
    # 1. Plot Pure Inference Latency Time-Series (Continuous green line)
    plt.plot(packet_ids, inference_stream_us, color='#2e7d32', label="Inference Latencies", linewidth=1.5)
    
    # 2. Plot Combined Total Action Latency (Inference + Action) only during anomalies
    if anomaly_packet_ids:
        plt.scatter(anomaly_packet_ids, combined_total_action_us, color='#ef6c00', marker='o', s=70, zorder=5, 
                    label="Control Loop Latencies")
        
        # Draw explicit stacking lines mapping how much action overhead expanded past the inference line
        for idx, packet_id in enumerate(anomaly_packet_ids):
            stream_index = packet_ids.index(packet_id)
            plt.vlines(packet_id, ymin=inference_stream_us[stream_index], ymax=combined_total_action_us[idx], 
                       color='#e65100', linestyle='-', linewidth=1.5, alpha=0.8)

    # 3. Draw the standardized compliance cutoff line
    plt.axhline(y=cutoff_us, color='#b71c1c', linestyle='--', linewidth=2.5, label=cutoff_label)
    
    # 4. Highlight the non-viable regulatory failure zone
    max_measured = max(max(inference_stream_us), max(combined_total_action_us) if combined_total_action_us else 0)
    max_graph_boundary = max(max_measured, cutoff_us) * 1.25
    plt.fill_between(packet_ids, cutoff_us, max_graph_boundary, color='#ffebee', alpha=0.45, label="Non-Compliant Zone")

    # Layout Parameters
    plt.title(f"Standardized Architectural Compliance Analysis - Simulation [Profile Type: {sector_name.upper()}]", 
              fontsize=12, fontweight='bold', pad=15)
    plt.xlabel("Packet Identifier Stream Index", fontsize=10, fontweight='bold')
    plt.ylabel("Execution Delay (Microseconds - μs)", fontsize=10, fontweight='bold')
    plt.xlim(min(packet_ids), max(packet_ids))
    plt.ylim(0, max_graph_boundary)
    plt.grid(True, linestyle=':', alpha=0.5)
    plt.legend(loc="upper right", frameon=True, facecolor='#ffffff', edgecolor='#cccccc')
    
    output_dir = "benchmarks"
    os.makedirs(output_dir, exist_ok=True)
    output_filename = os.path.join(output_dir, f"standardized_viability_{sector_name}.png")
    
    plt.tight_layout()
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    plt.show()
    plt.close()
    
    print(f"[Metrics Plotter] ✅ Standard-compliant benchmark chart saved to: {output_filename}")
