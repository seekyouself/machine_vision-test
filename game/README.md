# 固定机位生存恐怖游戏（原型）

风格参考 PS1 / NGC 时代的固定机位、坦克操作恐怖游戏；城市、店名和剧情均为原创。

场景用 Blender（Cycles）离线渲染成背景图和深度图，角色与僵尸在浏览器里实时渲染，靠深度图与背景互相遮挡。

## 目前进度

- [x] 街区场景：主街、后巷、三个机位（`street`、`alley`、`corner`）
- [ ] 1080p 成品背景
- [ ] 网页端：角色行走、坦克操作、机位切换、深度遮挡

## 重新生成背景

需要 Python 3.13 和 Inter 字体（路径见 `build_street.py` 里的 `FONT`）。单个渲染进程约占 5 GB 内存，不要同时开多个。

```bash
pip install bpy==5.3.1 OpenEXR pillow scipy
python game/tools/fetch_assets.py game/assets            # 约 356 MB，不入库
python game/tools/build_street.py game/assets game/render --cam street --size 960x540 --samples 8
python game/tools/grade.py game/render/street.exr game/render/street.png
```

`--save-blend` 会另存一份 `.blend`，可以在有显卡的电脑上打开渲染。

## 素材

模型与材质来自 [Poly Haven](https://polyhaven.com)，CC0 授权。
