import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter import font as tkfont

class OrganizadorArchivos:
    def __init__(self, root):
        self.root = root
        self.root.title("📁 Organizador de Archivos por Extensión")
        self.root.geometry("700x550")
        self.root.resizable(True, True)
        
        # Configurar estilo
        self.root.configure(bg="#f0f0f0")
        self.estilo = ttk.Style()
        self.estilo.theme_use("clam")
        
        # Diccionario de extensiones predefinidas
        self.categorias = {
            "📄 Documentos": [".pdf", ".docx", ".doc", ".txt", ".rtf", ".odt", ".xlsx", ".xls", ".pptx", ".ppt"],
            "🖼️ Imágenes": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".ico", ".webp"],
            "🎵 Música": [".mp3", ".wav", ".flac", ".m4a", ".aac", ".ogg"],
            "🎬 Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
            "📦 Comprimidos": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
            "💻 Programas": [".exe", ".msi", ".app", ".deb", ".rpm", ".sh", ".bat"],
            "🐍 Código": [".py", ".js", ".html", ".css", ".cpp", ".c", ".java", ".php", ".rb", ".go"],
            "📝 Texto": [".log", ".md", ".txt", ".json", ".xml", ".csv", ".ini", ".cfg"]
        }
        
        # Configurar interfaz
        self.configurar_interfaz()
        
    def configurar_interfaz(self):
        # Frame principal con padding
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        titulo_font = tkfont.Font(family="Arial", size=16, weight="bold")
        titulo = tk.Label(main_frame, text="📂 ORGANIZADOR DE ARCHIVOS", 
                         font=titulo_font, bg="#f0f0f0", fg="#2c3e50")
        titulo.pack(pady=(0, 20))
        
        # Frame para selección de carpeta
        frame_carpeta = tk.Frame(main_frame, bg="#f0f0f0")
        frame_carpeta.pack(fill=tk.X, pady=5)
        
        tk.Label(frame_carpeta, text="📁 Carpeta a organizar:", 
                bg="#f0f0f0", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.carpeta_var = tk.StringVar()
        self.entry_carpeta = tk.Entry(frame_carpeta, textvariable=self.carpeta_var, 
                                      width=50, font=("Arial", 9))
        self.entry_carpeta.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        btn_examinar = tk.Button(frame_carpeta, text="📂 Examinar", 
                                 command=self.seleccionar_carpeta,
                                 bg="#3498db", fg="white", padx=10, pady=2,
                                 font=("Arial", 9, "bold"))
        btn_examinar.pack(side=tk.LEFT, padx=5)
        
        # Frame para opciones
        frame_opciones = tk.LabelFrame(main_frame, text="⚙️ Opciones", 
                                       bg="#f0f0f0", font=("Arial", 10, "bold"))
        frame_opciones.pack(fill=tk.X, pady=10, padx=5)
        
        self.crear_subcarpetas = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_opciones, text="Crear subcarpetas por categoría", 
                      variable=self.crear_subcarpetas, bg="#f0f0f0").pack(anchor=tk.W, padx=10, pady=5)
        
        self.mover_no_clasificados = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_opciones, text="Mover archivos no clasificados a '📁 Otros'", 
                      variable=self.mover_no_clasificados, bg="#f0f0f0").pack(anchor=tk.W, padx=10, pady=5)
        
        # Botón organizar
        btn_organizar = tk.Button(main_frame, text="🚀 ORGANIZAR ARCHIVOS", 
                                  command=self.organizar_archivos,
                                  bg="#27ae60", fg="white", padx=20, pady=10,
                                  font=("Arial", 11, "bold"))
        btn_organizar.pack(pady=10)
        
        # Frame para vista previa/log
        frame_log = tk.LabelFrame(main_frame, text="📋 Registro de actividad", 
                                  bg="#f0f0f0", font=("Arial", 10, "bold"))
        frame_log.pack(fill=tk.BOTH, expand=True, pady=10, padx=5)
        
        # Text widget con scrollbar
        scrollbar = tk.Scrollbar(frame_log)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_log = tk.Text(frame_log, height=12, wrap=tk.WORD, 
                                yscrollcommand=scrollbar.set, font=("Consolas", 9))
        self.text_log.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.config(command=self.text_log.yview)
        
        # Configurar colores para el log
        self.text_log.tag_config("info", foreground="#2c3e50")
        self.text_log.tag_config("success", foreground="#27ae60")
        self.text_log.tag_config("error", foreground="#e74c3c")
        self.text_log.tag_config("warning", foreground="#f39c12")
        
        # Frame de estadísticas
        frame_stats = tk.Frame(main_frame, bg="#f0f0f0")
        frame_stats.pack(fill=tk.X, pady=5)
        
        self.label_stats = tk.Label(frame_stats, text="", 
                                    bg="#f0f0f0", font=("Arial", 9, "italic"))
        self.label_stats.pack()
        
    def seleccionar_carpeta(self):
        carpeta = filedialog.askdirectory(title="Selecciona la carpeta a organizar")
        if carpeta:
            self.carpeta_var.set(carpeta)
            self.text_log.delete(1.0, tk.END)
            self.agregar_log(f"📂 Carpeta seleccionada: {carpeta}", "info")
            
    def agregar_log(self, mensaje, tipo="info"):
        """Agrega un mensaje al log con formato"""
        self.text_log.insert(tk.END, f"{mensaje}\n", tipo)
        self.text_log.see(tk.END)
        self.root.update()
        
    def obtener_categoria(self, extension):
        """Obtiene la categoría de una extensión"""
        extension = extension.lower()
        for categoria, extensiones in self.categorias.items():
            if extension in extensiones:
                return categoria
        return "📁 Otros"
    
    def organizar_archivos(self):
        """Función principal para organizar archivos"""
        carpeta = self.carpeta_var.get()
        
        if not carpeta:
            messagebox.showwarning("Advertencia", "Por favor, selecciona una carpeta primero")
            return
            
        if not os.path.exists(carpeta):
            messagebox.showerror("Error", "La carpeta seleccionada no existe")
            return
            
        # Limpiar log anterior
        self.text_log.delete(1.0, tk.END)
        self.agregar_log("🚀 Iniciando organización de archivos...", "info")
        self.agregar_log(f"📂 Carpeta: {carpeta}\n", "info")
        
        archivos_organizados = 0
        errores = 0
        stats = {}
        
        # Recorrer todos los archivos en la carpeta
        for archivo in os.listdir(carpeta):
            ruta_completa = os.path.join(carpeta, archivo)
            
            # Saltar directorios
            if os.path.isdir(ruta_completa):
                continue
                
            # Obtener extensión
            nombre, extension = os.path.splitext(archivo)
            
            if extension:
                # Obtener categoría
                categoria = self.obtener_categoria(extension)
                
                # Crear directorio de destino
                if self.crear_subcarpetas:
                    destino_dir = os.path.join(carpeta, categoria)
                else:
                    destino_dir = carpeta
                    
                try:
                    # Crear directorio si no existe
                    os.makedirs(destino_dir, exist_ok=True)
                    
                    # Ruta de destino
                    destino = os.path.join(destino_dir, archivo)
                    
                    # Evitar duplicados
                    if os.path.exists(destino):
                        nombre_base, ext = os.path.splitext(archivo)
                        contador = 1
                        while os.path.exists(destino):
                            nuevo_nombre = f"{nombre_base}_{contador}{ext}"
                            destino = os.path.join(destino_dir, nuevo_nombre)
                            contador += 1
                        self.agregar_log(f"⚠️ {archivo} → {os.path.basename(destino)} (renombrado)", "warning")
                    else:
                        self.agregar_log(f"✅ {archivo} → {categoria}/", "success")
                    
                    # Mover archivo
                    shutil.move(ruta_completa, destino)
                    archivos_organizados += 1
                    
                    # Actualizar estadísticas
                    stats[categoria] = stats.get(categoria, 0) + 1
                    
                except Exception as e:
                    self.agregar_log(f"❌ Error al mover {archivo}: {str(e)}", "error")
                    errores += 1
            else:
                # Archivos sin extensión
                if self.mover_no_clasificados:
                    categoria = "📁 Otros"
                    destino_dir = os.path.join(carpeta, categoria) if self.crear_subcarpetas else carpeta
                    try:
                        os.makedirs(destino_dir, exist_ok=True)
                        destino = os.path.join(destino_dir, archivo)
                        shutil.move(ruta_completa, destino)
                        archivos_organizados += 1
                        stats[categoria] = stats.get(categoria, 0) + 1
                        self.agregar_log(f"✅ {archivo} → {categoria}/ (sin extensión)", "success")
                    except Exception as e:
                        self.agregar_log(f"❌ Error al mover {archivo}: {str(e)}", "error")
                        errores += 1
                else:
                    self.agregar_log(f"ℹ️ {archivo} - omitido (sin extensión)", "info")
        
        # Mostrar resumen
        self.agregar_log("\n" + "="*50, "info")
        self.agregar_log("📊 RESUMEN DE ORGANIZACIÓN", "info")
        self.agregar_log("="*50, "info")
        
        for categoria, cantidad in stats.items():
            self.agregar_log(f"  {categoria}: {cantidad} archivo(s)", "success")
        
        self.agregar_log(f"\n✨ Total organizados: {archivos_organizados} archivo(s)", "success")
        if errores > 0:
            self.agregar_log(f"⚠️ Errores: {errores}", "error")
        
        # Actualizar estadísticas en label
        self.label_stats.config(text=f"✅ Organización completada | 📁 {archivos_organizados} archivos organizados")
        
        # Mostrar mensaje de éxito
        messagebox.showinfo("Completado", 
                           f"¡Organización completada!\n\n"
                           f"📁 Archivos organizados: {archivos_organizados}\n"
                           f"📂 Categorías creadas: {len(stats)}\n"
                           f"❌ Errores: {errores}")

def main():
    root = tk.Tk()
    app = OrganizadorArchivos(root)
    root.mainloop()

if __name__ == "__main__":
    main()
