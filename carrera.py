import multiprocessing as mp
import psutil
import os
from algoritmos import (
    busqueda_secuencial, 
    busqueda_binaria, 
    ordenamiento_burbuja, 
    quicksort, 
    ordenamiento_insercion,
    ejecutar_algoritmo
)

def worker(nombre, funcion, datos, valor_busqueda, queue):
    resultado = ejecutar_algoritmo(nombre, funcion, datos, valor_busqueda)
    queue.put(resultado)

class CarreraAlgoritmos:
    def __init__(self, tamano_datos=5000):
        self.tamano_datos = tamano_datos
        self.datos_desordenados = list(range(tamano_datos, 0, -1))
        self.datos_ordenados = sorted(self.datos_desordenados)
        self.valor_busqueda = tamano_datos // 2
        self.resultados = []
        
    def ejecutar_carrera(self):
        procesos = []
        queue = mp.Queue()
        
        algoritmos = [
            ('Busqueda Secuencial', busqueda_secuencial, self.datos_desordenados, self.valor_busqueda),
            ('Busqueda Binaria', busqueda_binaria, self.datos_ordenados, self.valor_busqueda),
            ('Ordenamiento Burbuja', ordenamiento_burbuja, self.datos_desordenados, None),
            ('QuickSort', quicksort, self.datos_desordenados, None),
            ('Ordenamiento Insercion', ordenamiento_insercion, self.datos_desordenados, None)
        ]
        
        proceso_actual = psutil.Process(os.getpid())
        memoria_inicial = proceso_actual.memory_info().rss / 1024 / 1024
        
        for nombre, funcion, datos, valor in algoritmos:
            p = mp.Process(target=worker, args=(nombre, funcion, datos, valor, queue))
            procesos.append(p)
            p.start()
        
        for p in procesos:
            p.join()
        
        memoria_final = proceso_actual.memory_info().rss / 1024 / 1024
        memoria_consumida = memoria_final - memoria_inicial
        
        self.resultados = []
        while not queue.empty():
            self.resultados.append(queue.get())
        
        self.resultados.sort(key=lambda x: x['tiempo'])
        
        return self.resultados, memoria_consumida
    
    def obtener_ganador(self):
        if self.resultados:
            return self.resultados[0]
        return None
    
    def generar_reporte(self, memoria_consumida):
        print("\n" + "="*60)
        print("RESULTADOS DE LA CARRERA DE ALGORITMOS")
        print("="*60)
        print(f"Tamaño del arreglo: {self.tamano_datos} elementos")
        print(f"Memoria consumida: {memoria_consumida:.2f} MB")
        print("\nRanking de algoritmos por tiempo de ejecución:\n")
        
        for i, resultado in enumerate(self.resultados, 1):
            print(f"{i}. {resultado['nombre']}")
            print(f"   Tiempo: {resultado['tiempo']:.6f} segundos")
            print()
        
        ganador = self.obtener_ganador()
        print("="*60)
        print(f"GANADOR: {ganador['nombre']}")
        print(f"Tiempo: {ganador['tiempo']:.6f} segundos")
        print("="*60)