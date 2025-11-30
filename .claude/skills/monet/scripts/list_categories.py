#!/usr/bin/env python3
"""
List all available component categories.

Usage:
    python3 list_categories.py
"""

import requests
import json
import sys


def list_categories():
    """List all available categories from the monet API."""
    base_url = "http://localhost:3001"
    endpoint = f"{base_url}/api/v1/categories"

    try:
        response = requests.get(endpoint)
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
    list_categories()


if __name__ == "__main__":
    main()
