#!/usr/bin/env python3
"""
Pull a component's code from monet registry and save to project.

Usage:
    python3 pull.py <component_id> [--output <path>] [--name <name>]
"""

import requests
import json
import sys
import argparse
import os
import re


def get_component_code(component_id):
    """Fetch component code from the monet API."""
    base_url = "http://localhost:3001"
    endpoint = f"{base_url}/api/v1/components/{component_id}/code"

    try:
        response = requests.get(endpoint)
        response.raise_for_status()
        data = response.json()

        if data.get("success"):
            return data
        else:
            print(f"Error: {data.get('error', {}).get('message', 'Unknown error')}", file=sys.stderr)
            sys.exit(1)

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}", file=sys.stderr)
        sys.exit(1)


def sanitize_filename(name):
    """Convert component name to valid filename."""
    # Remove special characters and replace spaces with hyphens
    name = re.sub(r'[^\w\s-]', '', name.lower())
    name = re.sub(r'[-\s]+', '-', name)
    return name.strip('-')


def find_project_root(start_path=None, max_depth=10):
    """
    Find project root by searching for package.json.
    Starts from start_path and moves up the directory tree.

    Args:
        start_path: Starting directory (defaults to script location)
        max_depth: Maximum number of parent directories to check

    Returns:
        Absolute path to project root

    Raises:
        SystemExit: If package.json is not found within max_depth
    """
    if start_path is None:
        start_path = os.path.dirname(os.path.abspath(__file__))

    current_path = os.path.abspath(start_path)

    for _ in range(max_depth):
        package_json_path = os.path.join(current_path, "package.json")
        if os.path.isfile(package_json_path):
            return current_path

        parent_path = os.path.dirname(current_path)
        if parent_path == current_path:
            # Reached filesystem root
            break
        current_path = parent_path

    print(f"Error: Could not find package.json within {max_depth} parent directories", file=sys.stderr)
    print("Make sure you're running this script from within a Node.js project", file=sys.stderr)
    sys.exit(1)


def save_component(code_data, output_path=None, custom_name=None):
    """Save component code to file."""
    component_id = code_data.get("component_id")
    code = code_data.get("code")

    if not code:
        print("Error: No code found in response", file=sys.stderr)
        sys.exit(1)

    # Remove font.css import line
    code = re.sub(r'^\s*import\s+["\']\.\/font\.css["\']\s*;?\s*$', '', code, flags=re.MULTILINE)

    # Find project root by searching for package.json
    project_root = find_project_root()

    # Determine file name
    if custom_name:
        filename = f"{sanitize_filename(custom_name)}.tsx"
    else:
        filename = f"{component_id}.tsx"

    # Determine output path
    if output_path:
        # Convert to absolute path if relative
        if not os.path.isabs(output_path):
            file_path = os.path.abspath(os.path.join(project_root, output_path))
        else:
            file_path = output_path
    else:
        # Default: {project_root}/src/components/sections/{filename}
        sections_dir = os.path.join(project_root, "src", "components", "sections")
        os.makedirs(sections_dir, exist_ok=True)
        file_path = os.path.join(sections_dir, filename)

    # Ensure directory exists
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    # Write file
    with open(file_path, 'w') as f:
        f.write(code)

    print(f"✅ Component saved to: {file_path}")

    # Print integration guide if available
    if "integration_guide" in code_data:
        guide = code_data["integration_guide"]
        print("\n📋 Integration Guide:")
        if "import_statement" in guide:
            print(f"  Import: {guide['import_statement']}")
        if "basic_usage" in guide:
            print(f"  Usage: {guide['basic_usage']}")

    # Print dependencies if available
    if "dependencies" in code_data:
        deps = code_data["dependencies"]
        if deps.get("npm"):
            print("\n📦 NPM Dependencies:")
            for dep in deps["npm"]:
                print(f"  - {dep}")

    return file_path


def main():
    parser = argparse.ArgumentParser(description="Pull component code from monet registry")
    parser.add_argument("component_id", help="Component ID (e.g., hero-001)")
    parser.add_argument("--output", help="Output file path (default: src/components/sections/{id}.tsx)")
    parser.add_argument("--name", help="Custom filename (without extension)")

    args = parser.parse_args()

    code_data = get_component_code(args.component_id)
    save_component(code_data, output_path=args.output, custom_name=args.name)


if __name__ == "__main__":
    main()
