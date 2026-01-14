from database import init_db, insertar_pdf
import os

print("Iniciando carga de PDFs en la base de datos...")

init_db()

ruta_base = "../doc"  # donde están los PDFs
print(f"Ruta base de PDFs: {os.path.abspath(ruta_base)}")

contador_insertados = 0

for root, dirs, files in os.walk(ruta_base):
    print(f"Explorando carpeta: {root}")
    for nombre in files:
        if nombre.endswith(".pdf"):
            ruta = os.path.join(root, nombre)
            tipo = os.path.basename(root)  # nombre de la subcarpeta como tipo
            print(f"Archivo detectado: {nombre} - Tipo: {tipo} - Ruta: {ruta}")
            try:
                insertar_pdf(nombre, tipo, ruta)
                print(f"Insertado: {nombre} (tipo: {tipo})")
                contador_insertados += 1
            except Exception as e:
                print(f"Error insertando {nombre}: {e}")

print(f"Proceso terminado. PDFs insertados: {contador_insertados}")

