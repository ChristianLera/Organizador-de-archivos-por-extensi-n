# Script para crear archivos de prueba MEGA - guarda como "crear_pruebas_masivo.py"
import os
import random

def crear_archivos_prueba():
    # Crear carpeta de prueba
    carpeta_prueba = "C:/Users/Chiri/Documents/Proyectos/Python/Organizador de archivos por extensión/Pruebas"
    os.makedirs(carpeta_prueba, exist_ok=True)
    
    # LISTA MASIVA con muchos duplicados y variaciones
    archivos_prueba = []
    
    # ========== DOCUMENTOS (con muchos duplicados) ==========
    documentos = [
        "informe_2024.pdf", "informe_final.pdf", "informe_parcial.pdf", "informe_anual.pdf",
        "contrato.pdf", "contrato_firmado.pdf", "contrato_original.pdf", "contrato_copia.pdf",
        "factura.pdf", "factura_enero.pdf", "factura_febrero.pdf", "factura_marzo.pdf",
        "recibo.pdf", "recibo_luz.pdf", "recibo_agua.pdf", "recibo_gas.pdf",
        "documento.docx", "documento_final.docx", "documento_original.docx", "documento_copia.docx",
        "tarea.docx", "tarea_final.docx", "tarea_corregida.docx", "tarea_entregar.docx",
        "excel_ventas.xlsx", "excel_gastos.xlsx", "excel_ingresos.xlsx", "excel_resumen.xlsx",
        "presupuesto.xls", "presupuesto_2024.xls", "presupuesto_2025.xls", "presupuesto_familiar.xls",
        "presentacion.pptx", "presentacion_final.pptx", "presentacion_vieja.pptx", "presentacion_nueva.pptx",
        "texto.txt", "notas.txt", "info.txt", "datos.txt", "backup.txt", "temp.txt",
        "documento.odt", "carta.odt", "informe.odt", "memoria.odt",
        "documento.rtf", "texto_rich.rtf", "formato.rtf", "archivo_rtf.rtf",
        "documento.doc", "antiguo.doc", "word_antiguo.doc", "compatible.doc"
    ]
    
    # ========== IMÁGENES (con duplicados y variaciones) ==========
    imagenes = [
        "foto1.jpg", "foto2.jpg", "foto3.jpg", "foto4.jpg", "foto5.jpg",
        "img_001.jpg", "img_002.jpg", "img_003.jpg", "img_004.jpg", "img_005.jpg",
        "foto_perfil.jpg", "foto_portada.jpg", "foto_fondo.jpg", "foto_miniatura.jpg",
        "imagen.png", "imagen_fondo.png", "imagen_logo.png", "imagen_icono.png",
        "captura1.png", "captura2.png", "captura3.png", "captura4.png",
        "foto_gif.gif", "animacion1.gif", "animacion2.gif", "movimiento.gif",
        "icono.ico", "favicon.ico", "logo.ico", "app_icon.ico",
        "imagen.bmp", "foto_bmp.bmp", "captura_bmp.bmp",
        "vector.svg", "logo_vector.svg", "grafico.svg", "ilustracion.svg",
        "foto_webp.webp", "imagen_webp.webp", "optimizada.webp",
        "foto_raw.cr2", "foto_raw2.cr2", "foto_raw3.cr2",
        "heic_foto.heic", "iphone_foto.heic",
        "foto_tiff.tiff", "alta_calidad.tiff"
    ]
    
    # ========== MÚSICA (múltiples archivos por extensión) ==========
    musica = [
        "cancion1.mp3", "cancion2.mp3", "cancion3.mp3", "cancion4.mp3", "cancion5.mp3",
        "track_01.mp3", "track_02.mp3", "track_03.mp3", "track_04.mp3", "track_05.mp3",
        "musica_fondo.mp3", "intro.mp3", "outro.mp3", "efecto.mp3",
        "audio1.wav", "audio2.wav", "audio3.wav", "grabacion.wav", "voz.wav",
        "pista1.flac", "pista2.flac", "pista3.flac", "calidad_alta.flac",
        "podcast1.m4a", "podcast2.m4a", "podcast3.m4a", "audiolibro.m4a",
        "sonido1.aac", "sonido2.aac", "sonido3.aac",
        "ogg_musica.ogg", "ogg_audio.ogg", "ogg_voz.ogg"
    ]
    
    # ========== VIDEOS (con secuencias y duplicados) ==========
    videos = [
        "video1.mp4", "video2.mp4", "video3.mp4", "video4.mp4", "video5.mp4",
        "clip_001.mp4", "clip_002.mp4", "clip_003.mp4", "clip_004.mp4",
        "tutorial.mp4", "curso1.mp4", "curso2.mp4", "clase.mp4",
        "pelicula.avi", "serie.avi", "capitulo1.avi", "capitulo2.avi",
        "film.mkv", "pelicula_hd.mkv", "serie_completa.mkv", "episodio.mkv",
        "movimiento.mov", "video_mov.mov", "camara.mov",
        "grabacion.wmv", "screen_capture.wmv", "webcam.wmv",
        "flv_video.flv", "animacion_flv.flv",
        "webm_video.webm", "streaming.webm"
    ]
    
    # ========== COMPRIMIDOS (múltiples copias) ==========
    comprimidos = [
        "backup1.zip", "backup2.zip", "backup3.zip", "backup4.zip",
        "documentos.zip", "imagenes.zip", "videos.zip", "musica.zip",
        "archivo1.rar", "archivo2.rar", "archivo3.rar", "archivo4.rar",
        "comprimido.7z", "datos.7z", "carpeta.7z", "proyecto.7z",
        "tar_file.tar", "backup_tar.tar", "archivos_tar.tar",
        "comprimido_gz.gz", "data_gz.gz", "texto_gz.gz",
        "bz2_archivo.bz2", "comprimido_bz2.bz2"
    ]
    
    # ========== PROGRAMAS (múltiples ejecutables) ==========
    programas = [
        "instalador1.exe", "instalador2.exe", "setup.exe", "install.exe",
        "programa.exe", "app.exe", "software.exe", "utilidad.exe",
        "aplicacion.msi", "instalador.msi", "paquete.msi", "setup.msi",
        "juego.app", "editor.app", "reproductor.app", "navegador.app",
        "paquete.deb", "software.deb", "aplicacion.deb", "driver.deb",
        "programa.rpm", "software.rpm", "app.rpm", "paquete.rpm",
        "script.sh", "instalar.sh", "ejecutar.sh", "setup.sh",
        "batch.bat", "comando.bat", "instalador.bat", "script.bat"
    ]
    
    # ========== CÓDIGO (múltiples archivos por lenguaje) ==========
    codigo = [
        "main.py", "app.py", "script.py", "programa.py", "utilidades.py",
        "index.js", "main.js", "app.js", "script.js", "funciones.js",
        "styles.css", "main.css", "app.css", "estilo.css", "responsive.css",
        "index.html", "home.html", "pagina.html", "web.html", "sitio.html",
        "programa.cpp", "main.cpp", "clase.cpp", "funcion.cpp", "algoritmo.cpp",
        "libreria.c", "main.c", "programa.c", "sistema.c",
        "Main.java", "App.java", "Clase.java", "Programa.java", "Util.java",
        "index.php", "main.php", "app.php", "web.php", "api.php",
        "script.rb", "app.rb", "programa.rb", "web.rb",
        "server.go", "main.go", "app.go", "api.go",
        "main.rs", "lib.rs", "modulo.rs", "funcion.rs"
    ]
    
    # ========== ARCHIVOS SIN EXTENSIÓN (duplicados) ==========
    sin_extension = [
        "README", "LICENSE", "CHANGELOG", "CONTRIBUTING", "TODO",
        "archivo1", "archivo2", "archivo3", "archivo4", "archivo5",
        "documento_sin_ext", "texto_sin_ext", "datos_sin_ext"
    ]
    
    # ========== EXTENSIONES EXTRAÑAS Y RARAS ==========
    extensiones_raras = [
        "archivo.xyz", "datos.abc", "temp.$$$", "backup.~", "antiguo.old",
        "config.cfg", "properties.prop", "settings.set", "user_data.dat",
        "log_file.log", "error_log.log", "debug.log", "system.log",
        "temp_file.tmp", "cache.tmp", "temp_data.tmp", "temporal.tmp",
        "backup.bak", "copia.bak", "respaldo.bak", "old_backup.bak",
        "database.db", "data.db", "storage.db", "users.db",
        "config.json", "datos.json", "settings.json", "configuracion.json",
        "data.xml", "documento.xml", "archivo.xml", "datos_xml.xml"
    ]
    
    # ========== ARCHIVOS OCULTOS (simulados) ==========
    ocultos = [
        ".hidden_file", ".config", ".settings", ".temp", ".cache",
        ".secret.txt", ".password", ".token", ".key"
    ]
    
    # ========== NOMBRES REPETIDOS CON NÚMEROS ==========
    repetidos_numerados = []
    for i in range(1, 21):  # 20 copias de cada tipo común
        repetidos_numerados.append(f"documento_copia_{i}.pdf")
        repetidos_numerados.append(f"imagen_copia_{i}.jpg")
        repetidos_numerados.append(f"musica_copia_{i}.mp3")
        repetidos_numerados.append(f"video_copia_{i}.mp4")
        repetidos_numerados.append(f"backup_copia_{i}.zip")
        repetidos_numerados.append(f"script_copia_{i}.py")
    
    # ========== UNIR TODAS LAS LISTAS ==========
    archivos_prueba.extend(documentos)
    archivos_prueba.extend(imagenes)
    archivos_prueba.extend(musica)
    archivos_prueba.extend(videos)
    archivos_prueba.extend(comprimidos)
    archivos_prueba.extend(programas)
    archivos_prueba.extend(codigo)
    archivos_prueba.extend(sin_extension)
    archivos_prueba.extend(extensiones_raras)
    archivos_prueba.extend(ocultos)
    archivos_prueba.extend(repetidos_numerados)
    
    # Mezclar para que estén desordenados
    random.shuffle(archivos_prueba)
    
    # Crear los archivos
    print("🚀 CREANDO ARCHIVOS DE PRUEBA...")
    print(f"📊 Total de archivos a crear: {len(archivos_prueba)}\n")
    
    contador = 0
    for archivo in archivos_prueba:
        ruta = os.path.join(carpeta_prueba, archivo)
        try:
            with open(ruta, 'w') as f:
                f.write(f"Archivo de prueba: {archivo}\n")
                f.write(f"Creado: {datetime.now()}\n")
                f.write("Contenido de prueba para simular archivo real\n")
            contador += 1
            if contador % 50 == 0:
                print(f"✅ Creados {contador} archivos...")
        except Exception as e:
            print(f"❌ Error creando {archivo}: {e}")
    
    print(f"\n" + "="*50)
    print(f"🎉 ¡COMPLETADO!")
    print(f"📁 Carpeta: {carpeta_prueba}")
    print(f"📄 Archivos creados: {contador}")
    print(f"🔤 Extensiones únicas: ~{len(set([os.path.splitext(f)[1] for f in archivos_prueba if os.path.splitext(f)[1]]))}")
    print("="*50)
    print("\n🎯 INSTRUCCIONES:")
    print("1. Abre el ORGANIZADOR DE ARCHIVOS")
    print("2. Selecciona esta carpeta")
    print("3. Haz clic en 'ORGANIZAR ARCHIVOS'")
    print("4. ¡Mira cómo maneja archivos duplicados!")
    
    # Mostrar estadísticas de extensiones
    extensiones_dict = {}
    for archivo in archivos_prueba:
        nombre, ext = os.path.splitext(archivo)
        if ext:
            extensiones_dict[ext] = extensiones_dict.get(ext, 0) + 1
    
    print("\n📊 TOP 10 EXTENSIONES MÁS REPETIDAS:")
    top_ext = sorted(extensiones_dict.items(), key=lambda x: x[1], reverse=True)[:10]
    for ext, cantidad in top_ext:
        print(f"   {ext}: {cantidad} archivos")

if __name__ == "__main__":
    from datetime import datetime
    crear_archivos_prueba()
