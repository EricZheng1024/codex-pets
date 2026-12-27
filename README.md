# Codex Pets

[简体中文](README.zh-CN.md) · [Release notes](CHANGELOG.md) · [Credits](CREDITS.md)

Choose Mini HD, full-body HD or pixel art for ATRI and Kurisu. All six companions have nine animations and 16 gaze directions. Try Mini HD in small windows for a closer view of faces and gestures.

**[Download all six](https://github.com/EricZheng1024/codex-pets/releases/latest/download/codex-pets.zip)** · [Offline motion gallery](https://github.com/EricZheng1024/codex-pets/releases/latest/download/codex-pets-gallery.html) · [Checksums](https://github.com/EricZheng1024/codex-pets/releases/latest/download/SHA256SUMS.txt)

<table>
  <thead>
    <tr>
      <th width="50%">Nine animations</th>
      <th width="50%">16 gaze directions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><img src="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu.gif" width="320" alt="ATRI and Kurisu in Mini HD, full-body HD and pixel art performing all nine animations"></td>
      <td align="center"><img src="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu-gaze.gif" width="320" alt="All six companions following a clockwise circle"></td>
    </tr>
    <tr>
      <td align="center"><a href="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu.gif">Open animation GIF</a></td>
      <td align="center"><a href="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu-gaze.gif">Open gaze GIF</a></td>
    </tr>
  </tbody>
</table>

The loop shows idle, move right, move left, wave, jump, sad, wait, work and review. The full-body companions run when moved. In Mini HD, ATRI leans in for a look and Kurisu folds her arms and glances sideways.

## Pick a companion

| Character | Mini HD | Full-body HD | Pixel art |
| --- | --- | --- | --- |
| ATRI · アトリ | [atri-mini-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/atri-mini-hd.zip) | [atri-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/atri-hd.zip) | [atri-pixel.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/atri-pixel.zip) |
| Kurisu Makise · 牧瀬紅莉栖 | [kurisu-mini-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/kurisu-mini-hd.zip) | [kurisu-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/kurisu-hd.zip) | [kurisu-pixel.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/kurisu-pixel.zip) |

Save the gallery HTML and open it in a browser to compare all six offline. Choose **Gaze** and move the pointer over a companion. Pause and use the arrow keys to check individual frames. If you cloned this repository, you can also open [index.html](index.html) locally.

## Install locally

1. Extract a download above. Each folder is named after its pet ID.
2. Copy the folders you want into `~/.codex/pets/`, or `$CODEX_HOME/pets/` if configured. If a folder already exists, back it up outside the pets directory first.
3. Check that `pet.json` and `spritesheet.webp` are directly inside the ID folder, for example `~/.codex/pets/atri-hd/pet.json`. Reopen the companion picker. If the list is stale, restart Codex.

This installs local files only. Your ChatGPT account and its selected companion are separate.

## Upgrade from the original folders

`atri` became `atri-pixel` and `kurisu` became `kurisu-hd`. The other two IDs stayed the same. Avoid keeping both old and new copies in the pets directory.

For a checked installation, run these commands **from a repository checkout** with Python 3.10 or later. The first command previews the changes. The second applies them.

```sh
python3 install.py --migrate
python3 install.py --migrate --apply
```

Append an ID to install just that pet. The installer verifies file hashes, skips current copies and stops on unrecognized or conflicting folders. It saves complete recognized originals in `pet-backups/<timestamp>/` next to the pets directory. To undo a migration, move the new copies out of `pets/` and put the saved folders back under their original names.

For SHA-256 verification, download [SHA256SUMS.txt](https://github.com/EricZheng1024/codex-pets/releases/latest/download/SHA256SUMS.txt) from the same release and compare the matching entry with `shasum -a 256 codex-pets.zip`.

## Artwork

This is an unofficial fan project. Permission to redistribute the adapted artwork remains unconfirmed. See [credits and provenance](CREDITS.md).
