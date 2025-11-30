#!/usr/bin/env python3
"""
Get registry statistics and available options.

Usage:
    python3 get_stats.py [--no-examples]
"""

import requests
import json
import sys
import argparse


def get_stats(include_examples=True):
    """Get registry statistics from the monet API."""
    base_url = "http://localhost:3001"
    endpoint = f"{base_url}/api/v1/stats"

    params = {
        "include_examples": include_examples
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
    parser = argparse.ArgumentParser(description="Get monet registry statistics")
    parser.add_argument("--no-examples", action="store_true", help="Exclude example component IDs")

    args = parser.parse_args()

    get_stats(include_examples=not args.no_examples)


if __name__ == "__main__":
    main()
