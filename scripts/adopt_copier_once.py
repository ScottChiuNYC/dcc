"""One-time Copier adoption into original DCC, preserving exercises and history."""
from __future__ import annotations
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def put(src: Path, rel: str) -> None:
    source, target = src / rel, ROOT / rel
    if not source.exists():
        raise FileNotFoundError(source)
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, target, dirs_exist_ok=True)
    else:
        shutil.copy2(source, target)

def replace(path: Path, before: str, after: str) -> None:
    content = path.read_text(encoding="utf-8")
    if before not in content:
        raise ValueError(f"Missing expected text in {path}: {before!r}")
    path.write_text(content.replace(before, after), encoding="utf-8")

def main() -> None:
    if not (ROOT / "reset.bat").exists() or not (ROOT / "yearly_heatmaps/2026.png").exists():
        raise RuntimeError("Not an original DCC checkout")
    branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=ROOT, text=True).strip()
    if branch != "chore/adopt-copier-pypackage-cpp":
        raise RuntimeError(f"Refusing branch {branch!r}")

    with tempfile.TemporaryDirectory(prefix="dcc-copier-") as temp:
        stage = Path(temp) / "generated"
        command = [
            sys.executable, "-m", "copier", "copy",
            "--trust", "--defaults", "--vcs-ref", "HEAD",
        ]
        answers = {
            "project_name": "dcc",
            "project_slug": "dcc",
            "module_name": "dcc",
            "description": "Daily C++ Challenge",
            "author_name": "Your Name",
            "author_email": "you@example.com",
            "version": "0.1.0",
            "vcpkg_port_name": "dcc-core",
            "python_version": ">=3.12",
            "cmake_min_version": "3.25",
            "cpp_standard": "23",
        }
        for key, value in answers.items():
            command.extend(["-d", f"{key}={value}"])
        command.extend(["gh:ScottChiuNYC/copier-pypackage-cpp", str(stage)])
        subprocess.run(command, cwd=ROOT, check=True)

        files = [
            ".copier-answers.pypackage-cpp.yml", "CMakeLists.txt", "CMakePresets.json",
            "cpp/CMakeLists.txt", "pyproject.toml", "build.py", "vcpkg.json",
            "vcpkg-configuration.json", "open_vscode.bat", "upgrade_package.bat",
            "LICENSE", ".vscode/launch.json", ".vscode/tasks.json",
            ".vscode/c_cpp_properties.json",
        ]
        directories = [
            ".codebinderignore.d", ".github/workflows", "cmake", "vcpkg-ports",
            "scripts", "tests/vcpkg-consumer", "docs/development",
        ]
        for path in files + directories:
            put(stage, path)
        put(stage, "scratch/hello.cpp")
        metadata = (ROOT / ".copier-answers.pypackage-cpp.yml").read_text(encoding="utf-8")
        if "_src_path:" not in metadata or "_commit:" not in metadata:
            raise RuntimeError("Copier provenance missing")

        # DCC owns actual C++/Python implementations, tests, docs, and reset scripts.
        replace(ROOT / "cpp/CMakeLists.txt", "bindings/hello_bindings.cpp", "bindings/point_bindings.cpp")
        assert (ROOT / "cpp/bindings/point_bindings.cpp").exists()
        assert (ROOT / ".pre-commit-config.yaml").exists()
        assert (ROOT / "src/dcc/reset_tools.py").exists()
        replace(ROOT / ".vscode/launch.json",
                '"name": "Scratch: active C++ file (Windows)"',
                '"name": "Run current C++ file"')

        settings_path = ROOT / ".vscode/settings.json"
        settings = json.loads(settings_path.read_text(encoding="utf-8"))
        settings["cmake.configureOnOpen"] = False
        settings["cmake.configureOnEdit"] = False
        settings["cmake.automaticReconfigure"] = False
        settings_path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")

        preset_path = ROOT / "CMakePresets.json"
        presets = json.loads(preset_path.read_text(encoding="utf-8"))
        base = next(p for p in presets["configurePresets"] if p["name"] == "vcpkg-base")
        base["environment"] = {
            "VCPKG_MAX_CONCURRENCY": "2",
            "CMAKE_BUILD_PARALLEL_LEVEL": "2",
        }
        preset_path.write_text(json.dumps(presets, indent=2) + "\n", encoding="utf-8")

        replace(ROOT / "pyproject.toml",
                '[tool.poetry.group.dev.dependencies]\npytest = "^7.0"',
                '[tool.poetry.group.dev.dependencies]\npytest = "^7.0"\npre-commit = "^4.5.1"')

        # Template hello() smoke tests must target DCC's Point API instead.
        replace(
            ROOT / "scripts/validate.py",
            'code = f"import {name} as package; assert package.hello() == \'Hello, World!\'; print(package.__file__)"',
            'code = f"import {name}.dcc_core as core; p = core.Point(1.5, -2.0); assert p.GetCoordinates() == (1.5, -2.0); print(core.__file__)"',
        )
        tests = ROOT / "tests/python"
        tests.mkdir(parents=True, exist_ok=True)
        (tests / "test_point.py").write_text(
            "from dcc.dcc_core import Point\n\n\n"
            "def test_point_coordinates():\n"
            "    assert Point(1.5, -2.0).GetCoordinates() == (1.5, -2.0)\n",
            encoding="utf-8",
        )
        (ROOT / "tests/vcpkg-consumer/main.cpp").write_text(
            '#include "dcc_core/point.h"\n\n'
            "int main() {\n"
            "    Point p(3.0, 4.0);\n"
            "    const auto [x, y] = p.GetCoordinates();\n"
            "    return (x == 3.0 && y == 4.0) ? 0 : 1;\n"
            "}\n",
            encoding="utf-8",
        )

        # Only uncontroversial compilation-portability repairs to old sources.
        replace(ROOT / "cpp/src/collections.cpp", "#include <print>\n", "")
        replace(ROOT / "cpp/include/dcc_core/vector.h", "#define DCC_CORE_VECTOR_H\n",
                "#define DCC_CORE_VECTOR_H\n\n#include <cstddef>\n")
        replace(ROOT / "cpp/include/dcc_core/collections.h", "#include <string>\n",
                "#include <string>\n#include <string_view>\n")

        ignore = ROOT / ".gitignore"
        ignore.write_text(
            ignore.read_text(encoding="utf-8") +
            "\n# Copier tooling and generated binaries\n.dev-tools/\n*.pyd\n"
            "!.codebinderignore.d/\n!.codebinderignore.d/**\n",
            encoding="utf-8",
        )
        readme = ROOT / "README.md"
        old = readme.read_text(encoding="utf-8")
        old = old.replace("https://github.com/beginnerSC/dcc/", "https://github.com/ScottChiuNYC/dcc/")
        section = (
            "\n## Current Copier-managed build workflow\n\n"
            "DCC was adopted in place from "
            "https://github.com/ScottChiuNYC/copier-pypackage-cpp . "
            "The original git history, dev branch, daily challenge hook, "
            "heatmaps, and exercise sources were retained.\n\n"
            "Run: python scripts/bootstrap.py, then python scripts/validate.py --wheel.\n"
            "On Windows start open_vscode.bat, select Run current C++ file, and press F5. "
            "This scratch build does not invoke CMake. "
            "Automatic CMake configure is disabled and vcpkg parallelism is limited to 2.\n\n"
            "After committing project changes, update the template with:\n"
            "    copier update -a .copier-answers.pypackage-cpp.yml\n\n"
            "After a fresh clone, run pre-commit install to reactivate the heatmap hook.\n"
            "The vcpkg section below describes the previous/manual setup.\n\n"
        )
        if "## vcpkg + GoogleTest" not in old:
            raise RuntimeError("README changed unexpectedly")
        readme.write_text(old.replace("## vcpkg + GoogleTest", section + "## vcpkg + GoogleTest", 1),
                          encoding="utf-8")

    # Remove one-shot execution machinery; keep only the resulting project.
    (ROOT / ".github/workflows/adopt-copier.yml").unlink()
    Path(__file__).unlink()
    print("Generated Copier adoption; committing migration.")

if __name__ == "__main__":
    main()
