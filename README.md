# BLUE SHIFT · 移动固态硬盘

ClawHunt #5571 · BB-0417/2730 · 商业广告 · Blender 4.5.3 LTS

全片 60 秒，1920 × 1080，24 fps。六个镜头分别展示整机环绕、金属倒角、拉丝与容量刻字、USB-C 接口与读写灯、盘体翻转和正面定格。

[60 秒审片](https://github.com/wsd465/blue-shift-5571/releases/download/v1.0/BlueShift_60s_review.mp4) · [1080p 成片](https://github.com/wsd465/blue-shift-5571/releases/download/v1.0/BlueShift_60s_1080p24.mp4) · [10 秒首镜](BB-0417/08_preview/SH010_review.mp4) · [分镜表](BB-0417/shotlist.csv) · [交付说明](BB-0417/交付说明.md)

![六个镜头的首帧、中间帧和尾帧](BB-0417/08_preview/BlueShift_Contact.jpg)

## 下载完整工程

仓库中可直接查看六个独立镜头、两份剪辑工程、说明和核验记录。要播放图序剪辑并使用全部音轨，请按以下步骤恢复 [v1.0 全部附件](https://github.com/wsd465/blue-shift-5571/releases/tag/v1.0)。

1. 下载并解压 [v1.0 源码包](https://github.com/wsd465/blue-shift-5571/archive/refs/tags/v1.0.zip)，保留同一目录中的 `restore.py`、`parts.json` 和 `Volumes.sha256`。准备 Python 3.11 或更高版本及 30 GB 可用空间，无需安装额外软件包。
2. 在脚本所在目录打开终端，运行 `python restore.py ./restored`。脚本会下载并校验 678 个分片，依次合并为一个主包和六个图序包，逐包校验并解压。中断后在原目录重新运行即可续传。
3. 已经下载全部分片时，将文件保留原名并放在同一目录，运行 `python restore.py ./restored --parts-dir ./parts`。请保持清单中的顺序。
4. 运行 `python restore.py --check ./restored/BB-0417` 可再次检查恢复结果。共 1,517 个文件，其中 1,516 个文件的校验值列在 `SHA256SUMS.txt` 中。每镜为 0001 至 0240 的 RGB 16 位 PNG，共 1,440 帧。

## 查看与编辑

| 用途 | 在 restored/BB-0417 中打开 |
| --- | --- |
| 正式成片 | `07_output/BlueShift_60s_1080p24.mp4` |
| 编辑模型、骨骼、灯光及相机 | `01_project/SH010.blend` 至 `SH060.blend` |
| 按场景剪辑 | `05_edit/BlueShift_60s.blend` |
| 回放最终图序 | `05_edit/BlueShift_PNG_Master.blend` |
| 配乐、拟音与混音 | `06_audio/` |

[分卷恢复记录](restore-check.json) · [18 帧重渲对比](BB-0417/08_preview/Checks/reproduction.csv) · [媒体检查](BB-0417/08_preview/Checks/media.json) · [验收表](BB-0417/通用验收表.csv) · [素材清单](BB-0417/02_assets/第三方素材BOM.csv) · [权属与授权](BB-0417/权属与授权说明.md) · [交付范围](BB-0417/合同附件_交付范围.md)

公开下载用于本单交付与核验。授权范围以订单和双方约定为准。
