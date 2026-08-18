"""车辆检测与计数 —— 图形界面文件。

功能实现(检测、跟踪、计数)都在 vehicle_app.py 中,本文件只负责:
显示画面、播放控制(暂停/重播/跳帧)、参数设置。

运行方式:python vehicle_gui.py
"""
#图形化控件
import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
#图像处理控件
import cv2
from PIL import Image, ImageTk
#app对应的模块
from vehicle_app_simplified import AppConfig, process_video


def run_gui():
    # ---- 界面配色 ----
    #背景色
    bg = "#1e1e1e"
    #面板色
    panel = "#252526"
    input_bg = "#333333"
    fg = "#eeeeee"
    muted = "#aaaaaa"
    accent = "#0e639c"

    #创建主窗口
    root = tk.Tk()
    #窗口标题
    root.title("基于yolo与opencv的车辆检测与计数程序")
    #窗口大小
    root.geometry("1100x760")
    #窗口最小大小
    root.minsize(850, 620)
    #窗口背景色
    root.configure(bg=bg)

    #设定界面初始状态
    selected = tk.StringVar(value="尚未选择视频")
    status = tk.StringVar(value="请选择视频文件")
    vehicle_count = tk.StringVar(value="当前车辆：0")
    crossed_count = tk.StringVar(value="已通过：0")
    type_stats = tk.StringVar(value="小汽车：0\n卡车：0\n公交车：0\n摩托车：0")  #车辆类型统计
    progress_value = tk.DoubleVar(value=0)              #进度条位置
    progress_text = tk.StringVar(value="0 / 0")         #帧提示

    # 主线程和检测线程通过这个字典通信 ，先初始化线程的控制信息
    control = {"paused": False, "closed": False, "seek_to": None}
    app_config = AppConfig()
    worker = {"thread": None}          # 当前检测线程
    latest_frame = {"image": None}     # 最近一帧画面(防止被垃圾回收)
    seeking = {"active": False}        # 是否正在拖动进度条
    #窗口伸缩规则
    root.columnconfigure(1, weight=1)
    root.rowconfigure(1, weight=1)

    # ---- 左侧栏:标题、实时统计、状态 ----
    sidebar = tk.Frame(root, bg=panel, width=220)
    sidebar.grid(row=0, column=0, rowspan=6, padx=(16, 8), pady=16, sticky="nsew")
    sidebar.grid_propagate(False)

    tk.Label(sidebar, text="车辆检测与计数", bg=panel, fg=fg,
             font=("Microsoft YaHei", 16, "bold"), justify="left").pack(
                 padx=16, pady=(20, 28), anchor="w")
    
    tk.Label(sidebar, text="实时统计", bg=panel, fg=muted,
             font=("Microsoft YaHei", 10)).pack(padx=16, anchor="n")
    
    tk.Label(sidebar, textvariable=vehicle_count, bg=panel, fg="#4fc3f7",
             font=("Microsoft YaHei", 13, "bold"), anchor="w").pack(
                 padx=16, pady=(8, 16), anchor="w")
    
    tk.Label(sidebar, textvariable=crossed_count, bg=panel, fg="#ffcc00",
             font=("Microsoft YaHei", 13, "bold"), anchor="w").pack(
                 padx=16, pady=(0, 16), anchor="w")
    
    tk.Label(sidebar, text="车辆类型统计", bg=panel, fg=muted,
             font=("Microsoft YaHei", 10)).pack(padx=16, pady=(4, 4), anchor="n")
    
    tk.Label(sidebar, textvariable=type_stats, bg=panel, fg=fg,
             font=("Microsoft YaHei", 11), justify="left", anchor="w").pack(
                 padx=16, pady=(0, 16), anchor="w")
    
    tk.Label(sidebar, text="状态", bg=panel, fg=muted,
             font=("Microsoft YaHei", 10)).pack(padx=16, pady=(18, 4), anchor="n")
    
    tk.Label(sidebar, textvariable=status, bg=panel, fg=fg,
             wraplength=180, justify="left", anchor="w").pack(
                 padx=16, anchor="w")

    # ---- 顶部:视频路径 ----
    top = tk.Frame(root, bg=panel)
    top.grid(row=0, column=1, padx=(8, 16), pady=(16, 0), sticky="ew")
    top.columnconfigure(0, weight=1)
    tk.Entry(top, textvariable=selected, state="readonly",
             readonlybackground=input_bg, fg=fg, relief="flat").grid(
                 row=0, column=0, padx=(8, 8), pady=8, sticky="ew")

    # ---- 画面显示区域 ----
    video_area = tk.Label(root, text="选择视频后会自动开始分析",
                          bg="#111111", fg=muted)
    video_area.grid(row=1, column=1, padx=(8, 16), pady=12, sticky="nsew")

    # ---- 可拖动进度条 ----
    progress_panel = tk.Frame(root, bg=bg)
    progress_panel.grid(row=2, column=1, padx=(8, 16), sticky="ew")
    progress_panel.columnconfigure(0, weight=1)
    progress = tk.Scale(progress_panel, from_=0, to=1, orient="horizontal",
                        variable=progress_value, showvalue=False,
                        bg=bg, fg=fg, troughcolor="#444444",
                        activebackground=accent, highlightthickness=0,
                        bd=0, relief="flat")
    progress.grid(row=0, column=0, sticky="ew")
    tk.Label(progress_panel, textvariable=progress_text, bg=bg,
             fg=muted, width=16, anchor="e").grid(row=0, column=1, padx=(8, 0))

    # ---- 按钮区域 ----
    buttons = tk.Frame(root, bg=bg)
    buttons.grid(row=3, column=1, padx=(8, 16), pady=(10, 16), sticky="n")

    def make_button(parent, text, command):
        return tk.Button(parent, text=text, width=12, command=command,
                         bg=panel, fg=fg, activebackground=accent,
                         activeforeground="white", relief="flat",
                         padx=4, pady=4)
    
    # ================================================================
    # 下面的函数:界面与检测线程如何协作
    # ================================================================

    def update_frame(frame, active_count, total_count, frame_index, total_frames,
                     type_counts=None):
#         process_video 传出的值       update_frame 接收
#          display                 →    frame         处理帧
#          len(tracked)            →    active_count  
#          counter.count           →    total_count     总数
#          frame_index             →    frame_index     帧序号
#          total_frames            →    total_frames    总序号
#          type_counts             →    type_counts     类型数
        """接收检测线程处理后的画面,安排到主线程显示。

        Tkinter 控件只能由主线程修改,而检测在另一个线程里,
        所以这里用 root.after(0, ...) 把渲染工作交还给主线程。
        """
        def render():
            #程序关闭
            if control["closed"]:
                return
            #opencv的BGR格式转成PIL的RGB格式,再转成Tkinter可用的PhotoImage
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            #图像格式转换
            image = Image.fromarray(rgb)
            #取得视频区域大小，最低640x360，防止窗口过小导致画面消失
            area_w = max(video_area.winfo_width(), 640)
            area_h = max(video_area.winfo_height(), 360)
            #缩放图片
            image.thumbnail((area_w - 8, area_h - 8), Image.Resampling.LANCZOS)
            #压缩图片，转换为Tkinter可用的PhotoImage
            photo = ImageTk.PhotoImage(image)
            # 保存引用,防止图片被回收
            latest_frame["image"] = photo
            #显示主界面
            video_area.configure(image=photo, text="")
            #更新统计数据
            vehicle_count.set(f"当前车辆：{active_count}")
            crossed_count.set(f"已通过：{total_count}")
            #车辆类型统计
            labels = {"car": "小汽车", "truck": "卡车",
                      "bus": "公交车", "motorcycle": "摩托车"}
            
            stats = type_counts or {}
            type_stats.set("\n".join(
                f"{labels.get(name, name)}：{stats.get(name, 0)}"
                for name in ("car", "truck", "bus", "motorcycle")
            ))
            #更新进度条
            if not seeking["active"]:  #如果没有拖动进度条
                progress.configure(to=max(total_frames - 1, 1))
                #设置滑块位置
                progress_value.set(frame_index)
            #更新右边的帧提示
            progress_text.set(f"{frame_index} / {max(total_frames, 0)}")

        #交给主线程更新
        root.after(0, render)

    def launch(path):
        """新建一个检测线程,从第一帧开始处理。"""

        #配置线程状态,并更新界面
        control.update(paused=False, closed=False, seek_to=None)
        pause_button.config(text="暂停")
        status.set("分析中")

        #初始化线程
        worker["thread"] = threading.Thread(
            #线程管理的执行函数
            target=process_video,
            #路径信息
            args=(path,),
            #线程间通信的参数
            kwargs={"config": app_config, "control": control,
                    "frame_callback": update_frame, "realtime": True},
            #设置为后台线程
            daemon=True,
        )

        #开始线程
        worker["thread"].start()

    def start_or_restart(path, restarting=False):
        """启动新视频;重新播放时先等旧线程退出,再重新开始。"""
        #检测路径信息
        if not path or path == "尚未选择视频" or not os.path.exists(path):
            messagebox.showwarning("提示", "请先选择一个存在的视频文件")
            return
        #检查线程信息
        current = worker["thread"]
        
        if current and current.is_alive():
            if not restarting:
                status.set("分析已经在运行中")
                return
            control.update(closed=True, paused=False)

            #检测线程是否关闭成功
            def wait_for_stop():
                if current.is_alive():
                    root.after(100, wait_for_stop)     # 100ms 后再检查一次
                else:
                    launch(path)                       # 旧线程结束,启动新线程

            #重新播放时,先停掉旧线程,再启动新线程        
            status.set("正在重新播放")
            root.after(100, wait_for_stop)
            return
        launch(path)

    def choose_file():
        """选择视频文件,选完后自动开始分析。"""
        #调用系统窗口，返回选择的文件路径
        path = filedialog.askopenfilename(
            title="选择待分析的视频",
            filetypes=[("视频文件", "*.mp4 *.avi *.mov *.mkv"),
                       ("所有文件", "*.*")],
        )
        if path:
            selected.set(path)          #更新视频文件路径
            # 先停掉当前任务,再从头分析新视频
            root.after(50, lambda: start_or_restart(path, restarting=True))

    def begin_seek(_event):
        """按下进度条:暂停读取,避免拖动时视频继续往前跑。"""
        if worker["thread"] and worker["thread"].is_alive():
            seeking["active"] = True     #防止拖动时进度条被线程更新
            control["paused"] = True     #暂停读取下一帧
            status.set("正在定位视频帧")

    def finish_seek(_event):
        """松开进度条:把目标帧交给 pipeline 跳转。"""
        if seeking["active"]:
            #直接跳帧
            control["seek_to"] = int(progress_value.get())
            control["paused"] = False
            seeking["active"] = False
            status.set("分析中")

    progress.bind("<ButtonPress-1>", begin_seek)
    progress.bind("<ButtonRelease-1>", finish_seek)

    def toggle_pause():
        """暂停/继续:只停读下一帧,当前画面和统计保留。"""
        current = worker["thread"]

        if not current or not current.is_alive():
            status.set("请先选择视频")
            return
        
        control["paused"] = not control["paused"]
        pause_button.config(text="继续" if control["paused"] else "暂停")
        status.set("已暂停" if control["paused"] else "分析中")

    def replay():
        """用同一个视频重新播放,从第一帧开始。"""
        path = selected.get()
        if not path or path == "尚未选择视频":
            status.set("请先选择视频")
            return
        #控制线程重新开始播放
        start_or_restart(path, restarting=True)

    def close():
        """关闭程序:先通知检测线程退出,再关闭窗口。"""
        control.update(closed=True, paused=False, seek_to=None)
        root.after(100, root.destroy)







    def open_config():
        """打开参数设置窗口,修改后不打断当前视频,重新播放才生效。"""
        dialog = tk.Toplevel(root)
        dialog.title("检测参数设置")
        dialog.geometry("460x590")
        dialog.resizable(False, False)
        dialog.configure(bg=bg)
        dialog.transient(root)
        dialog.grab_set()

        confidence_var = tk.DoubleVar(value=app_config.confidence)
        nms_iou_var = tk.DoubleVar(value=app_config.nms_iou)
        image_size_var = tk.StringVar(value=str(app_config.image_size))
        line_ratio_var = tk.DoubleVar(value=app_config.line_ratio)
        line_orientation_var = tk.StringVar(value=app_config.line_orientation)
        direction_var = tk.StringVar(value=app_config.direction)
        max_lost_var = tk.IntVar(value=app_config.max_lost)
        max_distance_var = tk.IntVar(value=app_config.max_distance)

        tk.Label(dialog, text="检测参数设置", bg=bg, fg=fg,
                 font=("Microsoft YaHei", 15, "bold")).pack(pady=(16, 12))
        form = tk.Frame(dialog, bg=bg)
        form.pack(fill="x", padx=24)
        form.columnconfigure(1, weight=1)

        def add_label(text, row):
            tk.Label(form, text=text, bg=bg, fg=fg, anchor="w").grid(
                row=row, column=0, padx=(0, 12), pady=8, sticky="w")

        add_label("置信度阈值", 0)
        tk.Scale(form, from_=0.10, to=0.90, resolution=0.05,
                 orient="horizontal", variable=confidence_var, length=240,
                 bg=bg, fg=fg, troughcolor="#444444", highlightthickness=0,
                 showvalue=True).grid(row=0, column=1, sticky="ew")
        add_label("输入尺寸", 1)
        ttk.Combobox(form, textvariable=image_size_var,
                     values=("320", "416", "512", "640", "768", "960"),
                     state="readonly", width=12).grid(row=1, column=1, sticky="w")
        add_label("计数线类型", 2)
        orientation_box = ttk.Combobox(form, textvariable=line_orientation_var,
                                       values=("horizontal", "vertical"), state="readonly",
                                       width=12)
        orientation_box.grid(row=2, column=1, sticky="w")
        add_label("计数线位置比例", 3)
        tk.Scale(form, from_=0.05, to=0.95, resolution=0.05,
                 orient="horizontal", variable=line_ratio_var, length=240,
                 bg=bg, fg=fg, troughcolor="#444444", highlightthickness=0,
                 showvalue=True).grid(row=3, column=1, sticky="ew")
        add_label("计数方向", 4)
        direction_box = ttk.Combobox(form, textvariable=direction_var,
                                     state="readonly", width=12)
        direction_box.grid(row=4, column=1, sticky="w")

        def update_direction_choices(_event=None):
            """计数线类型切换后,方向选项也随之切换(横线 down/up,竖线 right/left)。"""
            if line_orientation_var.get() == "vertical":
                direction_box["values"] = ("right", "left")
                if direction_var.get() not in ("right", "left"):
                    direction_var.set("right")
            else:
                direction_box["values"] = ("down", "up")
                if direction_var.get() not in ("down", "up"):
                    direction_var.set("down")

        orientation_box.bind("<<ComboboxSelected>>", update_direction_choices)
        update_direction_choices()
        add_label("最大丢失帧", 5)
        tk.Spinbox(form, from_=1, to=60, textvariable=max_lost_var,
                   width=14, bg=input_bg, fg=fg, buttonbackground=panel).grid(
                       row=5, column=1, sticky="w")
        add_label("最大匹配距离", 6)
        tk.Spinbox(form, from_=10, to=300, increment=10,
                   textvariable=max_distance_var, width=14,
                   bg=input_bg, fg=fg, buttonbackground=panel).grid(
                       row=6, column=1, sticky="w")
        add_label("NMS IoU", 7)
        tk.Scale(form, from_=0.10, to=0.90, resolution=0.05,
                 orient="horizontal", variable=nms_iou_var, length=240,
                 bg=bg, fg=fg, troughcolor="#444444", highlightthickness=0,
                 showvalue=True).grid(row=7, column=1, sticky="ew")

        tk.Label(dialog, text="参数修改后点击“应用”,再重新播放视频生效。",
                 bg=bg, fg=muted).pack(pady=(12, 8))

        dialog_buttons = tk.Frame(dialog, bg=bg)
        dialog_buttons.pack(pady=8)

        def apply_config():
            """校验并保存参数到 app_config。"""
            try:
                confidence = float(confidence_var.get())
                nms_iou = float(nms_iou_var.get())
                image_size = int(image_size_var.get())
                line_ratio = float(line_ratio_var.get())
                max_lost = int(max_lost_var.get())
                max_distance = int(max_distance_var.get())
                if not 0 < confidence <= 1 or not 0 < nms_iou <= 1 or not 0 < line_ratio < 1:
                    raise ValueError("置信度和计数线比例必须在 0 到 1 之间")
                if image_size <= 0 or max_lost <= 0 or max_distance <= 0:
                    raise ValueError("输入尺寸、最大丢失帧和最大距离必须为正数")
            except (TypeError, ValueError) as error:
                messagebox.showerror("参数错误", str(error), parent=dialog)
                return

            app_config.confidence = confidence
            app_config.nms_iou = nms_iou
            app_config.image_size = image_size
            app_config.line_ratio = line_ratio
            app_config.line_orientation = line_orientation_var.get()
            app_config.direction = direction_var.get()
            app_config.max_lost = max_lost
            app_config.max_distance = max_distance
            status.set("参数已应用,请重新播放查看效果")
            dialog.destroy()

        def reset_config():
            """把参数窗口恢复成默认值。"""
            defaults = AppConfig()
            confidence_var.set(defaults.confidence)
            nms_iou_var.set(defaults.nms_iou)
            image_size_var.set(str(defaults.image_size))
            line_ratio_var.set(defaults.line_ratio)
            line_orientation_var.set(defaults.line_orientation)
            direction_var.set(defaults.direction)
            update_direction_choices()
            max_lost_var.set(defaults.max_lost)
            max_distance_var.set(defaults.max_distance)

        make_button(dialog_buttons, "应用", apply_config).pack(side="left", padx=6)
        make_button(dialog_buttons, "恢复默认", reset_config).pack(side="left", padx=6)
        make_button(dialog_buttons, "取消", dialog.destroy).pack(side="left", padx=6)

    # ---- 顶部与底部按钮 ----
    make_button(top, "选择视频", choose_file).grid(row=0, column=1, padx=(0, 8), pady=8)
    pause_button = make_button(buttons, "暂停", toggle_pause)
    pause_button.pack(side="left", padx=(0, 8))
    make_button(buttons, "参数设置", open_config).pack(side="left", padx=8)
    make_button(buttons, "重新播放", replay).pack(side="left", padx=8)
    make_button(buttons, "关闭程序", close).pack(side="left", padx=8)

    # 点窗口右上角 X 也走同样的关闭流程
    root.protocol("WM_DELETE_WINDOW", close)
    root.mainloop()


if __name__ == "__main__":
    run_gui()
