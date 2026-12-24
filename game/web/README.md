# 黑水市：网页版

固定机位 + 坦克操作的生存恐怖游戏。`npm install && npm run build` 生成 `dist/blackwater.html`，双击即可玩。

- 设计在 `../design/黑水市/`：`flow.py` 生成 `flow.json`（房间、门、事件），`房间/*.json` 是每个房间的尺寸、门、机位、物件，`平面.json` 是地图上的楼层。`build.mjs` 每次都把它们写进 `src/campaign.js`，不要手改那个文件
- 房间数据比底图新的时候，构建会说 `waiting for new pictures`，游戏先用 `assets/rooms/` 里和旧底图配套的那份。`DRAFTS=1 node build.mjs` 生成 `dist/drafts.html`，全部用最新数据；`TRY=目录 node build.mjs` 生成 `dist/try.html`，用那个目录里的同名房间文件顶替。测试前面加上同样的变量，跑的就是那一份
- 剧情里的物件按文字找位置：`plot.js` 里 `x: '离心机'` 就是房间文件 `examine` 里 `what` 含有“离心机”的那一条，`p: '血库冷柜'` 就是 `items` 里 `where` 含有这几个字的那一条。改名前先搜一下。两个房间之间可以有好几扇门，按位置配对，编号是 `a_b`、`a_b.2`
- `src/rooms.js` 把上面两样合成关卡；没画好的房间先用方盒子代替（`src/plan.js` 里是平面图和地图的楼层）
- `src/plot.js` 每个房间里发生的事：调查点、谜题、过场；`src/story.js` 所有对白；`src/files.js` 文件；`src/guide.js` 目标列表和找路
- `src/stock.js` 每个房间的敌人和补给；`src/data.js` 物品、武器、敌人、首领招式的数值
- `src/fights.js` 九场首领战；`src/acts.js` 会动的机关；`src/enemies.js` 敌人行为；`src/actors.js` 站在房间里的活人（杰森、梅）
- `src/anim.js` `src/anim2.js` 手写的动作；`src/models.js` 模型；`src/dress.js` 每个角色用哪具身体、哪套动作，哪一层能掉下来
- `src/world.js` 碰撞、寻路、机位、预渲染背景与深度遮挡、后期；`src/vis.json` `src/solids.json` 旧房间的机位可见度和碰撞体
- `src/living.js` 人物身上的光和会动的画面；`src/score.js` 每个区域的声音和音乐；`src/fx.js` 血、火花、影子
- `src/player.js` 操作、射击；`src/ui.js` 全部界面；`src/main.js` 主循环、存档、背包；`src/testmenu.js` 测试菜单
- `assets/` 全部是预渲染素材，由 `../tools` 里的脚本生成（需要 Blender 的 `bpy`）：
  - `build_street.py` 街道，`render_rooms.py` 其余全部房间；`make_plates.py` 转成底图和深度图
  - `prints.py` 地毯、墙纸、报纸等印刷品；`ui_frame.py` 菜单机壳和标题字；`ui_items.py` 道具转盘图；`door_anim.py` 开门过场
  - `make_ui.py` 打包界面素材和字体。改了界面或文件里的文字后要重跑一次，否则新字会缺字形

测试（先 `npm run build`）：

- `node test/bot.mjs both end=a`（或 `end=b`）机器人只用按键通关，照着游戏里的目标走；两半同时跑
- `node test/bot.mjs real limit=110 runs=3` 不作弊通关，三个种子；`sum area` 是每个区域捡到和打掉的弹药
- `node test/bot.mjs fight=kane real runs=3` 单独一场首领战
- `npm test` 各系统；`reach.mjs` 每个物品、门、调查点都站得到；`softlock.mjs` 会不会卡死；`words.mjs` 用字检查；`hands.mjs` 两只手在枪上的位置；`corner.mjs` 被堵在墙角能不能出来；`testmenu.mjs` 测试菜单；`real.mjs <目录>` 真实键盘
- 画面：`seen.mjs` 哪些地方机位拍不到人或者人太小；`cover.mjs` 连遮挡一起算（要有底图）；`cuts.mjs` 走一遍看机位有没有来回跳；`ratio.mjs` 主光和补光的比例；`figure.mjs` 人物亮度；`sound.mjs` 每个声音的音量；`oldsaves.mjs` 房间改建以后旧存档还能不能站住
- 拍照：`fightshots.mjs` 首领战，`look.mjs` 单个人物，`stage.mjs out.png 房间 kind,kind` 把人物放进真实房间和艾琳并排，`menus.mjs` 菜单页，`rooms.mjs <目录> 房间,房间` 每个机位

游戏里按 F1 打开测试菜单。
