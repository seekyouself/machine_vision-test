# AAU Weather 车辆检测迁移学习训练报告

## 1. 结论摘要

本次训练已正常完成，使用 YOLOv8n 预训练模型在 AAU Weather Vehicle 数据集上进行了迁移学习。

- 实际训练轮数：50 轮
- 训练图片：961 张
- 验证图片：772 张
- 验证目标数量：4511 个
- 训练设备：NVIDIA GeForce RTX 3060 Laptop GPU（`device=0`）
- 训练耗时：约 15 分 27 秒
- 输入尺寸：640×640
- Batch size：8
- Worker：4
- 自动混合精度：开启
- 最佳模型：`runs/aau_weather_yolov8n-3060-4/weights/best.pt`
- 最后一轮模型：`runs/aau_weather_yolov8n-3060-4/weights/last.pt`

## 2. 验证结果

| 类别 | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| all | 0.621 | 0.298 | 0.282 | 0.181 |
| car | 0.717 | 0.619 | 0.637 | 0.411 |
| bus | 0.329 | 0.260 | 0.188 | 0.131 |
| truck | 0.437 | 0.313 | 0.305 | 0.181 |
| motorcycle | 1.000 | 0.000 | 0.000 | 0.000 |

`car` 表现最好；`bus` 和 `truck` 一般；`motorcycle` 验证目标只有 11 个，样本太少，当前结果不稳定。整体 Recall 只有 0.298，说明漏检仍然较多，当前模型不建议直接替换官方模型。

## 3. 训练配置

完整配置在 `runs/aau_weather_yolov8n-3060-4/args.yaml`：

```yaml
model: model/yolov8n.pt
epochs: 50
batch: 8
imgsz: 640
device: '0'
workers: 4
patience: 15
pretrained: true
amp: true
```

## 4. 训练过程配图

![训练结果曲线](../runs/aau_weather_yolov8n-3060-4/results.png)

![标签分布](../runs/aau_weather_yolov8n-3060-4/labels.jpg)

![混淆矩阵](../runs/aau_weather_yolov8n-3060-4/confusion_matrix.png)

![归一化混淆矩阵](../runs/aau_weather_yolov8n-3060-4/confusion_matrix_normalized.png)

![PR 曲线](../runs/aau_weather_yolov8n-3060-4/BoxPR_curve.png)

| 真实标签 | 模型预测 |
|---|---|
| ![验证标签](../runs/aau_weather_yolov8n-3060-4/val_batch0_labels.jpg) | ![验证预测](../runs/aau_weather_yolov8n-3060-4/val_batch0_pred.jpg) |

## 5. 重要文件

```text
runs/aau_weather_yolov8n-3060-4/
├─ weights/best.pt                 最佳模型，优先使用
├─ weights/last.pt                 最后一轮模型
├─ args.yaml                       训练参数
├─ results.csv                     每轮训练指标
├─ results.png                     训练曲线
├─ confusion_matrix.png            混淆矩阵
├─ confusion_matrix_normalized.png 归一化混淆矩阵
├─ labels.jpg                      标签分布
└─ val_batch0_pred.jpg             验证集预测示例
```

## 6. 总结

本次迁移学习流程、GPU 配置和训练过程均正常完成。模型已经具备车辆检测能力，但能力主要集中在 `car` 类别，整体指标偏低。下一步应在同一测试集上比较官方旧模型和本次的 `best.pt`，再决定是否继续补数据和训练。
