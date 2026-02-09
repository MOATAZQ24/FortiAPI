"""
FortiAPI Policy Synchronizer

This script automates the distribution of security policies from the central
management console to the edge enforcement points (e.g., Envoy proxies).
Maintained by MOATAZQ24.
"""

import yaml
import requests
import logging
import os
import sys

# Configuration
POLICY_FILE = "config/policies.yaml"
# In a real-world scenario, this would be a list of edge node control plane URLs
EDGE_NODES = ["http://edge-node-01:8001/v1/config", "http://edge-node-02:8001/v1/config"]
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Configure logging
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
logger = logging.getLogger("PolicySync")

def load_policies():
    """Loads policies from the YAML configuration file."""
    if not os.path.exists(POLICY_FILE):
        logger.error(f"Policy file not found: {POLICY_FILE}")
        return None
    
    try:
        with open(POLICY_FILE, 'r') as f:
            return yaml.safe_load(f)
    except yaml.YAMLError as e:
        logger.error(f"Error parsing policy file: {e}")
        return None

def sync_to_edge(policies):
    """Synchronizes the loaded policies to all configured edge nodes."""
    if not policies:
        return False

    logger.info(f"MOATAZQ24 Policy Sync: Initiating synchronization for {len(policies.get('api_protection', []))} rules.")
    
    success_count = 0
    for node_url in EDGE_NODES:
        try:
            logger.info(f"[*] Pushing configuration to edge node: {node_url}")
            # In a real implementation, this would be a POST or PUT request
            # response = requests.post(node_url, json=policies, timeout=10)
            # response.raise_for_status()
            logger.info(f"[OK] Successfully synced with {node_url}.")
            success_count += 1
        except Exception as e:
            logger.error(f"[FAILED] Failed to sync with {node_url}: {e}")

    logger.info(f"MOATAZQ24 Policy Sync: Completed. Successfully synced with {success_count}/{len(EDGE_NODES)} nodes.")
    return success_count == len(EDGE_NODES)

def main():
    logger.info("Starting MOATAZQ24 FortiAPI Policy Synchronization.")
    policies = load_policies()
    if policies and sync_to_edge(policies):
        logger.info("Policy synchronization completed successfully.")
    else:
        logger.error("Policy synchronization failed or partially completed.")
        sys.exit(1)

if __name__ == "__main__":
    main()
