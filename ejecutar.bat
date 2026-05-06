@echo off
title Organizador de Archivos - Christian Lera
color 0A

echo ========================================
echo    ORGANIZADOR DE ARCHIVOS POR EXTENSION
echo ========================================
echo.
echo Autor: Christian Lera
echo.

REM Verificar si Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado o no esta en el PATH
    echo.
    echo Por favor, instala Python desde: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [OK] Python encontrado
echo.

REM Verificar si el archivo principal existe
if not exist "OrganizadorArchivos.py" (
    echo [ERROR] No se encuentra el archivo OrganizadorArchivos.py
    echo.
    echo Asegurate de estar en la carpeta correcta
    echo.
    pause
    exit /b 1
)

echo [OK] Archivo OrganizadorArchivos.py encontrado
echo.
echo Iniciando aplicacion...
echo.

REM Ejecutar el organizador
python OrganizadorArchivos.py

echo.
echo ========================================
echo    APLICACION FINALIZADA
echo ========================================
pause