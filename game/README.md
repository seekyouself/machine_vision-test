# 霍林湾：固定机位生存恐怖游戏（试玩版）

风格参考 PS1 / NGC 时代的固定机位、坦克操作恐怖游戏；城市、店名和剧情均为原创。

场景用 Blender（Cycles）离线渲染成背景图和深度图，角色与僵尸在浏览器里实时渲染，靠深度图与背景互相遮挡。
玩法、操作和测试见 `web/README.md`。

## 场景

坎纳里街：管理员室、公寓走廊、仓库、街道、马洛餐馆和后厨、科尔文药店、奥尔德旅馆大堂与二楼（203 室、经理室）
海关大街：地下停车场、老公寓楼梯间、304 室、301 室、海关大街、海港分局、侦探室、局长办公室、奥尔德公园
医院：急诊、病案室、楼梯间、C 隔离病区、配药室、停尸间、手术室（护士长）
地下：地铁站、末班列车、检修隧道、泵房、污水处理厂、沉淀池（沉渠者）、地下四层（04 号）、沃斯的办公室、三号码头（04 号终形）

共 36 个房间、99 个机位。房间之间靠钥匙、机关和单向门闩连成环，需要折返；游戏内的地图和目标会指路。

## 直接玩

下载 `release/hollin-bay.zip`，解压后双击里面的 HTML（建议用电脑上的 Chrome 或 Edge）。攻略见 `release/攻略.md`。

## 重新生成背景

需要 Python 3.13。单个渲染进程约占 2–5 GB 内存。

```bash
pip install bpy==5.3.1 OpenEXR pillow scipy fonttools
python game/tools/fetch_assets.py game/assets                       # 约 800 MB，不入库
python game/tools/prints_story.py <字体目录> game/assets/prints       # 血手印、涂鸦、招牌、照片
(cd game/web && node scripts/bodies.mjs ../assets/bodies.json)       # 倒下的人的姿势
python game/tools/render_rooms.py game/assets game/render --cam hospital1 hospital2 --size 1280x720 --samples 24
python game/tools/build_street.py game/assets game/render --cam street --size 1280x720 --samples 24
python game/tools/make_plates.py game/render game/web/assets hospital1 hospital2
```

`render_rooms.py --room hospital --save-blend` 会另存一份 `.blend`，可以在有显卡的电脑上打开渲染。

| 文件 | 内容 |
| --- | --- |
| `interiors.py` | 公寓、仓库、旅馆，以及墙、门、灯等基础构件 |
| `rooms_city.py` | 医院、停车场、304 室、公园 |
| `rooms_under.py` | 地铁站、列车、污水处理厂、实验室 |
| `rooms_civic.py` | 老公寓楼梯间、海关大街、警局、侦探室、医院楼梯间 |
| `rooms_deep.py` | 病区、配药室、停尸间、手术室、隧道、沉淀池、码头 |
| `rooms_side.py` | 餐馆、后厨、药店、旅馆二楼、301 室、局长室、病案室、泵房、沃斯的办公室 |
| `cover.py` | 用射线检查机位死角，并量出碰撞体 |
| `sets.py` | 城市场景共用的材质和道具 |
| `aftermath.py` | 尸体、血迹、弹孔、瓦砾、行李、蜡烛等事发痕迹 |
| `decay.py` | 给所有材质统一加灰尘、霉斑、水渍和褪色 |

## 素材

人物由 `tools/people` 离线雕刻、穿衣、烘焙而成（见该目录的 README）；五官位置参考 MediaPipe 标准脸部网格，Apache License 2.0。

场景模型与材质来自 [Poly Haven](https://polyhaven.com)，CC0 授权。

字体：思源宋体（Noto Serif SC，SIL OFL 1.1）和 Special Elite（Apache License 2.0），只嵌入用到的字。

## 动作数据

`web/assets/clips.bin` 里的 28 段动作来自 Quaternius 的 Universal Animation Library 1 与 2（CC0 1.0，标准版），由 `tools/motion/retarget.py` 重定向到游戏骨架：

    python tools/motion/retarget.py web/assets/clips.bin AnimationLibrary_Godot_Standard.glb UAL2_Standard.glb

`node test/strip.mjs assets/people out.jpg player:run,shambler:zwalk`（在 `web/` 里运行）把任意动作或状态拍成八格连续图，并量出脚底打滑的速度。
