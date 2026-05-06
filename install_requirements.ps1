# Script de instalación y pruebas para el Organizador de Archivos
# Autor: Christian Lera

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   INSTALADOR DE REQUISITOS" -ForegroundColor Cyan
Write-Host "   Organizador de Archivos por Extension" -ForegroundColor Cyan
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
    Write-Host "Asegurate de marcar 'Add Python to PATH' durante la instalacion" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""

# Verificar pip
try {
    $pipVersion = pip --version 2>&1
    Write-Host "[OK] Pip encontrado" -ForegroundColor Green
} catch {
    Write-Host "[WARNING] Pip no encontrado, intentando instalar..." -ForegroundColor Yellow
    python -m ensurepip --upgrade
}

Write-Host ""

# Información sobre dependencias
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   DEPENDENCIAS NECESARIAS" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "La aplicacion utiliza unicamente la biblioteca estandar de Python." -ForegroundColor White
Write-Host "No requiere dependencias externas adicionales." -ForegroundColor White
Write-Host ""
Write-Host "Bibliotecas utilizadas:" -ForegroundColor Yellow
Write-Host "  • os - Manejo del sistema de archivos" -ForegroundColor Gray
Write-Host "  • shutil - Movimiento de archivos" -ForegroundColor Gray
Write-Host "  • pathlib - Manejo de rutas" -ForegroundColor Gray
Write-Host "  • tkinter - Interfaz grafica (incluida con Python)" -ForegroundColor Gray
Write-Host "  • datetime - Fechas y tiempos" -ForegroundColor Gray
Write-Host "  • random - Generacion de pruebas" -ForegroundColor Gray
Write-Host ""

# Verificar Tkinter
Write-Host "Verificando Tkinter..." -ForegroundColor Cyan
try {
    python -c "import tkinter" 2>&1
    Write-Host "[OK] Tkinter esta instalado correctamente" -ForegroundColor Green
} catch {
    Write-Host "[WARNING] Tkinter no encontrado" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "En Windows, Tkinter viene incluido con Python por defecto." -ForegroundColor White
    Write-Host "Si ves este mensaje, puede que tengas una instalacion minimalista." -ForegroundColor White
    Write-Host ""
    Write-Host "Soluciones:" -ForegroundColor Yellow
    Write-Host "  1. Reinstala Python desde python.org (marca todas las opciones)" -ForegroundColor Gray
    Write-Host "  2. En Linux: sudo apt-get install python3-tk" -ForegroundColor Gray
    Write-Host "  3. En macOS: brew install python-tk" -ForegroundColor Gray
    Write-Host ""
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   PRUEBAS DEL ORGANIZADOR" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "¿Deseas ejecutar el script de pruebas para verificar" -ForegroundColor Yellow
Write-Host "que el organizador clasifica correctamente los archivos?" -ForegroundColor Yellow
Write-Host ""
Write-Host "El script 'CrearCarpetaDePruebas.py' creara cientos de archivos" -ForegroundColor White
Write-Host "con diferentes extensiones, duplicados y variaciones en una" -ForegroundColor White
Write-Host "carpeta llamada 'Pruebas' para que puedas testear el organizador." -ForegroundColor White
Write-Host ""

$respuesta = Read-Host "¿Ejecutar pruebas? (S/N)"

if ($respuesta -eq "S" -or $respuesta -eq "s" -or $respuesta -eq "SI" -or $respuesta -eq "si" -or $respuesta -eq "sí") {
    Write-Host ""
    Write-Host "[INFO] Ejecutando script de pruebas..." -ForegroundColor Cyan
    Write-Host ""
    
    # Verificar si existe el script de pruebas
    if (Test-Path "CrearCarpetaDePruebas.py") {
        python CrearCarpetaDePruebas.py
        
        Write-Host ""
        Write-Host "[OK] Pruebas completadas" -ForegroundColor Green
        Write-Host ""
        Write-Host "¿Deseas ejecutar el ORGANIZADOR ahora para probarlo" -ForegroundColor Yellow
        Write-Host "con los archivos de prueba recien creados?" -ForegroundColor Yellow
        Write-Host ""
        
        $respuesta2 = Read-Host "¿Ejecutar organizador ahora? (S/N)"
        
        if ($respuesta2 -eq "S" -or $respuesta2 -eq "s" -or $respuesta2 -eq "SI" -or $respuesta2 -eq "si" -or $respuesta2 -eq "sí") {
            Write-Host ""
            Write-Host "[INFO] Iniciando Organizador de Archivos..." -ForegroundColor Cyan
            Write-Host ""
            python OrganizadorArchivos.py
        } else {
            Write-Host ""
            Write-Host "[INFO] Puedes ejecutar el organizador manualmente con:" -ForegroundColor Yellow
            Write-Host "  • .\ejecutar.ps1" -ForegroundColor Gray
            Write-Host "  • python OrganizadorArchivos.py" -ForegroundColor Gray
        }
    } else {
        Write-Host "[ERROR] No se encuentra el archivo CrearCarpetaDePruebas.py" -ForegroundColor Red
        Write-Host "Asegurate de que el script de pruebas esta en la misma carpeta" -ForegroundColor Yellow
    }
} else {
    Write-Host ""
    Write-Host "[INFO] Omitiendo pruebas" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "¿Deseas ejecutar el ORGANIZADOR directamente?" -ForegroundColor Yellow
    $respuesta3 = Read-Host "¿Ejecutar organizador? (S/N)"
    
    if ($respuesta3 -eq "S" -or $respuesta3 -eq "s" -or $respuesta3 -eq "SI" -or $respuesta3 -eq "si" -or $respuesta3 -eq "sí") {
        Write-Host ""
        Write-Host "[INFO] Iniciando Organizador de Archivos..." -ForegroundColor Cyan
        Write-Host ""
        python OrganizadorArchivos.py
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   INSTALACION COMPLETADA" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "✅ La aplicacion esta lista para usarse" -ForegroundColor Green
Write-Host ""
Write-Host "Para ejecutar el organizador en cualquier momento:" -ForegroundColor Yellow
Write-Host "  • En CMD: ejecutar.bat" -ForegroundColor Gray
Write-Host "  • En PowerShell: .\ejecutar.ps1" -ForegroundColor Gray
Write-Host "  • Directamente: python OrganizadorArchivos.py" -ForegroundColor Gray
Write-Host ""

Read-Host "Presiona Enter para salir"