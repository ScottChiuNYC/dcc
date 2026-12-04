"""Exercise reset behavior with temporary files only, never repository sources."""

from pathlib import Path

import pytest

from dcc.reset_tools import reset_target, reset_targets


def _write(path: Path, text: str = "original") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_reset_scratch_file_without_touching_other_exercises(tmp_path: Path) -> None:
    visitor = _write(tmp_path / "scratch" / "visitor.cpp")
    misc = _write(tmp_path / "scratch" / "misc.cpp")

    assert reset_target("visitor", tmp_path) == (visitor,)
    assert visitor.read_text(encoding="utf-8") == ""
    assert misc.read_text(encoding="utf-8") == "original"


def test_reset_existing_paired_exercise(tmp_path: Path) -> None:
    header = _write(tmp_path / "cpp" / "include" / "dcc_core" / "vector.h")
    source = _write(tmp_path / "cpp" / "src" / "vector.cpp")

    assert reset_target("vector", tmp_path) == (header, source)
    assert header.read_text(encoding="utf-8") == ""
    assert source.read_text(encoding="utf-8") == ""


def test_reset_all_does_not_clear_scratch(tmp_path: Path) -> None:
    _write(tmp_path / "cpp" / "include" / "dcc_core" / "vector.h")
    _write(tmp_path / "cpp" / "src" / "vector.cpp")
    visitor = _write(tmp_path / "scratch" / "visitor.cpp")

    assert list(reset_targets(["all"], tmp_path)) == ["vector"]
    assert visitor.read_text(encoding="utf-8") == "original"


def test_partial_pair_is_not_truncated(tmp_path: Path) -> None:
    header = _write(tmp_path / "cpp" / "include" / "dcc_core" / "vector.h")

    with pytest.raises(FileNotFoundError):
        reset_target("vector", tmp_path)

    assert header.read_text(encoding="utf-8") == "original"


@pytest.mark.parametrize("target", ["", "../visitor", "scratch/visitor", "visitor.cpp"])
def test_reset_rejects_invalid_target_name(tmp_path: Path, target: str) -> None:
    with pytest.raises(ValueError):
        reset_target(target, tmp_path)
