# Codex Pets

[简体中文](README.zh-CN.md)

A collection of animated companions for Codex. Each pet comes in two styles, with nine animations and 16 directions of gaze.

| Animations | Following the pointer |
| :---: | :---: |
| ![ATRI and Kurisu performing nine animations in HD and pixel art](previews/atri-kurisu.gif) | ![ATRI and Kurisu looking in 16 directions](previews/atri-kurisu-gaze.gif) |

## Choose a pet

Each link opens a complete package. The name in parentheses is its installation folder.

| Character | HD | Pixel art |
| --- | --- | --- |
| ATRI · アトリ | [HD](pets/atri/hd/) (`atri-hd`) | [Pixel](pets/atri/pixel/) (`atri`) |
| Kurisu Makise · 牧瀬紅莉栖 | [HD](pets/kurisu/hd/) (`kurisu`) | [Pixel](pets/kurisu/pixel/) (`kurisu-pixel`) |

## Restore a pet locally

1. Pick a style above. Check for an existing folder with the same ID under `~/.codex/pets/` and back it up before replacing it.
2. Copy the package to a folder named after its ID. For example, ATRI HD belongs in `~/.codex/pets/atri-hd/`.
3. Keep `pet.json` and its referenced WebP file together, directly inside that folder.

## Development and packaging

Keep source artwork, prompts, review notes and backups in `private/`. Git ignores that directory locally. Back it up separately. Review the staged changes and the repository history before publishing.

Run from a Git checkout with Python 3.9 or later and Git installed.

```sh
python3 scripts/package.py
python3 scripts/package.py --build
```

The first command checks the index for ignored files, looks for local-only directories in local Git history and checks the packages in `HEAD`. It checks paths, not file contents for secrets. The second also writes one ZIP per pet and a combined ZIP under `dist/<commit>/`. Each package contains only the committed `pet.json` and its WebP image. The script leaves existing builds untouched.

Local installation and ChatGPT account updates are separate steps. Verify the account copy after each update.

## Artwork

This unofficial fan project adapts community pets with AI-assisted redraws and animation refinements. Character rights remain with their respective owners. Permission to redistribute the adapted artwork has yet to be confirmed.
