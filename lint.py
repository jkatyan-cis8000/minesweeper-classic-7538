#!/usr/bin/env python3
"""
Lint.py for Minesweeper Classic project.

Verifies:
1. Every source file lives in a valid layer directory under src/
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines

Layer dependencies:
- types: may import from types
- config: may import from types, config
- repo: may import from types, config, repo
- service: may import from types, config, repo, providers, service
- runtime: may import from types, config, repo, service, providers, runtime
- ui: may import from types, config, service, runtime, providers, ui
- providers: may import from types, config, utils, providers
- utils: may import from utils only
"""

import ast
import os
import sys
from pathlib import Path

# Layer definitions and allowed imports per layer
LAYER_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
}

VALID_LAYERS = set(LAYER_IMPORTS.keys())

# Maximum lines per file
MAX_LINES = 300


def get_layer_from_path(file_path: Path) -> str | None:
    """Extract layer name from file path."""
    try:
        rel_path = file_path.relative_to(Path("src"))
        parts = rel_path.parts
        if parts:
            return parts[0]
    except ValueError:
        pass
    return None


def get_imports(file_path: Path) -> list[str]:
    """Extract all import module names from a Python file."""
    imports = []
    try:
        with open(file_path, "r") as f:
            tree = ast.parse(f.read())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split(".")[0])
    except SyntaxError:
        pass
    return imports


def check_file_lines(file_path: Path) -> list[str]:
    """Check if file exceeds MAX_LINES."""
    errors = []
    try:
        with open(file_path, "r") as f:
            lines = f.readlines()
        if len(lines) > MAX_LINES:
            errors.append(
                f"{file_path}:{len(lines)}: File exceeds {MAX_LINES} lines ({len(lines)} lines)"
            )
    except Exception:
        pass
    return errors


def check_imports(file_path: Path, layer: str) -> list[str]:
    """Check if imports are allowed for this layer."""
    errors = []
    allowed = LAYER_IMPORTS[layer]
    imports = get_imports(file_path)

    for imp in imports:
        # Skip built-in imports and standard library modules
        if imp in {"sys", "os", "json", "dataclasses", "enum", "typing", "random", "functools"}:
            continue

        # Check if import is in allowed layers
        if imp not in allowed:
            errors.append(
                f"{file_path}:1: Import '{imp}' from layer '{imp}' not allowed in '{layer}' layer. "
                f"Allowed layers for {layer}: {sorted(allowed)}"
            )

    return errors


def check_file(file_path: Path) -> list[str]:
    """Run all checks on a single file."""
    errors = []

    # Check line count
    errors.extend(check_file_lines(file_path))

    # Get layer and check imports
    layer = get_layer_from_path(file_path)
    if layer and layer in VALID_LAYERS:
        errors.extend(check_imports(file_path, layer))
    elif layer and layer not in VALID_LAYERS:
        errors.append(
            f"{file_path}:1: File '{file_path}' is in invalid layer directory '{layer}'. "
            f"Valid layers: {sorted(VALID_LAYERS)}"
        )

    return errors


def find_python_files() -> list[Path]:
    """Find all Python files under src/."""
    python_files = []
    src_dir = Path("src")
    if src_dir.exists():
        for root, _, files in os.walk(src_dir):
            for file in files:
                if file.endswith(".py"):
                    python_files.append(Path(root) / file)
    return python_files


def main():
    """Run lint checks and report errors."""
    errors = []
    python_files = find_python_files()

    for file_path in python_files:
        file_errors = check_file(file_path)
        errors.extend(file_errors)

    if errors:
        print("Lint failed!")
        print("\n".join(errors))
        print(f"\n{len(errors)} error(s) found.")
        return 1
    else:
        print("Lint passed!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
