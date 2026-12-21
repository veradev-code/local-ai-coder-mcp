import time

def buscar_duplicados(lista_datos):
    # Optimizado con O(n) complejidad
    duplicados = []
    vistos = set()
    for dato in lista_datos:
        if dato in vistos:
            if dato not in duplicados:
                duplicados.append(dato)
        else:
            vistos.add(dato)
    return duplicados

def construir_reporte(usuarios):
    # Optimizado con uso de join
    reporte = "\n".join(
        f"Usuario: {u['id']} - Nombre: {u['nombre']} - Activo: {u['activo']}"
        for u in usuarios
    )
    return reporte

def procesar_lote():
    datos = [x % 500 for x in range(15000)]
    usuarios = [
        {"id": i, "nombre": f"User_{i}", "activo": i % 2 == 0}
        for i in range(10000)
    ]

    inicio = time.time()
    reps = buscar_duplicados(datos)
    texto = construir_reporte(usuarios)
    fin = time.time()

    print(f"Duplicados encontrados: {len(reps)}")
    print(f"Largo del reporte: {len(texto)} caracteres")
    print(f"Tiempo total: {fin - inicio:.4f} segundos")

if __name__ == "__main__":
    procesar_lote()

