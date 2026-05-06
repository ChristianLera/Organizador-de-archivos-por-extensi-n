# Script para ejecutar el Organizador de Archivos
# Autor: Christian Lera

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   ORGANIZADOR DE ARCHIVOS POR EXTENSION" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Autor: Christian Lera" -ForegroundColor Yellow
Write-Host ""

# Verificar si Python está instalado
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python no esta instalado o no esta en el PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "Por favor, instala Python desde: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""

# Verificar si el archivo principal existe
if (-not (Test-Path "OrganizadorArchivos.py")) {
    Write-Host "[ERROR] No se encuentra el archivo OrganizadorArchivos.py" -ForegroundColor Red
    Write-Host ""
    Write-Host "Asegurate de estar en la carpeta correcta" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host "[OK] Archivo OrganizadorArchivos.py encontrado" -ForegroundColor Green
Write-Host ""
Write-Host "Iniciando aplicacion..." -ForegroundColor Cyan
Write-Host ""

# Ejecutar el organizador
python OrganizadorArchivos.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   APLICACION FINALIZADA" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Read-Host "Presiona Enter para salir"