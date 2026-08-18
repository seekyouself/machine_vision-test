# 车辆检测与计数项目

基于 YOLO、OpenCV 和 Python 的车辆检测、目标跟踪与穿线计数项目。

## 功能

- 检测视频中的车辆
- 支持小汽车、摩托车、公交车和卡车等类别
- 使用质心方法进行目标跟踪
- 统计车辆穿过指定计数线的数量
- 提供图形界面选择视频并查看检测结果
- 提供天气数据集转换、训练和模型对比工具

## 目录结构

```text
app/        主程序和图形界面
docs/       项目说明、学习资料和 Git 教程
model/      YOLO 模型文件
runs/       训练结果和实验报告
tools/      数据转换、训练和模型分析工具
```

以下内容不放入 GitHub：

```text
.venv/      Python 虚拟环境
.uv-cache/  uv 下载缓存
datasets/   数据集
videos/     原始视频
__pycache__/ Python 缓存
```

## 环境要求

- Windows 10/11
- Python 3.10 或更高版本
- Git
- 可选：NVIDIA GPU 和 CUDA

建议使用项目已有的 Python 虚拟环境。如果需要重新创建环境，可以执行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install ultralytics opencv-python pillow
```

如果 PowerShell 禁止激活脚本，可以直接使用虚拟环境中的 Python：

```powershell
.\.venv\Scripts\python.exe -m pip install ultralytics opencv-python pillow
```

## 运行图形界面

在项目根目录执行：

```powershell
python app\vehicle_gui.py
```

启动后，在图形界面中选择视频文件，程序会进行车辆检测、跟踪和计数。

也可以使用虚拟环境中的 Python：

```powershell
.\.venv\Scripts\python.exe app\vehicle_gui.py
```

程序默认从 `model/` 目录加载模型。请确认模型文件名和 `app/vehicle_app_simplified.py` 中的配置一致。

## 训练天气车辆模型

训练脚本：

```powershell
python tools\train_auu_weather.py
```

训练数据配置默认位于：

```text
datasets/aau_weather_vehicle/data.yaml
```

训练结果默认保存到：

```text
runs/
```

训练需要较多显存和磁盘空间。没有 NVIDIA GPU 时，需要根据本机环境调整脚本中的 `device` 参数。

## 常用工具

```text
tools/convert_aau_coco_to_yolo.py   将 COCO 标注转换为 YOLO 格式
tools/extract_weather_frames.py     从视频提取天气场景帧
tools/preview_yolo_labels.py        预览 YOLO 标签
tools/compare_models.py              对比不同模型结果
tools/train_auu_weather.py           训练天气车辆模型
```

## GitHub 同步

首次上传指定目录：

```powershell
git add app docs model runs tools
git commit -m "上传车辆检测项目"
git push
```

另一台电脑第一次下载：

```powershell
git clone https://github.com/seekyouself/-.git
```

日常同步：

```powershell
git pull
```

修改后上传：

```powershell
git add app docs model runs tools
git commit -m "说明本次修改"
git push
```

## 注意事项

- 不要上传 `.venv`、`.uv-cache`、视频和数据集，它们体积较大。
- 不要把密码、Token 或其他隐私信息写入代码。
- GitHub 仓库建议设置为 Private。
- GitHub 用于代码版本管理，不是实时文件夹同步工具。
- 重要数据请另做备份。

