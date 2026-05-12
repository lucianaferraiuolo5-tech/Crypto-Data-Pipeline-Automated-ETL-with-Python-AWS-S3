@echo off
cd /d C:\Users\ferra\OneDrive\Desktop\crypto_pipeline

echo Activando entorno...
call venv\Scripts\activate

echo Ejecutando pipeline...
python main.py

echo Finalizado
pause