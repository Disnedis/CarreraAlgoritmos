import tkinter as tk
from tkinter import ttk, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from carrera import CarreraAlgoritmos
import multiprocessing as mp

class InterfazCarrera:
    def __init__(self, root):
        self.root = root
        self.root.title("Carrera de Algoritmos")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        self.carrera = None
        self.resultados = None
        self.memoria = 0
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        titulo = tk.Label(
            self.root, 
            text="SIMULADOR DE CARRERA DE ALGORITMOS", 
            font=("Arial", 18, "bold"),
            bg='#2c3e50',
            fg='white'
        )
        titulo.pack(pady=20)
        
        frame_config = tk.Frame(self.root, bg='#34495e', padx=20, pady=20)
        frame_config.pack(pady=10, padx=20, fill='x')
        
        tk.Label(
            frame_config, 
            text="Tamaño del arreglo:", 
            font=("Arial", 12),
            bg='#34495e',
            fg='white'
        ).grid(row=0, column=0, padx=10)
        
        self.entrada_tamano = tk.Entry(frame_config, font=("Arial", 12), width=15)
        self.entrada_tamano.insert(0, "5000")
        self.entrada_tamano.grid(row=0, column=1, padx=10)
        
        self.boton_iniciar = tk.Button(
            frame_config,
            text="INICIAR CARRERA",
            font=("Arial", 12, "bold"),
            bg='#27ae60',
            fg='white',
            command=self.iniciar_carrera,
            cursor='hand2',
            padx=20,
            pady=10
        )
        self.boton_iniciar.grid(row=0, column=2, padx=10)
        
        self.frame_resultados = tk.Frame(self.root, bg='#2c3e50')
        self.frame_resultados.pack(pady=20, padx=20, fill='both', expand=True)
        
        self.texto_resultados = scrolledtext.ScrolledText(
            self.frame_resultados,
            font=("Courier", 10),
            bg='#ecf0f1',
            fg='#2c3e50',
            height=15
        )
        self.texto_resultados.pack(fill='both', expand=True)
    
    def iniciar_carrera(self):
        self.texto_resultados.delete(1.0, tk.END)
        self.texto_resultados.insert(tk.END, "Iniciando carrera...\n\n")
        self.root.update()
        
        try:
            tamano = int(self.entrada_tamano.get())
            
            if tamano < 100 or tamano > 50000:
                self.texto_resultados.insert(tk.END, "Error: Ingrese un tamaño entre 100 y 50000\n")
                return
            
            self.carrera = CarreraAlgoritmos(tamano)
            
            self.texto_resultados.insert(tk.END, "Ejecutando algoritmos en paralelo...\n\n")
            self.root.update()
            
            self.resultados, self.memoria = self.carrera.ejecutar_carrera()
            
            self.mostrar_resultados()
            self.mostrar_grafica()
            
        except ValueError:
            self.texto_resultados.insert(tk.END, "Error: Ingrese un número válido\n")
    
    def mostrar_resultados(self):
        self.texto_resultados.delete(1.0, tk.END)
        
        self.texto_resultados.insert(tk.END, "="*60 + "\n")
        self.texto_resultados.insert(tk.END, "RESULTADOS DE LA CARRERA DE ALGORITMOS\n")
        self.texto_resultados.insert(tk.END, "="*60 + "\n\n")
        
        self.texto_resultados.insert(tk.END, f"Tamaño del arreglo: {self.carrera.tamano_datos} elementos\n")
        self.texto_resultados.insert(tk.END, f"Memoria consumida: {self.memoria:.2f} MB\n\n")
        
        self.texto_resultados.insert(tk.END, "Ranking de algoritmos:\n\n")
        
        for i, resultado in enumerate(self.resultados, 1):
            self.texto_resultados.insert(tk.END, f"{i}. {resultado['nombre']}\n")
            self.texto_resultados.insert(tk.END, f"   Tiempo: {resultado['tiempo']:.6f} segundos\n\n")
        
        ganador = self.carrera.obtener_ganador()
        self.texto_resultados.insert(tk.END, "="*60 + "\n")
        self.texto_resultados.insert(tk.END, f"GANADOR: {ganador['nombre']}\n")
        self.texto_resultados.insert(tk.END, f"Tiempo: {ganador['tiempo']:.6f} segundos\n")
        self.texto_resultados.insert(tk.END, "="*60 + "\n")
    
    def mostrar_grafica(self):
        ventana_grafica = tk.Toplevel(self.root)
        ventana_grafica.title("Gráfica de Resultados")
        ventana_grafica.geometry("800x600")
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        nombres = [r['nombre'] for r in self.resultados]
        tiempos = [r['tiempo'] for r in self.resultados]
        
        colores = ['#27ae60', '#3498db', '#e74c3c', '#f39c12', '#9b59b6']
        
        barras = ax.bar(nombres, tiempos, color=colores)
        
        ax.set_xlabel('Algoritmos', fontsize=12, fontweight='bold')
        ax.set_ylabel('Tiempo (segundos)', fontsize=12, fontweight='bold')
        ax.set_title('Comparación de Tiempos de Ejecución', fontsize=14, fontweight='bold')
        ax.tick_params(axis='x', rotation=45)
        
        for barra in barras:
            altura = barra.get_height()
            ax.text(barra.get_x() + barra.get_width()/2., altura,
                   f'{altura:.6f}s',
                   ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, master=ventana_grafica)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)

if __name__ == "__main__":
    mp.freeze_support()
    root = tk.Tk()
    app = InterfazCarrera(root)
    root.mainloop()