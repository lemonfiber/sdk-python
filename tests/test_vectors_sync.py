# Copyright (c) 2026 NightWorksIO
"""Vendoring Lunarlight's event-stream cases at one commit, and holding the copy to the commit it records."""

from typing import TYPE_CHECKING

import pytest

from scripts import vectors_sync

if TYPE_CHECKING:
    import pathlib

CASES = {"lines/lf.json": b'{"case": "lf"}\n', "bom/alone.json": b'{"case": "bom"}\n'}
AUTHOR = ("-c", "user.name=Lunarlight", "-c", "user.email=vectors@example.org", "-c", "commit.gpgsign=false")


def committed(upstream: pathlib.Path, files: dict[str, bytes]) -> str:
    """Commit these files to a new repository at `upstream`, and return the commit."""
    for path, data in files.items():
        (upstream / path).parent.mkdir(parents=True, exist_ok=True)
        (upstream / path).write_bytes(data)
    vectors_sync.git(upstream, "init", "--quiet")
    vectors_sync.git(upstream, "add", "--all")
    vectors_sync.git(upstream, *AUTHOR, "commit", "--quiet", "--message=cases")
    return vectors_sync.git(upstream, "rev-parse", "HEAD").decode().strip()


def nowhere(_: str) -> None:
    """Find no program at all."""


@pytest.fixture
def upstream(tmp_path: pathlib.Path) -> tuple[str, str]:
    """Return a repository holding the cases, as a path to fetch from, and its one commit."""
    where = tmp_path / "lunarlight"
    files = {f"{vectors_sync.CASES}/{path}": data for path, data in CASES.items()}
    commit = committed(where, {**files, "README.md": b"not a case\n"})
    return str(where), commit


@pytest.fixture
def root(tmp_path: pathlib.Path, upstream: tuple[str, str]) -> pathlib.Path:
    """Return a tree the commit's cases are vendored into."""
    tree = tmp_path / "sdk"
    tree.mkdir()
    where, commit = upstream
    assert vectors_sync.run(["sync", commit], tree, where) == vectors_sync.CURRENT
    return tree


def test_a_commit_is_vendored_with_every_case_and_nothing_else_beside_the_commit(
    root: pathlib.Path,
    upstream: tuple[str, str],
) -> None:
    _, commit = upstream
    vendored = sorted(path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file())
    assert vendored == [
        "vectors/VERSION",
        "vectors/sse/parse/bom/alone.json",
        "vectors/sse/parse/lines/lf.json",
    ]
    assert (root / "vectors/sse/parse/lines/lf.json").read_bytes() == CASES["lines/lf.json"]
    assert (root / "vectors/VERSION").read_text(encoding="ascii") == f"{commit}\n"


def test_vendoring_says_how_many_cases_and_from_which_commit(
    root: pathlib.Path,
    upstream: tuple[str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    where, commit = upstream
    assert vectors_sync.run(["sync", commit], root, where) == vectors_sync.CURRENT
    assert capsys.readouterr().out == f"vendored 2 cases from Lunarlight {commit}\n"


def test_vendoring_again_removes_a_case_the_commit_does_not_hold(
    root: pathlib.Path,
    upstream: tuple[str, str],
) -> None:
    where, commit = upstream
    (root / "vectors/sse/parse/gone.json").write_bytes(b"{}")
    assert vectors_sync.run(["sync", commit], root, where) == vectors_sync.CURRENT
    assert not (root / "vectors/sse/parse/gone.json").exists()


def test_a_copy_that_is_the_commits_cases_is_current(
    root: pathlib.Path,
    upstream: tuple[str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    where, commit = upstream
    capsys.readouterr()
    assert vectors_sync.run(["check"], root, where) == vectors_sync.CURRENT
    assert capsys.readouterr().out == f"the 2 vendored cases are Lunarlight {commit}'s\n"


def test_a_copy_that_differs_names_each_file_that_does(
    root: pathlib.Path,
    upstream: tuple[str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    where, _ = upstream
    (root / "vectors/sse/parse/lines/lf.json").write_bytes(b'{"case": "lf"} \n')
    (root / "vectors/sse/parse/bom/alone.json").unlink()
    (root / "vectors/sse/parse/extra.json").write_bytes(b"{}")
    capsys.readouterr()
    assert vectors_sync.run(["check"], root, where) == vectors_sync.DIFFERS
    assert capsys.readouterr().out == (
        "vectors/sse/parse/bom/alone.json: in the commit, and not vendored here\n"
        "vectors/sse/parse/extra.json: vendored here, and not in the commit\n"
        "vectors/sse/parse/lines/lf.json: holds something else\n"
    )


@pytest.mark.parametrize(
    ("stamp", "said"),
    [
        ("main\n", "vectors/VERSION holds 'main', which is not a full commit hash"),
        ("c0461419\n", "vectors/VERSION holds 'c0461419', which is not a full commit hash"),
    ],
)
def test_a_record_that_is_not_a_full_commit_is_refused(
    root: pathlib.Path,
    upstream: tuple[str, str],
    capsys: pytest.CaptureFixture[str],
    stamp: str,
    said: str,
) -> None:
    where, _ = upstream
    (root / "vectors/VERSION").write_text(stamp, encoding="ascii")
    capsys.readouterr()
    assert vectors_sync.run(["check"], root, where) == vectors_sync.REFUSED
    assert capsys.readouterr().err == f"::error::{said}\n"


def test_a_missing_record_is_refused(tmp_path: pathlib.Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert vectors_sync.run(["check"], tmp_path, str(tmp_path)) == vectors_sync.REFUSED
    assert capsys.readouterr().err.startswith("::error::vectors/VERSION could not be read: ")


def test_a_commit_holding_no_cases_is_refused_and_nothing_is_written(
    tmp_path: pathlib.Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    commit = committed(tmp_path / "elsewhere", {"README.md": b"no cases\n"})
    tree = tmp_path / "sdk"
    tree.mkdir()
    assert vectors_sync.run(["sync", commit], tree, str(tmp_path / "elsewhere")) == vectors_sync.REFUSED
    assert capsys.readouterr().err == f"::error::Lunarlight {commit} holds no vectors/sse/parse\n"
    assert not any(tree.iterdir())


def test_a_commit_the_upstream_does_not_hold_is_refused(
    root: pathlib.Path,
    upstream: tuple[str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    where, _ = upstream
    capsys.readouterr()
    assert vectors_sync.run(["sync", "0" * 40], root, where) == vectors_sync.REFUSED
    assert capsys.readouterr().err.startswith("::error::git fetch failed: ")


def test_without_git_on_the_path_nothing_is_fetched(
    root: pathlib.Path,
    upstream: tuple[str, str],
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    where, _ = upstream
    monkeypatch.setattr(vectors_sync.shutil, "which", nowhere)
    capsys.readouterr()
    assert vectors_sync.run(["check"], root, where) == vectors_sync.REFUSED
    assert capsys.readouterr().err == "::error::git is not on the path, and Lunarlight is fetched with it\n"


@pytest.mark.parametrize("arguments", [[], ["sync"], ["sync", "main"], ["check", "extra"], ["pull"]])
def test_anything_but_sync_with_a_full_commit_or_check_is_refused(
    tmp_path: pathlib.Path,
    capsys: pytest.CaptureFixture[str],
    arguments: list[str],
) -> None:
    assert vectors_sync.run(arguments, tmp_path) == vectors_sync.REFUSED
    assert capsys.readouterr().err == vectors_sync.USAGE


def test_the_cases_are_fetched_from_lunarlight() -> None:
    assert vectors_sync.UPSTREAM == "https://github.com/nightworksio/lunarlight.git"
