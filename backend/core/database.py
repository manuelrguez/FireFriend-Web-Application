import sqlite3
from pathlib import Path

# Definimos la ruta absoluta a la base de datos 'documentos.db', ubicada en el directorio raíz del proyecto
DB_PATH = Path(__file__).parent.parent / "documentos.db"

# Función para inicializar la base de datos y crear la tabla si no existe
def init_db():

    # Se establece la conexión con la base de datos
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # Se ejecuta una consulta SQL para crear la tabla 'documentos' si no existe aún
    c.execute('''
        CREATE TABLE IF NOT EXISTS documentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            tipo TEXT NOT NULL,
            contenido BLOB NOT NULL
        )
    ''')

    # Se guardan los cambios y se cierra la conexión
    conn.commit()
    conn.close()


# Función para insertar un archivo PDF en la base de datos
def insertar_pdf(nombre, tipo, ruta_pdf):

    # Se abre el archivo PDF en modo binario
    with open(ruta_pdf, 'rb') as f:

        contenido = f.read()    # se lee todo el contenido binario

    # Se establece conexión con la base de datos
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # Se inserta un nuevo registro en la tabla 'documentos'
    c.execute('INSERT INTO documentos (nombre, tipo, contenido) VALUES (?, ?, ?)', (nombre, tipo, contenido))

    # Se guardan los cambios y se cierra la conexión
    conn.commit()
    conn.close()


# Función para obtener un único PDF de un tipo específico (subexperto)
def obtener_pdf_por_tipo(tipo):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Se busca el primer documento que coincida con el tipo indicado
    cursor.execute("SELECT nombre, contenido FROM documentos WHERE tipo = ?", (tipo,))

    resultado = cursor.fetchone()   # se obtiene el primer resultado si existe

    conn.close()

    if resultado:
        return resultado    # se devuelve tupla con nombre y contenido binario
    else:
        return None         # no devuelve nada


# Función para borrar todos los PDFs almacenados en la base de datos
def borrar_pdfs():

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # Se ejecuta un borrado total de todos los documentos
    c.execute('DELETE FROM documentos')
    conn.commit()
    conn.close()

    
