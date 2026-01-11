# Android Screen Recording

Androidスマートフォンの画面を録画するPythonアプリ

## 特徴

- 超低遅延（0.1秒以下）
- ボタンクリックで録画開始/停止
- MP4形式で保存

## 必要なもの

1. **Python 3.10以上** + uv
3. **Androidデバイス** - USBデバッグを有効化

## 使い方

### 1. Androidデバイスを準備

1. 設定 > デバイス情報 > ビルド番号を7回タップ
2. 設定 > 開発者向けオプション > USBデバッグをON
3. USBケーブルでPCに接続
4. 「USBデバッグを許可しますか？」→ 許可

### 2. アプリを起動

**[run_desktop_scrcpy.bat](run_desktop_scrcpy.bat)** をダブルクリック

### 3. 録画

1. 「scrcpy起動」ボタンをクリック
2. 「録画開始」で録画開始
3. スマホを操作
4. 「録画停止」で停止
5. `recordings/` フォルダに保存されます

## その他の使い方

- **scrcpy単体**: [run_scrcpy.bat](run_scrcpy.bat)
- **scrcpy録画**: [run_scrcpy_record.bat](run_scrcpy_record.bat)

## トラブルシューティング

### デバイスが認識されない

```bash
adb kill-server
adb start-server
adb devices
```

詳細は [SETUP_ADB_WINDOWS.md](SETUP_ADB_WINDOWS.md) を参照

## 技術スタック

- Python + tkinter
- scrcpy (Android screen mirroring)

## ライセンス

MIT License
