# 霍林湾：网页版框架

固定机位 + 坦克操作的生存恐怖游戏。`npm install && npm run build` 生成 `dist/hollin-bay.html`，双击即可玩。

- `src/rooms.js` 关卡数据：房间、机位、门、物品、调查点、敌人。加场景主要改这里
- `src/data.js` 物品、武器、敌人的数值和文件文字
- `src/world.js` 碰撞、寻路、机位、预渲染背景与深度遮挡、后期
- `src/player.js` `src/enemies.js` 操作、射击、敌人行为
- `src/ui.js` 全部界面；`src/main.js` 主循环、存档、背包
- `assets/` 的背景由 `../tools/build_street.py` 渲染，再用 `../tools/make_plates.py` 转换

测试：`npm test`（各系统）、`node test/bot.mjs`（机器人用按键通关）、`node test/real.mjs <目录>`（真实键盘）。游戏里按 F1 显示碰撞和调查范围。
