@echo off
REM ---- نظف أي بناء قديم ----
rmdir /s /q build
rmdir /s /q dist
del /q app.spec

REM ---- بناء exe شامل ----
REM عدّل هنا لو عندك فولدرات إضافية تحتاج تضمها
pyinstaller --onefile ^
--add-data "templates;templates" ^
--add-data "static;static" ^
app.py

echo.
echo === Finished building app.exe ===
pause