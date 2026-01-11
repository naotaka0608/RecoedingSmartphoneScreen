"""
Android Screen Recording Desktop App (scrcpy版)
scrcpyのストリームを使用した高速版
"""

import tkinter as tk
from tkinter import ttk, messagebox
import cv2
import subprocess
import threading
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageTk
import numpy as np


class ScrcpyDesktopApp:
    """scrcpyを使用した高速Android画面録画アプリ"""

    def __init__(self, root):
        self.root = root
        self.root.title("Android Screen Recording (scrcpy)")
        self.root.geometry("800x900")

        # 変数初期化
        self.is_running = False
        self.is_recording = False
        self.scrcpy_process = None
        self.video_writer = None
        self.recordings_dir = Path(__file__).parent / "recordings"
        self.recordings_dir.mkdir(exist_ok=True)
        self.scrcpy_path = Path(__file__).parent / "scrcpy-win64-v2.7" / "scrcpy.exe"

        # UI構築
        self.setup_ui()

        # 終了処理
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def setup_ui(self):
        """UIを構築"""
        # 情報フレーム
        info_frame = ttk.Frame(self.root, padding="10")
        info_frame.pack(fill=tk.X)

        ttk.Label(info_frame, text="scrcpy高速版", font=("", 14, "bold")).pack()
        ttk.Label(info_frame, text="遅延: 0.1秒以下").pack()

        self.status_label = ttk.Label(info_frame, text="準備完了", foreground="green")
        self.status_label.pack(pady=5)

        self.recording_label = ttk.Label(info_frame, text="", foreground="red", font=("", 12, "bold"))
        self.recording_label.pack()

        # ボタンフレーム
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill=tk.X)

        self.start_btn = ttk.Button(button_frame, text="scrcpy起動", command=self.start_scrcpy)
        self.start_btn.pack(side=tk.LEFT, padx=5)

        self.record_btn = ttk.Button(button_frame, text="録画開始", command=self.start_recording, state=tk.DISABLED)
        self.record_btn.pack(side=tk.LEFT, padx=5)

        self.stop_record_btn = ttk.Button(button_frame, text="録画停止", command=self.stop_recording, state=tk.DISABLED)
        self.stop_record_btn.pack(side=tk.LEFT, padx=5)

        # 説明
        help_frame = ttk.Frame(self.root, padding="10")
        help_frame.pack(fill=tk.X)

        help_text = """
使い方:
1. 「scrcpy起動」をクリック → 別ウィンドウでスマホ画面が表示されます
2. 「録画開始」をクリック → 録画が開始されます
3. スマホを操作
4. 「録画停止」をクリック → recordings/フォルダに保存されます

注意: scrcpyは別ウィンドウで表示されます（超低遅延のため）
        """
        ttk.Label(help_frame, text=help_text, justify=tk.LEFT).pack()

    def start_scrcpy(self):
        """scrcpyを起動"""
        if not self.scrcpy_path.exists():
            messagebox.showerror("エラー", f"scrcpyが見つかりません:\n{self.scrcpy_path}")
            return

        try:
            # scrcpyを起動（別ウィンドウ）
            self.scrcpy_process = subprocess.Popen(
                [str(self.scrcpy_path)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            self.is_running = True
            self.start_btn.config(state=tk.DISABLED)
            self.record_btn.config(state=tk.NORMAL)
            self.status_label.config(text="scrcpy起動中", foreground="green")

            messagebox.showinfo("起動完了", "scrcpyが別ウィンドウで起動しました\n録画ボタンを押すと録画が開始されます")

        except Exception as e:
            messagebox.showerror("エラー", f"scrcpy起動エラー:\n{e}")

    def start_recording(self):
        """録画開始（scrcpyの画面をキャプチャ）"""
        if self.is_recording:
            return

        # 新しいscrcpyプロセスを録画モードで起動
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"scrcpy_recording_{timestamp}.mp4"
        filepath = self.recordings_dir / filename

        try:
            # 既存のscrcpyを停止
            if self.scrcpy_process:
                self.scrcpy_process.terminate()

            # 録画モードでscrcpyを再起動
            self.scrcpy_process = subprocess.Popen(
                [str(self.scrcpy_path), f"--record={filepath}"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            self.is_recording = True
            self.recording_label.config(text="● 録画中")
            self.record_btn.config(state=tk.DISABLED)
            self.stop_record_btn.config(state=tk.NORMAL)

            messagebox.showinfo("録画開始", f"録画を開始しました\n{filename}")

        except Exception as e:
            messagebox.showerror("エラー", f"録画開始エラー:\n{e}")

    def stop_recording(self):
        """録画停止"""
        if not self.is_recording:
            return

        # scrcpyプロセスを停止
        if self.scrcpy_process:
            self.scrcpy_process.terminate()
            self.scrcpy_process.wait(timeout=5)

        self.is_recording = False
        self.recording_label.config(text="")
        self.record_btn.config(state=tk.NORMAL)
        self.stop_record_btn.config(state=tk.DISABLED)

        messagebox.showinfo("録画停止", "録画を停止しました\nrecordings/フォルダを確認してください")

        # scrcpyを再起動（表示のみ）
        self.start_scrcpy()

    def on_closing(self):
        """ウィンドウを閉じる時の処理"""
        if self.scrcpy_process:
            self.scrcpy_process.terminate()

        self.root.destroy()


def main():
    """メイン関数"""
    root = tk.Tk()
    app = ScrcpyDesktopApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
