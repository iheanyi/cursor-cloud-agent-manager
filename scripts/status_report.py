#!/usr/bin/env python3
"""
Generate status report for deployed Cursor Cloud agents
"""

import json
import os
from datetime import datetime
from pathlib import Path


def generate_report():
    """Generate status report for all deployed agents"""
    deployments_dir = Path('deployments')

    if not deployments_dir.exists():
        print("No deployments found.")
        return

    deployment_files = list(deployments_dir.glob('*.json'))

    if not deployment_files:
        print("No active deployments.")
        return

    print("# Cursor Cloud Agent Status Report")
    print(f"Generated at: {datetime.utcnow().isoformat()}Z")
    print(f"\nTotal active agents: {len(deployment_files)}")
    print("\n" + "=" * 80 + "\n")

    # Group by environment
    by_environment = {}
    by_model = {}

    for file_path in deployment_files:
        with open(file_path, 'r') as f:
            deployment = json.load(f)

        env = deployment.get('environment', 'unknown')
        model = deployment.get('model', 'unknown')

        by_environment.setdefault(env, []).append(deployment)
        by_model.setdefault(model, []).append(deployment)

    # Print by environment
    print("## Agents by Environment\n")
    for env, agents in sorted(by_environment.items()):
        print(f"### {env.upper()}: {len(agents)} agent(s)")
        for agent in agents:
            print(f"  - {agent['agent_name']} ({agent['model']})")
        print()

    # Print by model
    print("## Agents by Model\n")
    for model, agents in sorted(by_model.items()):
        print(f"### {model}: {len(agents)} agent(s)")
        for agent in agents:
            print(f"  - {agent['agent_name']} in {agent['environment']}")
        print()


if __name__ == '__main__':
    generate_report()
