# /// script
# requires-python = ">=3.11"
# dependencies = ["tomlkit>=0.13"]
# ///
"""Copy IB's install_requires from setup.py into pyproject.toml's [project] dependencies.

IB pins its runtime dependencies (e.g. protobuf) in setup.py, and the pin changes
between releases (5.29.5 in 10.50.x, 7.36.2 in 10.54.x). We build from
pyproject.toml, so the pin has to be carried over on every upgrade.

setup.py is parsed with ast, never executed (it imports ibapi). pyproject.toml is
edited with tomlkit, which keeps its comments and formatting.

Usage: uv run sync_dependencies.py <path/to/setup.py> <path/to/pyproject.toml>
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import tomlkit


def read_install_requires(setup_py: Path) -> list[str]:
    tree = ast.parse(setup_py.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "setup":
            for kw in node.keywords:
                if kw.arg == "install_requires":
                    value = ast.literal_eval(kw.value)
                    if not (isinstance(value, list) and all(isinstance(v, str) for v in value)):
                        raise SystemExit(f"install_requires is not a list of strings: {value!r}")
                    return value
    raise SystemExit(f"no setup(install_requires=...) found in {setup_py}")


def write_dependencies(pyproject: Path, deps: list[str]) -> None:
    doc = tomlkit.parse(pyproject.read_text())
    project = doc.get("project")
    if project is None:
        raise SystemExit(f"no [project] table in {pyproject}")
    array = tomlkit.array()
    array.extend(deps)
    array.multiline(True)
    project["dependencies"] = array
    pyproject.write_text(tomlkit.dumps(doc))


def main() -> None:
    setup_py, pyproject = map(Path, sys.argv[1:3])
    deps = read_install_requires(setup_py)
    write_dependencies(pyproject, deps)
    print(f"dependencies = {deps}")


if __name__ == "__main__":
    main()
