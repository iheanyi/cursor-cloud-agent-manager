#!/usr/bin/env python3
"""
Generate deployment manifest for Cursor Cloud agent
"""

import argparse
import json
import os
from datetime import datetime


def load_config(config_type, name):
    """Load configuration file"""
    config_path = f"configs/{config_type}/{name}.json"
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return None


def generate_manifest(args):
    """Generate deployment manifest"""
    # Load configurations
    model_config = load_config('models', args.model) or load_config('models', 'default')
    env_config = load_config('environments', args.environment)

    # Generate manifest
    manifest = {
        'apiVersion': 'v1',
        'kind': 'CursorCloudAgent',
        'metadata': {
            'name': args.name,
            'labels': {
                'app': 'cursor-cloud-agent',
                'model': args.model,
                'environment': args.environment
            },
            'annotations': {
                'created_at': datetime.utcnow().isoformat() + 'Z',
                'generated_by': 'cursor-cloud-agent-manager'
            }
        },
        'spec': {
            'model': model_config,
            'environment': env_config,
            'resources': {
                'memory': f"{args.memory}Mi",
                'cpu': args.cpu
            }
        }
    }

    # Write manifest
    with open('manifest.json', 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"Generated manifest for agent: {args.name}")
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate Cursor Cloud agent deployment manifest')
    parser.add_argument('--name', required=True, help='Agent name')
    parser.add_argument('--model', required=True, help='AI model')
    parser.add_argument('--environment', required=True, help='Deployment environment')
    parser.add_argument('--memory', default='2048', help='Memory limit in MB')
    parser.add_argument('--cpu', default='2', help='CPU limit')

    args = parser.parse_args()
    generate_manifest(args)
