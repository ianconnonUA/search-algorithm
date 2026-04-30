from search_algorithm import Trie, AVLTree
import time
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# BENCHMARK: COMPARACIÓN DE RENDIMIENTO
# ==========================================
def run_benchmark():
    trie = Trie()
    avl = AVLTree()

    # 1. CARGA DE DATOS DESDE TXT
    print("\n--- CARGANDO DATOS ---")
    try:
        with open('products.txt', 'r', encoding='utf-8') as f:
            datos = [linea.strip() for linea in f if linea.strip()]
        print(f"Se cargaron {len(datos)} productos del archivo.")
    except FileNotFoundError:
        print("Error: No se encontró 'products.txt'.")
        return

    # Multiplicamos los datos para estresar un poco la memoria y ver diferencias reales
    datos_extendidos = datos * 50 

    # 2. PRUEBA DE INSERCIÓN
    print("\n--- PRUEBA DE INSERCIÓN ---")
    
    inicio = time.perf_counter()
    for item in datos_extendidos: 
        trie.insert(item)
    trie_insert_time = time.perf_counter() - inicio
    print(f"Trie tardó: {trie_insert_time:.4f} segundos")

    inicio = time.perf_counter()
    for item in datos_extendidos: 
        avl.insert(item)
    avl_insert_time = time.perf_counter() - inicio
    print(f"AVL tardó:  {avl_insert_time:.4f} segundos")

    # 3. PRUEBA DE BÚSQUEDA
    print("\n--- PRUEBA DE BÚSQUEDA ---")
    
    busquedas = [
        "OnePlus 108 cm",
        "Classmate Long Notebook",
        "Apsara Platinum",
        "Duracell Ultra"
    ]

    trie_search_times = []
    avl_search_times = []

    for query in busquedas:
        print(f"\nBuscando: '{query}'")
        
        inicio = time.perf_counter()
        res_trie = trie.search(query)
        tiempo_trie = time.perf_counter() - inicio
        trie_search_times.append(tiempo_trie)
        print(f" Trie -> Encontró {len(res_trie)} en {tiempo_trie:.6f} seg")

        inicio = time.perf_counter()
        res_avl = avl.search(query)
        tiempo_avl = time.perf_counter() - inicio
        avl_search_times.append(tiempo_avl)
        print(f" AVL  -> Encontró {len(res_avl)} en {tiempo_avl:.6f} seg")
    
    # ==========================================
    # 4. GENERACIÓN DEL GRÁFICO
    # ==========================================
    print("\nGenerando gráfico de resultados...")
    
    # Configuramos el estilo y tamaño del gráfico
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle('Comparación de Rendimiento: Suffix Trie vs Árbol AVL', fontsize=16, fontweight='bold', color='#004a99')

    # Gráfico 1: Tiempos de Inserción
    modelos = ['Suffix Trie\n(Indexación Agresiva)', 'Árbol AVL\n(Indexación Simple)']
    tiempos_insercion = [trie_insert_time, avl_insert_time]
    colores_insercion = ['#4da6ff', '#004a99']
    
    barras1 = ax1.bar(modelos, tiempos_insercion, color=colores_insercion)
    ax1.set_title('Tiempo de Inserción (Creación del Índice)', fontsize=12)
    ax1.set_ylabel('Segundos (Menos es mejor)')
    
    # Agregar los números arriba de las barras de inserción
    for bar in barras1:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + 0.05, f'{yval:.2f}s', ha='center', va='bottom', fontweight='bold')

    # Gráfico 2: Tiempos de Búsqueda
    x = np.arange(len(busquedas))
    width = 0.35

    barras2_trie = ax2.bar(x - width/2, trie_search_times, width, label='Suffix Trie', color='#4da6ff')
    barras2_avl = ax2.bar(x + width/2, avl_search_times, width, label='Árbol AVL', color='#004a99')

    ax2.set_title('Tiempos de Búsqueda por Fragmentos', fontsize=12)
    ax2.set_ylabel('Segundos (Menos es mejor)')
    ax2.set_xticks(x)
    
    # Acortamos los nombres para el eje X
    etiquetas_cortas = ["OnePlus", "Classmate", "Apsara", "Duracell"]
    ax2.set_xticklabels(etiquetas_cortas)
    ax2.legend()

    # Ajustamos y guardamos la imagen
    plt.tight_layout()
    nombre_imagen = 'benchmark_resultados.png'
    plt.savefig(nombre_imagen, dpi=300, bbox_inches='tight')
    print(f"¡Gráfico guardado exitosamente como '{nombre_imagen}' en tu carpeta!")

if __name__ == "__main__":
    run_benchmark()