#!/usr/bin/env python3
"""Render network diagrams (L1/L2/L3) with Cisco Network Sketcher.

A network is described in a text file named `<name>.sketch.txt` that holds Network Sketcher
commands, one per line. This script replays the commands on an empty master file and writes
`<name>.l1.svg`, `<name>.l2.svg`, and `<name>.l3.svg` next to the source. Only the text source
and the SVG files are committed; the binary master file stays in a temporary directory.

Lines starting with `#` are comments. The optional comment `# layers: l1 l3` limits the output.

Usage:
    python3 scripts/render_network_diagrams.py [--check] [FILE.sketch.txt ...]

    --check   do not write files; fail if a committed diagram differs from its source

Environment:
    NETWORK_SKETCHER_HOME   clone of https://github.com/cisco-open/network-sketcher
                            (use the version given in CONTRIBUTING.md, section 9)
"""
from __future__ import annotations

import argparse
import os
import re
import shlex
import sys
import tempfile
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME_VARIABLE = "NETWORK_SKETCHER_HOME"
SOURCE_SUFFIX = ".sketch.txt"
SKIP_DIRS = frozenset({".git", "build", "node_modules"})

LAYER_EXPORTS: Mapping[str, tuple[str, ...]] = {
    "l1": ("l1_diagram", "--type", "all_areas_tag"),
    "l2": ("l2_diagram", "--type", "all_areas"),
    "l3": ("l3_diagram", "--type", "all_areas"),
}
ALLOWED_VERBS = frozenset({"add", "rename", "delete"})

LAYERS_COMMENT = re.compile(r"^#\s*layers:(.*)$")
# The engine exits with code 0 even when a command fails or changes nothing, and its messages have
# no common format. Look for the words it uses for failures instead of listing every message.
PROBLEM = re.compile(
    r"\[(?:error|warning)\]|^\s*error\b|\berror:|with errors|\bfailed\b"
    r"|\bnot found\b|\bno (?:matching|valid|change)\b|\bdoes not exist\b|\balready (?:exists|in|used)\b"
    r"|\binvalid\b|\bmissing\b|\bmust (?:be|start)\b|\b[1-9]\d* skipped\b",
    re.I,
)


class DiagramError(Exception):
    """A diagram source is invalid or the engine could not process it."""


@dataclass(frozen=True)
class Command:
    line: int
    args: tuple[str, ...]


@dataclass(frozen=True)
class Source:
    path: Path
    layers: tuple[str, ...]
    commands: tuple[Command, ...]


def parse_source(path: Path) -> Source:
    layers = tuple(LAYER_EXPORTS)
    commands: list[Command] = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        directive = LAYERS_COMMENT.match(line)
        if directive:
            layers = tuple(directive.group(1).split())
            if not layers or not set(layers) <= set(LAYER_EXPORTS):
                raise DiagramError(f"{path}:{number}: unknown layer in '{line}'")
        if not line or line.startswith("#"):
            continue
        try:
            args = tuple(shlex.split(line))
        except ValueError as error:
            raise DiagramError(f"{path}:{number}: {error}") from error
        if args[0] not in ALLOWED_VERBS:
            raise DiagramError(f"{path}:{number}: only {sorted(ALLOWED_VERBS)} commands are allowed")
        commands.append(Command(number, args))
    if not commands:
        raise DiagramError(f"{path}: no commands")
    return Source(path, layers, tuple(commands))


def find_problem(output: str) -> str | None:
    """Return the first output line that reports a failure, if any."""
    return next((line.strip() for line in output.splitlines() if PROBLEM.search(line)), None)


def output_path(source: Path, layer: str) -> Path:
    return source.with_name(f"{source.name.removesuffix(SOURCE_SUFFIX)}.{layer}.svg")


def find_files(root: Path, pattern: str) -> list[Path]:
    return sorted(
        path for path in root.rglob(pattern) if not SKIP_DIRS & set(path.relative_to(root).parts)
    )


def find_sources(root: Path) -> list[Path]:
    return find_files(root, f"*{SOURCE_SUFFIX}")


def stale_outputs(rendered: Mapping[Path, str]) -> list[Path]:
    """Diagrams that are missing or differ from what the source renders to."""
    return [
        path
        for path, content in rendered.items()
        if not path.exists() or path.read_text(encoding="utf-8") != content
    ]


def orphan_outputs(root: Path, sources: Iterable[Source]) -> list[Path]:
    """Committed diagrams that no source produces any more."""
    expected = {output_path(source.path, layer) for source in sources for layer in source.layers}
    return [path for path in find_files(root, "*.l[123].svg") if path not in expected]


def load_engine(home: Path) -> Callable[[list[str]], str]:
    """Import the Network Sketcher engine and return a function that runs one command."""
    package = home / "network-sketcher_online"
    if not (package / "ns_engine").is_dir():
        raise DiagramError(f"{home} is not a Network Sketcher clone (network-sketcher_online/ns_engine not found)")
    sys.path.insert(0, str(package))
    try:
        from ns_engine.nsm_adapter import run_cli
    except ImportError as error:
        raise DiagramError(f"{error}. Run: pip install -r requirements-network.txt") from error

    def run(args: list[str]) -> str:
        result = run_cli(args)
        output = f"{result.stdout}\n{result.stderr}"
        problem = find_problem(output)
        if result.returncode != 0 or problem:
            raise DiagramError(problem or output.strip() or f"exit code {result.returncode}")
        return output

    return run


def create_master(run: Callable[[list[str]], str], workdir: Path) -> Path:
    from ns_engine.nsm_io import xlsx_to_nsm

    seed = workdir / "[MASTER]_seed.xlsx"
    seed.touch()
    run(["export", "master_file_nodata", "--master", str(seed)])
    master = workdir / "[MASTER]network.nsm"
    xlsx_to_nsm(str(workdir / "[MASTER]no_data.xlsx"), str(master))
    return master


def render(source: Source, run: Callable[[list[str]], str]) -> dict[Path, str]:
    """Replay the source on an empty master and return the SVG text for each output path."""
    with tempfile.TemporaryDirectory(prefix="network-sketcher-") as name:
        workdir = Path(name)
        master = create_master(run, workdir)
        for command in source.commands:
            try:
                run([*command.args, "--master", str(master)])
            except DiagramError as error:
                raise DiagramError(f"{source.path}:{command.line}: {error}") from error
        return {
            output_path(source.path, layer): export_layer(run, master, layer) for layer in source.layers
        }


def export_layer(run: Callable[[list[str]], str], master: Path, layer: str) -> str:
    run(["export", *LAYER_EXPORTS[layer], "--format", "svg", "--master", str(master)])
    files = [path for path in master.parent.iterdir() if path.name.startswith(f"[{layer.upper()}_DIAGRAM]")]
    if len(files) != 1:
        raise DiagramError(f"expected one {layer} diagram, got {len(files)}")
    return files[0].read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render network diagrams with Cisco Network Sketcher.")
    parser.add_argument("--check", action="store_true", help="fail if a committed diagram is out of date")
    parser.add_argument("files", nargs="*", type=Path, help=f"*{SOURCE_SUFFIX} files (default: all)")
    options = parser.parse_args(argv)
    try:
        return process(options.files, check=options.check)
    except DiagramError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


def process(files: list[Path], check: bool) -> int:
    home = os.environ.get(HOME_VARIABLE)
    if not home:
        raise DiagramError(f"set {HOME_VARIABLE} to a clone of https://github.com/cisco-open/network-sketcher")
    sources = [parse_source(path.resolve()) for path in files or find_sources(ROOT)]
    run = load_engine(Path(home).expanduser().resolve())
    rendered = {path: svg for source in sources for path, svg in render(source, run).items()}
    if not check:
        for path, svg in rendered.items():
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {os.path.relpath(path)}")
        return 0
    outdated = [*stale_outputs(rendered), *([] if files else orphan_outputs(ROOT, sources))]
    for path in outdated:
        print(f"OUT OF DATE {os.path.relpath(path)}")
    print(f"Network diagram check {'failed' if outdated else 'passed'} ({len(rendered)} diagrams).")
    return 1 if outdated else 0


if __name__ == "__main__":
    sys.exit(main())
