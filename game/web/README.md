# 霍林湾：网页版框架

固定机位 + 坦克操作的生存恐怖游戏。`npm install && npm run build` 生成 `dist/hollin-bay.html`，双击即可玩。

- `src/rooms.js` 关卡数据：房间、机位、门、物品、调查点、敌人。加场景主要改这里
- `src/rooms_city.js` `src/rooms_civic.js` `src/rooms_deep.js` `src/rooms_side.js` 其余房间；`src/kitroom.js` 房间文件共用的小工具；`src/story.js` 开场和结尾
- `src/data.js` 物品、武器、敌人的数值和文件文字
- `src/world.js` 碰撞、寻路、机位、预渲染背景与深度遮挡、后期
- `src/guide.js` 目标列表、找路；`src/vis.json` 每个机位在每一格地面能看清主角几成，用来选机位（`node test/cover.mjs --write` 生成，加机位或换图后要重跑）；`src/solids.json` 从场景模型量出的碰撞体
- `src/player.js` `src/enemies.js` 操作、射击、敌人行为
- `src/ui.js` 全部界面；`src/main.js` 主循环、存档、背包
- `assets/` 全部是预渲染素材，由 `../tools` 里的脚本生成（需要 Blender 的 `bpy`）：
  - `build_street.py` 街道，`render_rooms.py` 其余全部房间；`make_plates.py` 转成底图和深度图
  - `prints.py` 地毯、墙纸、报纸等印刷品；`ui_frame.py` 菜单机壳和标题字；`ui_items.py` 道具转盘图；`door_anim.py` 开门过场
  - `make_ui.py` 打包界面素材和字体。改了界面或文件里的文字后要重跑一次，否则新字会缺字形

测试（先 `npm run build`）：

- `npm test` 各系统和主线流程；`node test/reach.mjs` 每个物品、门、调查点都站得到；`node test/cover.mjs` 机位死角
- `node test/bot.mjs [abcdef]` 机器人分六段用按键通关，没有预设路线，只照着游戏里的目标和路线指引走
- `node test/hands.mjs` 两只手在枪上的位置
- `node test/real.mjs <目录>` 真实键盘；`node test/testmenu.mjs` 测试菜单
- 拍照：`menus.mjs` 所有菜单页，`rooms.mjs <目录> 房间,房间` 每个机位，`cast.mjs` 角色立绘，`look.mjs` 单个人物，`strip.mjs` 动作连续图，`show.mjs` 展示图

游戏里按 F1 打开测试菜单。
