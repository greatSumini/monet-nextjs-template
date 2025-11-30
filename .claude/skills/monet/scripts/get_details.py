#!/usr/bin/env python3
"""
Get detailed information about a specific component.

Usage:
    python3 get_details.py <component_id> [--no-similar]
"""

import requests
import json
import sys
import argparse


def get_component_details(component_id, include_similar=True):
    """Get component details from the monet API."""
    base_url = "http://localhost:3001"
    endpoint = f"{base_url}/api/v1/components/{component_id}"

    params = {
        "include_similar": include_similar
    }

    try:
        response = requests.get(endpoint, params=params)
        response.raise_for_status()
        data = response.json()

        if data.get("success"):
            print(json.dumps(data, indent=2))
            return data
        else:
            print(f"Error: {data.get('error', {}).get('message', 'Unknown error')}", file=sys.stderr)
            sys.exit(1)

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Get component details from monet registry")
    parser.add_argument("component_id", help="Component ID (e.g., hero-001)")
    parser.add_argument("--no-similar", action="store_true", help="Exclude similar components")

    args = parser.parse_args()

    get_component_details(args.component_id, include_similar=not args.no_similar)


if __name__ == "__main__":
    main()
