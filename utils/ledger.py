#-------------------------------------------------------------------#
# Copyright (c) 2026 Sonu Sonkar.                                   #
# This source code is licensed under the MIT license found in the   #
# LICENSE file in the root directory of this source tree.           #
#-------------------------------------------------------------------#

import time
import os
import hashlib

class ImmutableControlLedger:
    """
    Simulates a tamper-evident hardware-timestamped write-once storage ledger.
    Provides deterministic audit trails for compliance validation (MiFID II / Reg SCI).
    """
    def __init__(self, sector: str):
        self.sector = sector
        log_dir = "audit"
        os.makedirs(log_dir, exist_ok=True)
        self.log_file = os.path.join(log_dir, f"compliance_{sector}_audit_ledger.log")
        self.last_hash = "0000000000000000000000000000000000000000000000000000000000000000"
        
        # Initialize file with secure headers
        if not os.path.exists(self.log_file):
            with open(self.log_file, "w") as f:
                f.write(f"--- REGULATORY AUDIT TRAIL BEGINS | SECTOR: {sector.upper()} ---\n")

    def commit_action(self, action_type: str, z_score: float):
        """Cryptographically chains each automated feedback loop event to prevent post-incident alterations."""
        timestamp_ns = time.time_ns()
        utc_timestamp = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())
        
        # Construct log block entry string
        log_entry = (
            f"[TIMESTAMP: {timestamp_ns} ns | UTC: {utc_timestamp}] "
            f"ACTION_TRIGGERED: {action_type} | INFERENCE_METRIC_Z: {z_score:.4f} | "
            f"PREV_BLOCK_HASH: {self.last_hash}"
        )
        
        # Compute SHA-256 hash chaining fingerprint
        current_hash = hashlib.sha256(log_entry.encode('utf-8')).hexdigest()
        self.last_hash = current_hash
        
        # Write to log block disk using append-only mode
        with open(self.log_file, "a") as f:
            f.write(f"{log_entry} | CURRENT_BLOCK_HASH: {current_hash}\n")
            
        print(f"🔒 [COMPLIANCE LEDGER COMMITTED] Event securely chained to disk inside '{self.log_file}'")
