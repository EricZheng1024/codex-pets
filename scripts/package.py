"""Check local-only paths and package committed Codex pets. Requires Python 3.9+ and Git."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
LOCAL_DIRS = ("private", "work", "outputs", "backups", "dist")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def check_paths():
    # Check the index even when someone used git add -f. Keep all user hooks intact.
    paths = [f":(top,icase){name}" for name in LOCAL_DIRS]
    tracked = git("ls-files", "--cached", "--", *paths)
    if tracked:
        raise SystemExit("Local-only paths in the index:\n" + tracked.decode(errors="replace"))
    ignored = git("ls-files", "-ci", "--exclude-from=.gitignore")
    if ignored:
        raise SystemExit("Ignored files in the index:\n" + ignored.decode(errors="replace"))
    commit = git("log", "--all", "--full-history", "-1", "--format=%h", "--", *paths)
    if commit:
        raise SystemExit(f"Review local-only paths in commit {commit.decode().strip()} before release.")


def packages(revision):
    # The manifest and image must both be regular files in the same Git tree.
    tree = {}
    for entry in git("ls-tree", "-rz", revision, "--", "pets").split(b"\0"):
        if entry:
            header, path = entry.decode().split("\t", 1)
            mode, kind, oid = header.split()
            if mode not in {"100644", "100755"} or kind != "blob":
                raise SystemExit(f"Expected a regular file at {path}")
            tree[path] = oid

    result = {}
    for path in sorted(tree):
        if not re.fullmatch(r"pets/[^/]+/[^/]+/pet\.json", path):
            continue
        manifest = git("cat-file", "blob", tree[path])
        meta = json.loads(manifest)
        key, image = meta["id"], meta["spritesheetPath"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", key) or key in result or key == "codex-pets":
            raise SystemExit(f"Invalid, reserved or duplicate pet ID in {path}")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.webp", image):
            raise SystemExit(f"Expected a WebP filename in {path}")
        asset = path.rsplit("/", 1)[0] + "/" + image
        if asset not in tree:
            raise SystemExit(f"Missing committed image {asset}")
        data = git("cat-file", "blob", tree[asset])
        if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
            raise SystemExit(f"Invalid WebP header in {asset}")
        result[key] = {f"{key}/pet.json": manifest, f"{key}/{image}": data}
    if not result:
        raise SystemExit("No committed packages found in pets/<character>/<style>/")
    return result


def write_zip(target, files):
    # Fixed timestamps and ordering make repeated builds comparable.
    with ZipFile(target, "x") as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="write ZIPs under dist/<commit>/")
    args = parser.parse_args()
    check_paths()
    revision = git("rev-parse", "HEAD").decode().strip()
    pets = packages(revision)
    print(f"{revision[:12]} · {len(pets)} pets · {', '.join(pets)}")
    if args.build:
        if git("status", "--porcelain", "--", "pets"):
            raise SystemExit("Commit or set aside pending changes in pets/ before building.")
        parent = ROOT / "dist"
        if parent.is_symlink():
            raise SystemExit("dist/ must be a local directory.")
        dest = parent / revision[:12]
        if dest.exists():
            raise SystemExit(f"{dest} already exists. Existing packages were left unchanged.")
        dest.mkdir(parents=True)
        for key, files in pets.items():
            write_zip(dest / f"{key}.zip", files)
        write_zip(dest / "codex-pets.zip", {n: b for group in pets.values() for n, b in group.items()})
        print(f"Wrote {len(pets) + 1} archives to {dest}")


if __name__ == "__main__":
    main()
