# 人物工坊

离线把每个人物“雕”出来，再烘焙成游戏用的轻量模型。没有使用任何现成角色。

    python3 -m venv venv && venv/bin/pip install bpy numpy scipy scikit-image pillow
    venv/bin/python hairtex.py ../../web/assets/people/hair.webp     # 头发贴图，只需一次
    venv/bin/python cast.py nurse ../../web/assets/people            # 约 2–3 分钟一个

| 文件 | 作用 |
| --- | --- |
| `city.py` | 黑水市的十具身体：jason mei kane kane2 kane3 nora cleaner reaper reaper3 sturgeon。用法和 `cast.py` 一样；`FACE=1` 只烘脸，两分钟看一眼 |
| `cast.py` | 其余角色的设计：体型、脸、衣服、伤口、装备。要改人物就改这里 |
| `head.py` `body.py` | 脸、牙齿、躯干、四肢、手的雕刻 |
| `cloth.py` | 用 Blender 布料模拟把衣服真正“穿”到身上，得到褶皱 |
| `wardrobe.py` | 衣领、靴子、头发、配件 |
| `paint.py` | 皮肤、布、皮革、血肉的颜色、粗糙度和细节 |
| `figure.py` | 骨骼权重、减面、贴图展开、烘焙、导出 |

一个部件带 `layer='名字'` 时单独成为一层网格，游戏里从 `figure().layers` 取，可以脱落（收割者的胸甲、外壳、警徽）。`lining()` 把衣服底下的皮肤涂成衬衣颜色，抬手时腋下不会露肉。

设 `THREADS=2` 限制线程。设 `PEOPLE_CACHE=目录` 会保存布料模拟结果，只改颜色时重做会快很多。
`node test/look.mjs <人物目录> out.jpg nurse:idle,player:aim fbhp`（在 `web/` 下）几秒出一张棚拍图。

`face.obj` 是 MediaPipe 的标准脸部网格（Google，Apache License 2.0），用作五官位置的底子。
