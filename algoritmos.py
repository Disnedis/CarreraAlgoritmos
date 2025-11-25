import time

def busqueda_secuencial(arr, valor):
    for i in range(len(arr)):
        if arr[i] == valor:
            return i
    return -1

def busqueda_binaria(arr, valor):
    izquierda = 0
    derecha = len(arr) - 1
    
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        
        if arr[medio] == valor:
            return medio
        elif arr[medio] < valor:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    
    return -1

def ordenamiento_burbuja(arr):
    n = len(arr)
    arr_copia = arr.copy()
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr_copia[j] > arr_copia[j + 1]:
                arr_copia[j], arr_copia[j + 1] = arr_copia[j + 1], arr_copia[j]
    
    return arr_copia

def quicksort(arr):
    arr_copia = arr.copy()
    
    def _quicksort_recursivo(arreglo, bajo, alto):
        if bajo < alto:
            pivote_indice = particionar(arreglo, bajo, alto)
            _quicksort_recursivo(arreglo, bajo, pivote_indice - 1)
            _quicksort_recursivo(arreglo, pivote_indice + 1, alto)
    
    def particionar(arreglo, bajo, alto):
        pivote = arreglo[alto]
        i = bajo - 1
        
        for j in range(bajo, alto):
            if arreglo[j] <= pivote:
                i += 1
                arreglo[i], arreglo[j] = arreglo[j], arreglo[i]
        
        arreglo[i + 1], arreglo[alto] = arreglo[alto], arreglo[i + 1]
        return i + 1
    
    _quicksort_recursivo(arr_copia, 0, len(arr_copia) - 1)
    return arr_copia

def ordenamiento_insercion(arr):
    arr_copia = arr.copy()
    n = len(arr_copia)
    
    for i in range(1, n):
        clave = arr_copia[i]
        j = i - 1
        
        while j >= 0 and arr_copia[j] > clave:
            arr_copia[j + 1] = arr_copia[j]
            j -= 1
        
        arr_copia[j + 1] = clave
    
    return arr_copia

def ejecutar_algoritmo(nombre, funcion, datos, valor_busqueda=None):
    inicio = time.time()
    
    if valor_busqueda is not None:
        resultado = funcion(datos, valor_busqueda)
    else:
        resultado = funcion(datos)
    
    fin = time.time()
    tiempo_total = fin - inicio
    
    return {
        'nombre': nombre,
        'tiempo': tiempo_total,
        'resultado': resultado
    }