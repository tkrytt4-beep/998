@echo off
echo ========================================
echo    تشغيل موقع التتبع الجغرافي
echo ========================================
echo.
echo جاري التشغيل...
echo.
echo الموقع سيكون متاحاً على:
echo - http://localhost:5000 (محلي)
echo - http://YOUR_IP:5000 (شبكة محلية)
echo.
echo للوصول من الإنترنت، استخدم ngrok أو Port Forwarding
echo.
echo ========================================
echo.
cd /d "%~dp0"
python app.py
pause
