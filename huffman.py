import heapq



#Nodo del arbol de Huffman

class Nodo:
    def __init__(self, simbolo=None, frecuencia=0):
        self.simbolo    = simbolo
        self.frecuencia = frecuencia
        self.izquierda  = None
        self.derecha    = None

    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia




def calcular_frecuencias(texto):
    frecuencias={}
    for c in texto:
        if c in frecuencias:
            frecuencias[c] += 1
        else:
            frecuencias[c] = 1
    return frecuencias


def construir_arbol(frecuencias):
    heap=[Nodo(simbolo, freq) for simbolo, freq in frecuencias.items()]
    heapq.heapify(heap)

    while len(heap)>1:
        izq=heapq.heappop(heap)
        der=heapq.heappop(heap)

        padre = Nodo(frecuencia=izq.frecuencia + der.frecuencia)
        padre.izquierda = izq
        padre.derecha   = der

        heapq.heappush(heap, padre)

    return heap[0]  


#Generacion de tablas

def generar_codigos(nodo, prefijo="", tabla=None):
    if tabla is None:
        tabla = {}

    if nodo is None:
        return tabla

    if nodo.simbolo is not None:          
        tabla[nodo.simbolo] = prefijo or "0"
    else:
        generar_codigos(nodo.izquierda, prefijo + "0", tabla)
        generar_codigos(nodo.derecha,   prefijo + "1", tabla)

    return tabla




def codificar(texto, tabla):
    return "".join(tabla[c] for c in texto)


def decodificar(bits, raiz):
    resultado = []
    nodo_actual = raiz

    for bit in bits:
        nodo_actual = nodo_actual.izquierda if bit == "0" else nodo_actual.derecha

        if nodo_actual.simbolo is not None:   
            resultado.append(nodo_actual.simbolo)
            nodo_actual = raiz

    return "".join(resultado)




def mostrar_tabla(tabla):
    print(f"\n{'Simbolo':<12} {'Codigo'}")
    print("-" * 30)
    for simbolo, codigo in sorted(tabla.items(), key=lambda x: len(x[1])):
        nombre = repr(simbolo)
        print(f"{nombre:<12} {codigo}")


def mostrar_bits(bits, ancho=60):
    print(f"\nBits codificados ({len(bits)} bits):")
    for i in range(0, len(bits), ancho):
        print(" ", bits[i:i + ancho])




def huffman(ruta_archivo):
    #Leer el archivo
    with open(ruta_archivo, encoding="utf-8") as f:
        texto = f.read()

    if not texto:
        print("El archivo esta vacio.")
        return

    print(f"Texto original ({len(texto)} caracteres):\n  {texto[:80]}{'...' if len(texto) > 80 else ''}")

    #Frecuencias
    frecuencias = calcular_frecuencias(texto)
    print(f"\nCaracteres unicos: {len(frecuencias)}")

    # Arbol de Huffman
    raiz = construir_arbol(frecuencias)

    #Tabla de códigos
    tabla = generar_codigos(raiz)
    mostrar_tabla(tabla)

    #Codificar
    bits = codificar(texto, tabla)
    mostrar_bits(bits)

    bits_originales = len(texto) * 8
    print(f"\nCompresion: {bits_originales} bits -> {len(bits)} bits "
          f"({100 * (1 - len(bits) / bits_originales):.1f}% reduccion)")

    #Decodificar y verificar
    texto_recuperado = decodificar(bits, raiz)
    ok = texto_recuperado == texto
    print(f"\nVerificacion: {'El texto recuperado coincide con el original.' if ok else 'Error, no coinciden.'}")


if __name__ == "__main__":
    ruta = input("Ruta del archivo: ")
    huffman(ruta)
