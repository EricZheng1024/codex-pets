"""Install a selection from this checkout, with an optional reversible legacy migration."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = {"pet.json", "spritesheet.webp"}
SLUG = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"


def require(value, message):
    if not value:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def plain(path):
    # Reject links in the selected directory chain, including broken links.
    for component in (path, *path.parents):
        require(not component.is_symlink() and not getattr(component, "is_junction", lambda: False)(),
                f"Linked path, refusing to modify it: {component}")
    return path


def matches(folder, hashes):
    for filename, expected in hashes.items():
        path = plain(folder / filename)
        if not path.is_file() or sha(path.read_bytes()) != expected:
            return False
    return True


@dataclass
class Plan:
    key: str
    payload: dict
    previous: Path | None
    current: bool


def prepare(root, dest, keys, migrate):
    items = json.loads((root / "collection.json").read_text(encoding="utf-8"))["pets"]
    catalog = {item["id"]: item for item in items}
    require(items and len(catalog) == len(items), "Invalid catalog")
    require(not set(keys) - set(catalog), "Unknown pet. Available: " + ", ".join(catalog))
    require(len(keys) == len(set(keys)), "Repeated pet ID")
    plain(dest)
    plans, reserved = [], set()
    for key in keys or catalog:
        item = catalog[key]
        require(re.fullmatch(SLUG + r"-(hd|pixel)", key), f"Invalid ID: {key}")
        slug, style = key.rsplit("-", 1)
        require(item["path"] == f"pets/{slug}/{style}" and set(item["files"]) == NAMES,
                f"Invalid package for {key}")
        source = root / item["path"]
        payload = {name: plain(source / name).read_bytes() for name in NAMES}
        require({n: sha(b) for n, b in payload.items()} == item["files"], f"Checksum mismatch: {key}")
        manifest = json.loads(payload["pet.json"])
        require(manifest["id"] == key and manifest["spritesheetPath"] == "spritesheet.webp",
                f"Invalid manifest: {key}")
        legacy = item.get("legacy")
        alias = legacy["from"] if legacy else key
        require(re.fullmatch(SLUG, alias) and not reserved.intersection({key, alias}),
                f"Invalid or overlapping alias for {key}")
        reserved.update({key, alias})
        target, old = plain(dest / key), plain(dest / alias)
        if old != target and old.exists() and target.exists():
            raise ValueError(f"Both {old} and {target} exist. Review these folders manually.")
        previous = None
        current = target.exists() and matches(target, item["files"])
        if not current and (target.exists() or old.exists()):
            require(legacy and old.is_dir() and re.fullmatch(SLUG + r"\.webp", legacy["image"])
                    and matches(old, {"pet.json": legacy["manifest_sha256"],
                                      legacy["image"]: legacy["webp_sha256"]}),
                    f"Unrecognized or edited installation. Back it up and review it manually: "
                    f"{old if old.exists() else target}")
            require(migrate, f"Recognized {old.name}. Add --migrate to preview the backed-up migration.")
            previous = old
        plans.append(Plan(key, payload, previous, current))
    return plans


def install(root, dest, keys=(), migrate=False, apply=False):
    dest = Path(os.path.abspath(dest.expanduser()))
    require(dest != dest.parent, "Specify a pets directory")
    plans = prepare(root, dest, keys, migrate)
    changes = [p for p in plans if not p.current]
    for p in plans:
        action = ("current" if p.current else
                  f"back up {p.previous.name} and migrate" if p.previous else "install")
        print(f"{p.key}: {action}")
    if not changes:
        return
    backup_root = dest.parent / "pet-backups"
    moving = any(p.previous for p in changes)
    if moving:
        plain(backup_root)
        require(backup_root != dest, "The backup directory cannot be the installation directory")
        print(f"Complete old folders will be preserved under {backup_root}")
    if not apply:
        print(f"Preview only. Add --apply to install in {dest}")
        return
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix=".codex-pets-") as work:
        stage = Path(work)
        for p in changes:
            (stage / p.key).mkdir()
            for name, data in p.payload.items():
                (stage / p.key / name).write_bytes(data)
        require(plans == prepare(root, dest, keys, migrate), "Installation changed. Retry the preview.")
        if moving:
            backup_root.mkdir(exist_ok=True, mode=0o700)
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-")
            backup = Path(tempfile.mkdtemp(dir=backup_root, prefix=stamp))
            print(f"Backup: {backup}", flush=True)
        moved, installed = [], []
        try:
            for p in changes:
                if p.previous:
                    saved = backup / p.previous.name
                    p.previous.rename(saved)
                    moved.append((saved, p.previous))
                target = plain(dest / p.key)
                require(not target.exists(), f"Folder appeared during installation: {target}")
                (stage / p.key).rename(target)
                installed.append(target)
            require(all(p.current for p in prepare(root, dest, keys, migrate)), "Verification failed")
        except BaseException:
            for target in reversed(installed):
                target.rename(stage / target.name)
            for saved, previous in reversed(moved):
                require(not previous.exists(), f"Restore manually from {saved}")
                saved.rename(previous)
            raise
    print(f"Verified {len(plans)} pets in {dest}")


def main():
    default = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "pets"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="pet IDs (all by default)")
    parser.add_argument("--pets-dir", type=Path, default=default, help="override the pets directory")
    parser.add_argument("--apply", action="store_true", help="write changes after validation")
    parser.add_argument("--migrate", action="store_true", help="back up and migrate recognized old copies")
    args = parser.parse_args()
    install(ROOT, args.pets_dir, args.ids, args.migrate, args.apply)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Install stopped: {exc}")
