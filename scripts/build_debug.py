"""Build and run DCC C++ tests in Debug mode using pinned Copier tooling."""
from __future__ import annotations

import os
from pathlib import Path
import sys

from bootstrap import run, tool_environment


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    selected = root / ".dev-tools" / "vcpkg-root.txt"
    if selected.exists():
        os.environ["VCPKG_ROOT"] = selected.read_text(encoding="utf-8")
    py, env, options = tool_environment(root)
    if sys.platform == "win32":
        configure, build, test = "windows-vcpkg", "windows-debug", "windows-debug-tests"
    elif sys.platform == "linux":
        configure, build, test = "linux-vcpkg-debug", "linux-debug", "linux-debug-tests"
    else:
        raise SystemExit("DCC Debug helper supports Windows and Linux only.")

    run(["cmake", "--preset", configure, f"-DPython_EXECUTABLE:FILEPATH={py}", *options],
        cwd=root, env=env)
    run(["cmake", "--build", "--preset", build], cwd=root, env=env)
    run(["ctest", "--preset", test, "--no-tests=error", "--output-on-failure"],
        cwd=root, env=env)


if __name__ == "__main__":
    main()
