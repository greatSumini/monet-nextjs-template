#!/usr/bin/env python3
"""
Search for components in the monet registry.

Usage:
    python3 search.py <query> [--category <category>] [--style <style>] [--limit <limit>]
"""

import requests
import json
import sys
import argparse


def search_components(query, category=None, style=None, layout=None, functional=None, industry=None, limit=10):
    """Search for components using the monet API."""
    base_url = "http://localhost:3001"
    endpoint = f"{base_url}/api/v1/components/search"

    params = {
        "query": query,
        "limit": limit
    }

    if category:
        params["category"] = category
    if style:
        params["style"] = style
    if layout:
        params["layout"] = layout
    if functional:
        params["functional"] = functional
    if industry:
        params["industry"] = industry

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
    parser = argparse.ArgumentParser(description="Search monet component registry")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--category", help="Filter by category")
    parser.add_argument("--style", help="Filter by style tags (comma-separated)")
    parser.add_argument("--layout", help="Filter by layout tags (comma-separated)")
    parser.add_argument("--functional", help="Filter by functional tags (comma-separated)")
    parser.add_argument("--industry", help="Filter by industry tags (comma-separated)")
    parser.add_argument("--limit", type=int, default=10, help="Maximum number of results")

    args = parser.parse_args()

    search_components(
        query=args.query,
        category=args.category,
        style=args.style,
        layout=args.layout,
        functional=args.functional,
        industry=args.industry,
        limit=args.limit
    )


if __name__ == "__main__":
    main()
