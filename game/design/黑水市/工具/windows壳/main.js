// The game itself lies beside the program, in 游戏数据/game.html, so that both parts can be unpacked with the zip tool Windows brings along.
const { app, BrowserWindow, Menu, dialog } = require('electron'), path = require('node:path'), fs = require('node:fs');
app.commandLine.appendSwitch('ignore-gpu-blocklist');
app.setPath('userData', path.join(app.getPath('appData'), 'Blackwater'));
app.whenReady().then(() => {
  const base = app.isPackaged ? path.dirname(process.execPath) : process.env.BASE, file = path.join(base, 'data', 'game.html');
  if (!fs.existsSync(file)) { dialog.showErrorBox('缺少游戏数据', '没有找到 data\\game.html。\n请把“第二包”也解压到这个文件夹：\n' + base); return app.quit(); }
  Menu.setApplicationMenu(null);
  const w = new BrowserWindow({ width: 1280, height: 720, useContentSize: true, backgroundColor: '#000', title: '黑水市危机', show: false, webPreferences: { backgroundThrottling: false } });
  w.on('page-title-updated', (e) => e.preventDefault()); w.once('ready-to-show', () => w.show()); w.loadFile(file);
  w.webContents.on('before-input-event', (e, i) => { if (i.type === 'keyDown' && i.key === 'F11') { w.setFullScreen(!w.isFullScreen()); e.preventDefault(); } });
  if (process.env.SHOT) setTimeout(async () => { fs.writeFileSync(process.env.SHOT, (await w.webContents.capturePage()).toPNG()); app.quit(); }, 30000);
});
app.on('window-all-closed', () => app.quit());
