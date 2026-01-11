@echo off
echo Starting scrcpy with recording...
echo.
echo Recording will be saved to: recording.mp4
echo Press Ctrl+C to stop recording and save the file.
echo.
cd scrcpy-win64-v2.7
scrcpy.exe --record=..\recordings\scrcpy_recording_%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%.mp4
