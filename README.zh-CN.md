# Codex Pets

[English](README.md) · [版本记录](CHANGELOG.md) · [素材来源](CREDITS.md)

亚托莉和牧濑红莉栖各有 Mini HD、全身高清和像素三款。每款都包含九组动作和 16 个环视方向。小窗口可以先试试 Mini HD，脸和手势占据了更大的画面。

**[下载六款合集](https://github.com/EricZheng1024/codex-pets/releases/latest/download/codex-pets.zip)** · [下载离线动作对比页](https://github.com/EricZheng1024/codex-pets/releases/latest/download/codex-pets-gallery.html) · [校验值](https://github.com/EricZheng1024/codex-pets/releases/latest/download/SHA256SUMS.txt)

<table>
  <thead>
    <tr>
      <th width="50%">九组动作</th>
      <th width="50%">16 个环视方向</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><img src="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu.gif" width="320" alt="亚托莉与红莉栖的 Mini HD、全身高清和像素版同步演示九组动作"></td>
      <td align="center"><img src="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu-gaze.gif" width="320" alt="六款桌宠按顺时针方向环视一圈"></td>
    </tr>
    <tr>
      <td align="center"><a href="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu.gif">单独查看动作 GIF</a></td>
      <td align="center"><a href="https://raw.githubusercontent.com/EricZheng1024/codex-pets/main/previews/atri-kurisu-gaze.gif">单独查看环视 GIF</a></td>
    </tr>
  </tbody>
</table>

九组动作依次为待机、右移、左移、挥手、跳跃、失落、等待、工作和检查。移动时，全身版会跑起来。Mini HD 里，亚托莉撑着桌沿探头，红莉栖则抱臂侧目。

## 单独下载

| 角色 | Mini HD | 全身高清 | 像素 |
| --- | --- | --- | --- |
| ATRI · 亚托莉 | [atri-mini-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/atri-mini-hd.zip) | [atri-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/atri-hd.zip) | [atri-pixel.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/atri-pixel.zip) |
| Kurisu · 牧濑红莉栖 | [kurisu-mini-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/kurisu-mini-hd.zip) | [kurisu-hd.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/kurisu-hd.zip) | [kurisu-pixel.zip](https://github.com/EricZheng1024/codex-pets/releases/latest/download/kurisu-pixel.zip) |

用浏览器打开下载的 HTML，六款可离线同步播放。选择「环视」并在任一角色上移动鼠标，或暂停后用方向键逐帧对比。克隆仓库后也可以在本地打开 [index.html](index.html)。

## 本地安装

1. 解压上面的安装包。每个文件夹的名字就是桌宠 ID。
2. 选择想安装的文件夹，放进 `~/.codex/pets/`。如果设置过 `CODEX_HOME`，使用 `$CODEX_HOME/pets/`。遇到同名目录，请先把旧目录备份到 `pets/` 之外。
3. 确认 `pet.json` 和 `spritesheet.webp` 直接位于对应的 ID 目录下，例如 `~/.codex/pets/atri-hd/pet.json`。重新打开桌宠列表。若仍未刷新，可重启 Codex。

本地安装不会改动 ChatGPT 账号中的桌宠和当前选择。

## 从旧版迁移

原来的 `atri` 改为 `atri-pixel`，`kurisu` 改为 `kurisu-hd`。另外两个 ID 不变。新旧目录同时留在 `pets/` 下可能会重复显示。

如果希望自动校验和备份，请在**克隆下来的仓库根目录**使用 Python 3.10 或更新版本运行以下命令。第一条只预览，第二条才实际安装。

```sh
python3 install.py --migrate
python3 install.py --migrate --apply
```

在命令末尾加上 ID 即可只安装一款。脚本会核对文件校验值，跳过已是最新版的目录。发现被修改的旧版本、无法识别的同名目录或新旧版本并存时会停止。旧目录整体保存在与 `pets/` 同级的 `pet-backups/<时间戳>/` 下。需要回退时，先将新版移出 `pets/`，再把对应的完整备份按原名放回去。

要核验下载的合集，请从同一版本下载 [SHA256SUMS.txt](https://github.com/EricZheng1024/codex-pets/releases/latest/download/SHA256SUMS.txt)，用 `shasum -a 256 codex-pets.zip` 计算并比对。

## 关于素材

本项目为非官方同人作品，改编素材的再分发许可尚未确认。详见[来源与致谢](CREDITS.md)。
