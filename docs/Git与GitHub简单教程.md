# Git 与 GitHub 简单教程

本文以本车辆检测项目为例，介绍如何使用 Git 管理代码，并将代码上传到 GitHub。

## 一、Git 和 GitHub 是什么

Git 是安装在电脑上的版本管理工具，可以记录修改历史、回退版本和同步代码。

GitHub 是存放 Git 仓库的网络平台。它适合备份代码，并在多台电脑之间同步项目。GitHub 不会自动实时同步本地文件，通常需要使用 push 上传、pull 下载。

## 二、安装 Git

Windows 下载地址：

<https://git-scm.com/download/win>

安装时保持默认选项即可。安装完成后，重新打开 PowerShell，检查：

```powershell
git --version
```

如果显示 `git version 2.xx.x`，说明安装成功。

## 三、第一次配置 Git

只需要配置一次：

```powershell
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

含义：

- `git config`：修改 Git 配置。
- `--global`：对当前电脑的所有项目生效。
- `user.name`：提交记录中显示的名字。
- `user.email`：提交记录中显示的邮箱。

查看配置：

```powershell
git config --global --list
```

## 四、创建 GitHub 仓库

在 GitHub 中创建仓库，例如：

<https://github.com/seekyouself/->

建议设置为 `Private`。如果本地已经有项目，创建仓库时最好不要自动添加 README、License 或 .gitignore，这样首次上传更简单。

## 五、首次连接本地项目和 GitHub

打开 PowerShell：

```powershell
cd E:\车辆检测
```

初始化 Git：

```powershell
git init
```

`git init` 会在当前目录创建隐藏的 `.git` 文件夹，用来保存版本历史。

设置主分支：

```powershell
git branch -M main
```

连接 GitHub 仓库：

```powershell
git remote add origin https://github.com/seekyouself/-.git
```

这里：

- `remote`：管理远程仓库。
- `add`：添加远程仓库。
- `origin`：远程仓库的本地简称。
- 最后的 URL：GitHub 仓库地址。

检查连接：

```powershell
git remote -v
```

如果提示 `remote origin already exists`，改用：

```powershell
git remote set-url origin https://github.com/seekyouself/-.git
```

## 六、只上传指定文件夹

本项目只上传：

```text
app/
docs/
model/
runs/
tools/
```

执行：

```powershell
git add app docs model runs tools
```

`git add` 会把指定文件放入“暂存区”，表示准备提交。

检查内容：

```powershell
git status
```

确认主要只有上述五个文件夹后，再继续。不要随便使用 `git add .`，否则可能把虚拟环境、数据集和视频也加入。

## 七、提交并上传

创建本地版本：

```powershell
git commit -m "上传车辆检测项目"
```

含义：

- `git commit`：保存一次版本记录。
- `-m`：添加提交说明。
- 引号中的文字：说明本次修改内容。

上传到 GitHub：

```powershell
git push -u origin main
```

含义：

- `git push`：把本地提交上传到远程仓库。
- `origin`：目标远程仓库。
- `main`：目标分支。
- `-u`：记住本地分支与远程分支的对应关系。

## 八、以后修改项目时

修改代码后执行：

```powershell
cd E:\车辆检测
git status
git add app docs model runs tools
git commit -m "说明本次修改内容"
git push
```

日常流程就是：

```text
先 pull，修改代码，再 add、commit、push
```

如果只修改了 app 和 tools，可以只提交它们：

```powershell
git add app tools
git commit -m "优化车辆检测逻辑"
git push
```

## 九、在另一台电脑上使用

第一次下载项目：

```powershell
git clone https://github.com/seekyouself/-.git
```

`git clone` 会把 GitHub 仓库复制到电脑，并自动建立远程连接。

之后获取另一台电脑上传的最新代码：

```powershell
git pull
```

在第二台电脑修改后上传：

```powershell
git add app docs model runs tools
git commit -m "在第二台电脑修改项目"
git push
```

开始工作前建议先执行：

```powershell
git pull
```

## 十、查看历史和撤销修改

查看提交历史：

```powershell
git log --oneline
```

查看当前状态：

```powershell
git status
```

查看最近一次修改：

```powershell
git show
```

如果文件还没有提交，想丢弃修改：

```powershell
git restore 文件路径
```

例如：

```powershell
git restore app\vehicle_gui.py
```

注意：这会丢弃该文件未提交的修改。

## 十一、常见问题

### git 不是命令

说明 Git 没有安装，或者安装后 PowerShell 没有重新打开。安装 Git 后关闭并重新打开 PowerShell。

### nothing to commit

说明没有新的修改，或者修改的文件没有包含在 `git add` 中。

### rejected 或 fetch first

说明 GitHub 上存在本地没有的提交。先执行：

```powershell
git pull --rebase origin main
git push
```

### 两台电脑同时修改同一个文件

Git 可能产生冲突。打开冲突文件，处理以下标记之间的内容：

```text
<<<<<<<
本地内容
=======
远程内容
>>>>>>>
```

处理完成后：

```powershell
git add 冲突文件路径
git commit -m "解决合并冲突"
git push
```

## 十二、不建议上传的内容

不要上传：

```text
.venv/       Python 虚拟环境
.uv-cache/   uv 下载缓存
videos/      原始视频
datasets/    数据集
__pycache__/ Python 缓存
```

这些内容通常很大。GitHub 主要保存代码、文档、配置和必要的小型模型；数据集、视频和运行环境建议使用服务器、网盘或 Syncthing 保存。

