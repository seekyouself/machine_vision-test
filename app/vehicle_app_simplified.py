"""车辆检测与计数 —— 功能实现文件。

包含:参数配置、YOLO 检测、质心跟踪、穿线计数、视频主流程。
界面代码在 vehicle_gui.py 中,本文件不依赖任何界面代码。

数据流:视频帧 -> YOLO 检测 -> 质心跟踪 -> 穿线计数 -> 回调显示
"""

import math    #标准数学库
import os      #操作系统库函数
import time

import cv2     #opencv库函数
from ultralytics import YOLO


# ============================================================
# 1. 参数配置
# ============================================================

class AppConfig:
    """所有可调参数集中在这里,界面和主流程共享同一个配置对象。"""

    def __init__(self):
        # ---- 检测参数 ----
        self.confidence = 0.25          # 置信度阈值:低于它的检测框会被过滤
        self.nms_iou = 0.45             # NMS 阈值:越小越容易删除重叠的重复框
        self.image_size = 640           # YOLO 输入尺寸:越大越准,但速度越慢

        # ---- 计数线参数 ----
        self.line_ratio = 0.8           # 计数线位置比例(横线按高度,竖线按宽度)
        self.line_orientation = "horizontal"  # horizontal=横线(上下穿),vertical=竖线(左右穿)
        self.direction = "down"         # 横线用 down/up,竖线用 right/left

        # ---- 跟踪参数 ----
        self.max_lost = 12              # 连续漏检多少帧后删除该 ID
        self.max_distance = 70          # 两帧质心之间的最大匹配距离

        # ---- 车辆类别(COCO 编号 -> 名称) ----
        self.vehicle_classes = {
            2: "小汽车",
            3: "摩托车",
            5: "公交车",
            7: "卡车",
        }

        # ---- 模型路径:随程序一起发布 ----
        self.model_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "model",
            "yolov8n.pt",
        )


# ============================================================
# 2. YOLO 检测
# ============================================================

class VehicleDetector:
    """检测器:输入一帧图像,输出车辆框列表。模型只加载一次。"""

    def __init__(self, config):
        # 模型在构造函数里加载一次,绝对不能放进逐帧循环。
        self.model = YOLO(config.model_path)  #yolo模型
        self.confidence = config.confidence
        self.nms_iou = config.nms_iou
        self.image_size = config.image_size
        self.vehicle_classes = config.vehicle_classes

    def detect(self, frame):
        result = self.model.predict(
            frame,
            conf=self.confidence,
            iou=self.nms_iou,
            classes=list(self.vehicle_classes.keys()),
            imgsz=self.image_size,
            verbose=False,
        )[0]  # type: ignore

        detections = []
        #遍历整个返回组列表，记录下检测到的结果
        for box in result.boxes:
            # YOLO 的坐标是 (x1, y1, x2, y2),转成跟踪器使用的 (x, y, w, h)
            x1, y1, x2, y2 = [int(v) for v in box.xyxy[0].tolist()]

            class_id = int(box.cls[0])  #cls是张量格式，返回类别编号

            #记录一帧里面的数据信息，包括检测的目标坐标，
            detections.append({
                "box": (x1, y1, x2-x1, y2-y1),  #坐标
                "class_name": self.vehicle_classes[class_id],
                "confidence": float(box.conf[0]),
            })
        return detections


# ============================================================
# 3. 质心跟踪与穿线计数
# ============================================================
#计算质心坐标
def centroid(box):
    """检测框中心点。"""
    x, y, w, h = box
    return (x + w // 2, y + h // 2)


class Track:

    #初始化类的时候记录每一帧的质心坐标，丢失帧数和历史位置，方便进行轨迹的跟踪和计数
    def __init__(self, position):
        self.position = position    # 最近一次质心坐标
        self.lost = 0               # 连续没有匹配到检测框的帧数


class CentroidTracker:
    """质心跟踪器:用最近邻匹配把检测框和已有 ID 关联起来。"""
        #先初始化最大丢失帧数，最大匹配距离，下一ID和轨迹字典
    def __init__(self, config):
        self.max_lost = config.max_lost
        self.max_distance = config.max_distance
        self.next_id = 0
        self.tracks = {}            # ID -> Track
    
    def update(self, boxes):
        """输入当前帧的所有检测框,返回 {ID: box}。"""
        #保存质心坐标
        centers = [centroid(box) for box in boxes]

        assigned = {}     #最后返回一个带id和质心坐标的字典

        unused = set(range(len(boxes)))     #还没被匹配的检测框下标

        # 第一步:让每个旧 ID 找距离最近且未被占用的框
        for track_id, track in list(self.tracks.items()):
            #初始化最近的框
            best_index = None
            best_distance = self.max_distance
            #遍历为匹配的列表，拿到序号找到对应坐标与最大距离进行对比，得到这一帧与上一帧对应的id进行匹配
            for index in unused:
                distance = math.dist(track.position, centers[index])
                if distance < best_distance:
                    best_distance = distance
                    best_index = index
            if best_index is None:
                track.lost += 1             # 没找到匹配,记一次丢失
                continue
            #更新新的质心坐标和丢失帧数
            track.position = centers[best_index]
            track.lost = 0
            assigned[track_id] = boxes[best_index]
            unused.remove(best_index)

        # 第二步:没被匹配的框视为新出现的车辆
        for index in unused:
            track_id = self.next_id
            self.next_id += 1
            self.tracks[track_id] = Track(centers[index])
            assigned[track_id] = boxes[index]

        # 第三步:连续多帧丢失的 ID 删掉
        for track_id in list(self.tracks):
            if self.tracks[track_id].lost > self.max_lost:
                del self.tracks[track_id]
        return assigned
    
    def reset(self):
        """清空所有轨迹,重新播放或跳帧后必须调用。"""
        self.next_id = 0
        self.tracks.clear()

class CountingLine:
    """计数线:判断车辆是否按指定方向穿过,同一辆车只计一次。"""

    def __init__(self, config, width, height):
        #计数线方向
        self.orientation = config.line_orientation
        #能够计数的方向
        self.direction = config.direction
            # 横线位置 = 画面高度的比例
        if self.orientation == "horizontal":
            self.line_position = int(height * config.line_ratio)
        else:
            #竖线位置 = 画面宽度的比例
            self.line_position = int(width * config.line_ratio)
        #计数
        self.count = 0
        self.crossed_ids = set()    # 已经穿过计数线的 ID,防止重复计数

    def check_crossing(self, track_id, previous_position, current_position):
        """返回 True 表示这次穿线应该计数。previous_position: 上一帧的位置;current_position: 当前帧的位置。 """
        if track_id in self.crossed_ids or previous_position is None:
            return False
        # 横线的正方向是 down,竖线的正方向是 right
        if self.orientation == "horizontal":
            forward = (self.direction == "down")
        else:
            forward = (self.direction == "right")
        # 跨过计数线 = 上一帧在线的一侧,当前帧已经在线的另一侧
        if forward:
            crossed = previous_position < self.line_position <= current_position
        else:
            crossed = previous_position > self.line_position >= current_position
        if crossed:
            self.count += 1
            self.crossed_ids.add(track_id)
        return crossed

    def reset(self):
        """清零统计结果,但保留计数线位置。"""
        self.count = 0
        self.crossed_ids.clear()


# ============================================================
# 4. 视频主流程
# ============================================================

def find_nearest_detection(box, detections):
    """在检测结果里找质心与 box 最近的项,用来取类别和置信度。"""
    bx, by, bw, bh = box
    center = (bx + bw // 2, by + bh // 2)
    #先将第一个检测框作为最近的检测框，设置一个很大的距离值
    nearest = detections[0]
    best_distance = 999999
    for item in detections: #遍历所有检测框
        dx, dy, dw, dh = item["box"] #取坐标
        distance = math.dist(center, (dx + dw // 2, dy + dh // 2)) #判断当前坐标与检测框的距离
        if distance < best_distance:
            best_distance = distance
            nearest = item  #找到最近的检测框并返回
    return nearest


def new_type_counts(config):
    """创建"类别名 -> 0"的统计字典。"""
    counts = {}
    for name in config.vehicle_classes.values():
        counts[name] = 0
    return counts

                 #文件路径，参数，界面通信字典，每帧处理的函数，真实视频速度
def process_video(source, config, control, frame_callback, realtime=True):
    """视频主流程:读取 -> 检测 -> 跟踪 -> 穿线计数 -> 回调显示。
    """

    # ---- 打开视频或摄像头 ----
    cap = cv2.VideoCapture(source)
    ok, frame = cap.read()

    # ---- 读取视频属性 ----
    #视频信息相关
    height, width = frame.shape[:2]
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    #速度控制相关
    frame_interval = 1.0 / fps if realtime else 0.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frame_index = 0

    # ---- 创建核心对象:检测、跟踪、计数 ----
    detector = VehicleDetector(config)              #检测器：根据YOLO检测得到车辆的坐标，类别和置信度
    tracker = CentroidTracker(config)               #追踪器：判断车辆框的质心，判断合并两针的车辆
    counter = CountingLine(config, width, height)   #计数器：判断车辆是否穿过计数线
    previous_position = {}                          # 每个 ID 上一帧的位置,用于穿线判断
    type_counts = new_type_counts(config)           # 车辆类别计数字典,用于统计每种车辆的数量

    while ok:
        frame_started = time.perf_counter()

        # ---- 处理界面的暂停、跳帧、关闭请求 ----
        target = control["seek_to"]
        if target is not None:
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(target))
            ok, frame = cap.read()
            frame_index = int(target)
            # 跳帧后帧序列不连续,必须清空所有跟踪和计数状态
            tracker.reset()
            counter.reset()
            previous_position = {}
            type_counts = new_type_counts(config)
            control["seek_to"] = None
            if not ok:
                break
        while control["paused"] and not control["closed"]:
            time.sleep(0.05)
        if control["closed"]:
            break

        # 第一步:YOLO 检测
        detections = detector.detect(frame)

        # 第二步:质心跟踪,给车辆分配 ID
        boxes = [item["box"] for item in detections]
        tracked = tracker.update(boxes)

        # 第三步:穿线判断和类型统计

        current_position = {}   #记录车辆再检测线方向的id变化
        track_info = {}         #记录车辆的类别和置信度

        for track_id, box in tracked.items():
            #先找到最近的检测框，获取类别和置信度
            nearest = find_nearest_detection(box, detections)
            class_name = nearest["class_name"]
            confidence = nearest["confidence"]
            track_info[track_id] = (class_name, confidence)
            x, y, w, h = box
            cx, cy = x + w // 2, y + h // 2
            if config.line_orientation == "horizontal":
                position = cy    #中心点y轴坐标
            else:
                position = cx    #中心点x轴坐标
            current_position[track_id] = position
            #穿线的判断是通过上一帧的质心位置和当前帧的质心位置来判断是否穿过计数线
            if counter.check_crossing(track_id, previous_position.get(track_id), position):
                #查找字典更新车辆类别的计数
                type_counts[class_name] += 1
                #更新帧的记录
        previous_position = current_position

        # 第四步:绘制画面
        #读取当前帧
        display = frame
        #绘制计数线和文字
        if counter.orientation == "horizontal":
            cv2.line(display, (0, counter.line_position),
                     (width, counter.line_position), (0, 255, 255), 2)
            text_position = (10, max(24, counter.line_position - 12))
        else:
            cv2.line(display, (counter.line_position, 0),
                     (counter.line_position, height), (0, 255, 255), 2)
            
            text_position = (min(counter.line_position + 10, max(10, width - 180)), 28)
        cv2.putText(display, "穿过计数线", text_position,
                    cv2.FONT_HERSHEY_SIMPLEX           #字体设置
                    , 0.6, (0, 255, 255), 2)
        #绘制每个跟踪到的车辆框和ID
        for track_id, box in tracked.items():
            x, y, w, h = box
            #读取车辆的中心点坐标，类别和置信度
            cx, cy = x + w // 2, y + h // 2
            class_name, confidence = track_info[track_id]
            #判断穿线后颜色
            if track_id in counter.crossed_ids:  
                color = (0, 255, 0)     #已经穿过计数线的车辆框为绿色
            else:
                 color = (0, 0, 255)       #还没穿过计数线的车辆框为红色
            #矩形
            cv2.rectangle(display, (x, y), (x + w, y + h), color, 2)
            #文字
            cv2.putText(display, f"{class_name} 编号:{track_id} 置信度:{confidence:.0%}",
                        (x, max(22, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)
            #质心
            cv2.circle(display, (cx, cy), 4, (0, 0, 255), -1)


        # 第五步:把处理后的画面交给界面显示
        frame_callback(display, len(tracked), counter.count,
                       frame_index, total_frames, type_counts)
       
        # ---- 读取下一帧,并按原视频速度控制节奏 ----
        ok, frame = cap.read()
        frame_index += 1
        elapsed = time.perf_counter() - frame_started
        if frame_interval > elapsed:
            time.sleep(frame_interval - elapsed)

    #释放资源
    cap.release()
    control["closed"] = True
