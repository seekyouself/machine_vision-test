# 官方模型与迁移学习模型对比报告

生成时间：2026-08-17 23:32:24

## 测试条件

- 测试集：`datasets/aau_weather_vehicle/images/test`
- 测试图片：263 张
- 真实车辆目标：775 个
- 图片尺寸：640×640，GPU：`device=0`
- 置信度阈值：0.25，IoU 匹配阈值：0.5
- 官方模型只保留 COCO 的 motorcycle/car/bus/truck，再统一按“车辆”计算

## 模型

| 模型 | 权重 |
|---|---|
| 官方模型 | `E:\车辆检测\model\yolov8n.pt` |
| 迁移学习模型 | `E:\车辆检测\runs\aau_weather_yolov8n-3060-4\weights\best.pt` |

## 指标对比

| 模型 | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| 官方模型 | 0.7722 | 0.1794 | 0.2580 | 0.1719 |
| 迁移学习模型 | 0.7701 | 0.4323 | 0.5677 | 0.3106 |
| 迁移学习模型 - 官方模型 | -0.0021 | 0.2529 | 0.3097 | 0.1387 |

## 结论

重点看 mAP50-95 和 Recall。mAP50-95 更高表示定位更准确，Recall 更高表示漏检更少。最终还应打开两组预测图片，检查雨天、雪天、夜间和远距离车辆。

## 结果目录

本报告：`runs/model_comparison/comparison_report.md`

预测示例图：`runs/model_comparison/predictions/official` 和 `runs/model_comparison/predictions/transfer`
