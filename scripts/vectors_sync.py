# Copyright (c) 2026 NightWorksIO
"""Vendor Lunarlight's event-stream cases at one commit, or compare the copy with the commit it records.

The cases are Lunarlight's `vectors/sse/parse/`, which the reader in
`src/lemonfiber/_sse.py` answers as each expects. `vectors/VERSION` records the
full commit they were taken at, and a copy is that commit's files byte for byte.

    uv run just vectors-sync <commit>
    uv run just vectors-check

`sync` exits 0 once the cases are vendored and 2 where the commit could not be
read, writing nothing. `check` exits 0 when the copy is the recorded commit's
cases, 1 when it differs, naming each file that does, and 2 when the commit
could not be read.
"""

import hashlib
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Final, NoReturn

ROOT: Final = pathlib.Path(__file__).resolve().parent.parent
UPSTREAM: Final = "https://github.com/nightworksio/lunarlight.git"
"""Where Lunarlight is fetched from."""
CASES: Final = pathlib.PurePosixPath("vectors/sse/parse")
"""Where the cases are, in Lunarlight and here alike."""
STAMP: Final = pathlib.PurePosixPath("vectors/VERSION")
COMMIT: Final = re.compile(r"[0-9a-f]{40}")
"""A full commit hash, the only revision that names one set of cases for good."""

CURRENT: Final = 0
"""The exit code when the copy is the recorded commit's cases, or once they are vendored."""
DIFFERS: Final = 1
"""The exit code when the copy differs from the recorded commit's cases."""
REFUSED: Final = 2
"""The exit code when the commit could not be read, or none was named."""

USAGE: Final = "vectors_sync: say `sync <full commit hash>` or `check`, and nothing else\n"

type Listing = dict[str, str]
"""Each file of the cases by its path below `CASES`, as the name git gives its bytes."""


class VectorsRefusedError(Exception):
    """The commit's cases could not be read, and nothing was written."""


def refuse(message: str) -> NoReturn:
    """Refuse the commit, saying why."""
    raise VectorsRefusedError(message)


def git(scratch: pathlib.Path, *arguments: str) -> bytes:
    """Return what git printed for `arguments` in the repository at `scratch`, refusing where it failed."""
    found = shutil.which("git")
    if found is None:
        refuse("git is not on the path, and Lunarlight is fetched with it")
    done = subprocess.run(
        [found, "-C", str(scratch), *arguments],
        capture_output=True,
        check=False,
    )
    if done.returncode != 0:
        refuse(f"git {arguments[0]} failed: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout


def fetched(scratch: pathlib.Path, upstream: str, commit: str, *, blobs: bool) -> Listing:
    """Fetch the commit alone into a new repository at `scratch`, and return its cases; their bytes only where asked."""
    git(scratch, "init", "--quiet", "--bare")
    filtering = [] if blobs else ["--filter=blob:none"]
    git(scratch, "fetch", "--quiet", "--depth=1", *filtering, upstream, commit)
    found: Listing = {}
    for entry in git(scratch, "ls-tree", "-r", "-z", "--full-tree", commit, "--", str(CASES)).split(b"\0"):
        if entry:
            meta, path = entry.decode().split("\t", 1)
            found[pathlib.PurePosixPath(path).relative_to(CASES).as_posix()] = meta.split()[2]
    if not found:
        refuse(f"Lunarlight {commit} holds no {CASES}")
    return found


def object_id(data: bytes) -> str:
    """Return the name git gives a file of these bytes."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()


def held(root: pathlib.Path) -> Listing:
    """Return each file of the copy vendored under `root`."""
    base = root / CASES
    return {
        path.relative_to(base).as_posix(): object_id(path.read_bytes())
        for path in sorted(base.rglob("*"))
        if path.is_file()
    }


def differences(ours: Listing, theirs: Listing) -> list[str]:
    """Return a line naming each file the copy holds otherwise than the commit."""
    found: list[str] = []
    for path in sorted(ours.keys() | theirs.keys()):
        named = CASES / path
        if path not in theirs:
            found.append(f"{named}: vendored here, and not in the commit")
        elif path not in ours:
            found.append(f"{named}: in the commit, and not vendored here")
        elif ours[path] != theirs[path]:
            found.append(f"{named}: holds something else")
    return found


def recorded(root: pathlib.Path) -> str:
    """Return the commit `STAMP` records, refusing anything but one full commit hash."""
    try:
        commit = (root / STAMP).read_text(encoding="ascii").strip()
    except (OSError, UnicodeDecodeError) as unreadable:
        message = f"{STAMP} could not be read: {unreadable}"
        raise VectorsRefusedError(message) from unreadable
    if not COMMIT.fullmatch(commit):
        refuse(f"{STAMP} holds {commit!r}, which is not a full commit hash")
    return commit


def sync(root: pathlib.Path, commit: str, upstream: str) -> int:
    """Replace the copy under `root` with the commit's cases, and record the commit."""
    with tempfile.TemporaryDirectory() as scratch:
        listing = fetched(pathlib.Path(scratch), upstream, commit, blobs=True)
        files = {path: git(pathlib.Path(scratch), "cat-file", "blob", blob) for path, blob in listing.items()}
    shutil.rmtree(root / CASES, ignore_errors=True)
    for path, data in sorted(files.items()):
        (root / CASES / path).parent.mkdir(parents=True, exist_ok=True)
        (root / CASES / path).write_bytes(data)
    (root / STAMP).write_text(f"{commit}\n", encoding="ascii")
    sys.stdout.write(f"vendored {len(files)} cases from Lunarlight {commit}\n")
    return CURRENT


def check(root: pathlib.Path, upstream: str) -> int:
    """Compare the copy under `root` with the cases of the commit it records."""
    commit = recorded(root)
    with tempfile.TemporaryDirectory() as scratch:
        theirs = fetched(pathlib.Path(scratch), upstream, commit, blobs=False)
    found = differences(held(root), theirs)
    said = found or [f"the {len(theirs)} vendored cases are Lunarlight {commit}'s"]
    sys.stdout.write("".join(f"{line}\n" for line in said))
    return DIFFERS if found else CURRENT


def run(arguments: list[str], root: pathlib.Path, upstream: str = UPSTREAM) -> int:
    """Vendor the cases of a commit into `root`, or compare the copy there with the commit it records."""
    try:
        match arguments:
            case ["sync", commit] if COMMIT.fullmatch(commit):
                return sync(root, commit, upstream)
            case ["check"]:
                return check(root, upstream)
            case _:
                sys.stderr.write(USAGE)
                return REFUSED
    except VectorsRefusedError as refused:
        sys.stderr.write(f"::error::{refused}\n")
        return REFUSED


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:], ROOT))
