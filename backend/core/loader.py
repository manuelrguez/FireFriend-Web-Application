#from llama_index.readers.file import PDFReader
#from pathlib import Path


# carga y conversión de PDFs

#def load_documents_from_folder(folder_path):

#    reader = PDFReader()
#    documents = []

#    for pdf_file in Path(folder_path).glob("*.pdf"):

#        docs = reader.load_data(file=pdf_file)
#        documents.extend(docs)

#    return documents


from core.database import obtener_pdf_por_tipo
from llama_index.core.readers import SimpleDirectoryReader
import os
from pathlib import Path


def load_document_from_db(tipo):

    nombre_archivo, contenido_pdf = obtener_pdf_por_tipo(tipo)

    if not contenido_pdf:

        raise ValueError(f"No se encontró el documento de tipo '{tipo}' en la base de datos.")
    
    temp_dir = Path("temp_pdfs")
    temp_dir.mkdir(exist_ok=True)
    temp_path = temp_dir / nombre_archivo

    with open(temp_path, 'wb') as f:

        f.write(contenido_pdf)
    
    documents = SimpleDirectoryReader(input_dir="temp_pdfs").load_data()
    os.remove(temp_path)    # limpiar después de cargar

    return documents


