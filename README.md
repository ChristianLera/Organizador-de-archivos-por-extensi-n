# 📁 Organizador de Archivos por Extensión

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

## 📋 Descripción

Aplicación de escritorio con interfaz gráfica que organiza automáticamente archivos en carpetas según su extensión. Ideal para limpiar y ordenar directorios con muchos archivos desorganizados.

## ✨ Características

- 🖥️ **Interfaz gráfica intuitiva** con Tkinter
- 📂 **Organización automática** por categorías predefinidas
- 🔄 **Manejo de archivos duplicados** (renombrado automático)
- 📊 **Estadísticas en tiempo real** del proceso
- 🎨 **Categorías personalizables** (8 categorías principales)
- ⚙️ **Opciones flexibles** (subcarpetas, archivos sin extensión, etc.)

## 🗂️ Categorías

| Categoría | Extensiones soportadas |
|-----------|----------------------|
| 📄 Documentos | .pdf, .docx, .doc, .txt, .rtf, .odt, .xlsx, .xls, .pptx, .ppt |
| 🖼️ Imágenes | .jpg, .jpeg, .png, .gif, .bmp, .svg, .ico, .webp |
| 🎵 Música | .mp3, .wav, .flac, .m4a, .aac, .ogg |
| 🎬 Videos | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm |
| 📦 Comprimidos | .zip, .rar, .7z, .tar, .gz, .bz2 |
| 💻 Programas | .exe, .msi, .app, .deb, .rpm, .sh, .bat |
| 🐍 Código | .py, .js, .html, .css, .cpp, .c, .java, .php, .rb, .go |
| 📝 Texto | .log, .md, .txt, .json, .xml, .csv, .ini, .cfg |

## 🚀 Instalación

### Requisitos
- Python 3.7 o superior
- Tkinter (incluido por defecto en Python)

### Pasos

1. **Clonar el repositorio**
```bash
git clone https://github.com/ChristianLera/organizador-archivos.git
cd organizador-archivos
```

2. **Ejecutar el instalador (Windows)**
```powershell
.\install_requirements.ps1
```

3. **O instalar manualmente**
```bash
# No se requieren dependencias externas, solo Python estándar
```

## 🎯 Uso

### Opción 1: Ejecutar directamente
```bash
python OrganizadorArchivos.py
```

### Opción 2: Usar scripts de inicio
- **Windows**: `ejecutar.bat`
- **Windows PowerShell**: `ejecutar.ps1`

### Guía rápida
1. Haz clic en "📂 Examinar" y selecciona la carpeta desorganizada
2. Configura opciones:
   - ✓ Crear subcarpetas por categoría
   - ✓ Mover archivos no clasificados a "📁 Otros"
3. Haz clic en "🚀 ORGANIZAR ARCHIVOS"
4. ¡Listo! Tus archivos estarán perfectamente organizados

## 🧪 Pruebas

Incluye un script para crear archivos de prueba masivos:

```bash
python CrearCarpetaDePruebas.py
```

Este script crea cientos de archivos con diferentes extensiones, duplicados y variaciones para probar el organizador.

## 📁 Estructura del Proyecto

```
organizador-archivos/
│
├── OrganizadorArchivos.py          # Aplicación principal
├── CrearCarpetaDePruebas.py        # Script para pruebas
├── ejecutar.bat                     # Lanzador Windows (CMD)
├── ejecutar.ps1                     # Lanzador Windows (PowerShell)
├── install_requirements.ps1         # Instalador de dependencias
└── README.md                        # Este archivo
```

## 🛠️ Personalización

Puedes modificar las categorías y extensiones editando el diccionario `self.categorias` en el archivo `OrganizadorArchivos.py`:

```python
self.categorias = {
    "📄 Documentos": [".pdf", ".docx", ...],
    "🎨 MisArchivos": [".custom1", ".custom2"],
    # Agrega tus propias categorías
}
```

## 🐛 Solución de Problemas

### Error "Tkinter no encontrado"
```bash
# En Linux
sudo apt-get install python3-tk

# En macOS
brew install python-tk
```

### Permisos denegados al mover archivos
- Ejecuta el programa como administrador
- Asegúrate de que los archivos no estén en uso

## 📝 Notas

- Los archivos duplicados se renombran automáticamente añadiendo `_1`, `_2`, etc.
- Los archivos sin extensión se mueven a "📁 Otros" (opcional)
- El programa no elimina archivos, solo los mueve
- Respeta la estructura original de carpetas (no toca subcarpetas existentes)

## 👨‍💻 Autor

**Christian Lera**

## 📄 Licencia

MIT License - Ver archivo [LICENSE](LICENSE) para detalles

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea tu rama (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

⭐ ¡Dale una estrella si te fue útil! ⭐
