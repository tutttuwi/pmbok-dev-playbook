"""Tests for scripts/render_network_diagrams.py (the Network Sketcher engine is not needed)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import render_network_diagrams as rnd  # noqa: E402


def write(path: Path, text: str) -> Path:
    path.write_text(text, encoding="utf-8")
    return path


def test_parse_source_reads_layers_and_skips_comments_and_blank_lines(tmp_path: Path) -> None:
    path = write(tmp_path / "a.sketch.txt", "# layers: l1 l3\n\n# note\nadd area_location \"[['A','B']]\"\n")

    source = rnd.parse_source(path)

    assert source.layers == ("l1", "l3")
    assert source.commands == (rnd.Command(4, ("add", "area_location", "[['A','B']]")),)


def test_parse_source_defaults_to_all_layers(tmp_path: Path) -> None:
    path = write(tmp_path / "a.sketch.txt", "add device 'b' 'a' RIGHT\n")

    assert rnd.parse_source(path).layers == ("l1", "l2", "l3")


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("# layers: l1 l9\nadd device 'b' 'a' RIGHT\n", "unknown layer"),
        ("# layers:\nadd device 'b' 'a' RIGHT\n", "unknown layer"),
        ("export l1_diagram\n", "a.sketch.txt:1"),
        ("add device 'b\n", "a.sketch.txt:1"),
        ("# only a comment\n", "no commands"),
    ],
)
def test_parse_source_rejects_invalid_input(tmp_path: Path, text: str, message: str) -> None:
    path = write(tmp_path / "a.sketch.txt", text)

    with pytest.raises(rnd.DiagramError, match=message):
        rnd.parse_source(path)


@pytest.mark.parametrize(
    "output",
    [
        "[ERROR] Array must start with [[",
        "Not found: SW1:GE 0/9",
        "Warnings: 1 entry(ies) with errors",
        "Error: device does not exist",
        "[Error] Device 'Nope' not found",
        "[Error] Invalid direction 'SIDEWAYS'. Valid directions: UP, DOWN, LEFT, RIGHT",
        "[Warning] Device/Entry 'Web1' not found (skipped)",
        "[Warning] Empty device name (skipped)",
        "No matching entry found for hostname: L3SW1",
        "10.0.10.0/24 does not exist in the ip address. No change made",
        "Vlan10 already exists in the l2 segments. No change made",
        "Device 'Web-1' already exists in position_shape",
        "SW1:GE 0/1 already in Port-channel 1",
        "Port not found: SW1:GE 0/9",
        "Invalid virtual port name: Vlan",
        "Missing subnet mask: 10.0.0.1",
        "No valid segments",
        "Segments must be a list or string",
        "Failed to parse entries",
    ],
)
def test_find_problem_detects_failures_reported_with_exit_code_zero(output: str) -> None:
    assert rnd.find_problem(output)


@pytest.mark.parametrize(
    "output",
    [
        "--- Device added --- sw4 relative to sw1\n[Info] Syncing",
        "[Step 8/8] L2/L3 sync SKIPPED (deferred)",
    ],
)
def test_find_problem_accepts_normal_output(output: str) -> None:
    assert rnd.find_problem(output) is None


def test_output_path_is_next_to_the_source() -> None:
    assert rnd.output_path(Path("x/net.sketch.txt"), "l1") == Path("x/net.l1.svg")


def test_stale_outputs_reports_missing_and_changed_files(tmp_path: Path) -> None:
    same = write(tmp_path / "same.svg", "<svg/>")
    changed = write(tmp_path / "changed.svg", "<svg>old</svg>")
    missing = tmp_path / "missing.svg"

    stale = rnd.stale_outputs({same: "<svg/>", changed: "<svg>new</svg>", missing: "<svg/>"})

    assert stale == [changed, missing]


def test_find_sources_skips_the_build_directory(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "build" / "site-src").mkdir(parents=True)
    kept = write(tmp_path / "docs" / "a.sketch.txt", "x")
    write(tmp_path / "build" / "site-src" / "a.sketch.txt", "x")

    assert rnd.find_sources(tmp_path) == [kept]


def test_orphan_outputs_reports_diagrams_without_a_source(tmp_path: Path) -> None:
    source = write(tmp_path / "a.sketch.txt", "# layers: l1\nadd device 'b' 'a' RIGHT\n")
    write(tmp_path / "a.l1.svg", "<svg/>")
    dropped_layer = write(tmp_path / "a.l2.svg", "<svg/>")
    renamed = write(tmp_path / "old.l1.svg", "<svg/>")

    assert rnd.orphan_outputs(tmp_path, [rnd.parse_source(source)]) == [dropped_layer, renamed]


def test_main_explains_how_to_install_the_engine(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.delenv(rnd.HOME_VARIABLE, raising=False)

    assert rnd.main([]) == 1
    assert rnd.HOME_VARIABLE in capsys.readouterr().err
