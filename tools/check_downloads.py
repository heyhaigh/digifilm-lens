"""Check download integrity, print geometry and local documentation links.

Run with Python, trimesh, scipy and lxml. No extraction or generator execution.
These checks cannot verify physical fit, printability or lens performance.
"""

import argparse
from io import BytesIO
from pathlib import Path, PureWindowsPath
import re
import stat
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

import trimesh

# Version -> (printable files, connected solids including copies on plates).
INVENTORY = {
    "1": (6, 10), "2": (4, 6), "2-engraved": (4, 6), "2.1": (4, 6),
    "2.2": (8, 15), "3A": (3, 3), "3A.2": (4, 6), "3B": (5, 8),
    "3B.1": (6, 6), "clearance": (1, 3), "4": (7, 12), "4.1": (6, 11),
    "4.2": (1, 1), "4.3": (3, 3), "M25": (4, 6), "M25-ABC": (1, 3),
    "M25-B": (1, 1), "M25-B-Band-01": (1, 1),
}


def check_container(archive):
    seen = set()
    for info in archive.infolist():
        name = info.filename
        if (PureWindowsPath(name).anchor or "\\" in name or ".." in name.split("/")
                or stat.S_ISLNK(info.external_attr >> 16) or name.casefold() in seen):
            raise ValueError(f"unsafe or duplicate member {name!r}")
        seen.add(name.casefold())
    bad = archive.testzip()
    if bad:
        raise ValueError(f"CRC error in {bad}")


def check_archive(path, sources):
    files = solids = 0
    with ZipFile(path) as archive:
        check_container(archive)
        for member, source in sources.items():
            if archive.read(member) != source.read_bytes():
                raise ValueError(f"bundled {member} differs from {source.name} in the repo")
        notes = [n for n in archive.namelist() if n.lower() in ("readme.txt", "readme.md")]
        if not notes or not all(archive.read(n).decode("utf-8-sig").strip() for n in notes):
            raise ValueError("missing or empty README")
        for name in archive.namelist():
            kind = Path(name).suffix.lower()
            if kind not in (".stl", ".3mf"):
                continue
            data = archive.read(name)
            if kind == ".3mf":
                with ZipFile(BytesIO(data)) as inner:
                    check_container(inner)
            mesh = trimesh.load_mesh(BytesIO(data), file_type=kind[1:])
            # Keep open pieces and disable automatic hole repairs during splitting.
            parts = mesh.split(only_watertight=False, repair=False)
            if not len(parts) or not mesh.is_volume:
                raise ValueError(f"{name} is empty or invalid")
            for i, part in enumerate(parts, 1):
                if not part.is_volume or abs(part.bounds[0, 2]) > 1e-5:
                    raise ValueError(f"{name} part {i} must be a closed solid on Z=0")
            files += 1
            solids += len(parts)
    return files, solids


def local_links(root, document):
    # Inline Markdown and HTML links used in these docs. Skip web URLs and anchors.
    content = document.read_text(encoding="utf-8")
    links = set()
    for md, html in re.findall(r"""\]\(<?([^\s)>]+)|\b(?:src|href)\s*=\s*["']([^"']+)""", content):
        url = urlsplit(md or html)
        if url.scheme or url.netloc or not url.path:
            continue
        target = (document.parent / unquote(url.path)).resolve()
        if not target.is_relative_to(root) or not target.exists():
            raise ValueError(f"{document.relative_to(root)} has a broken local link: {url.path}")
        links.add(target)
    return links


def run(root):
    root = root.resolve()
    links = local_links(root, root / "README.md")
    for doc in (root / "docs").rglob("*.md"):
        local_links(root, doc)
    archives = {root / "downloads" / f"DigiFilm-{v}.zip": qty for v, qty in INVENTORY.items()}
    changes = set((root / "downloads").glob("*.zip")) ^ archives.keys()
    if changes:
        raise ValueError(f"ZIP inventory mismatch: {sorted(p.name for p in changes)}")
    shared = {"threaded.py": root / "src" / "threaded.py"}
    sources = {f"DigiFilm-{v}.zip": shared for v in ("4.1", "4.2", "4.3")}
    sources["DigiFilm-M25.zip"] = {
        "source/make_m25.py": root / "src" / "make_m25.py",
        "source/test_threads.py": root / "tools" / "test_threads.py",
    }
    sources["DigiFilm-M25-ABC.zip"] = {
        "source/make_m25.py": root / "src" / "make_m25.py",
        "source/make_m25_abc.py": root / "src" / "make_m25_abc.py",
        "source/test_m25_abc.py": root / "tools" / "test_m25_abc.py",
        "source/requirements.txt": root / "requirements.txt",
    }
    sources["DigiFilm-M25-B.zip"] = {
        **sources["DigiFilm-M25-ABC.zip"],
        "source/make_m25_b.py": root / "src" / "make_m25_b.py",
        "source/test_m25_b.py": root / "tools" / "test_m25_b.py",
    }
    sources["DigiFilm-M25-B-Band-01.zip"] = {
        "make_m25_band.py": root / "src" / "make_m25_band.py",
        "requirements.txt": root / "requirements.txt",
    }
    for path, expected in archives.items():
        if path not in links:
            raise ValueError(f"README.md is missing a link to {path.name}")
        try:
            counts = check_archive(path, sources.get(path.name, {}))
        except Exception as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
        if counts != expected:
            raise ValueError(f"{path.name} has {counts} (files, solids), expected {expected}")
    files, solids = map(sum, zip(*archives.values()))
    print(f"PASS {len(archives)} archives, {files} printables, {solids} solids and local links")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path(__file__).resolve().parents[1])
    try:
        run(parser.parse_args().root)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"FAIL {exc}") from exc
