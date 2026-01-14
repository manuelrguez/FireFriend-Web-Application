from pathlib import Path
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from core.loader import load_document_from_db
import os


# creación del índice

#def build_index(documents, persist_dir):

    # usa embeddings de HuggingFace para que funcione con Ollama
#    embed_model= HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # crear el índice
#    index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)

    # persistencia
#    if not os.path.exists(persist_dir):

#        os.makedirs(persist_dir)

#    index.storage_context.persist(persist_dir=persist_dir)
#    print(f"Índice guardado en: {persist_dir}")


def build_index(tipo: str):
    persist_dir = f"indices/{tipo}"
    
    # Primero, carga los documentos (aquí debes usar tu loader que devuelve una lista de documentos)
    from core.loader import load_document_from_db
    documents = load_document_from_db(tipo)
    
    # Crear el modelo de embeddings local
    embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    # Construir el índice con el modelo de embeddings local
    index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)
    
    # Persistir el índice en la carpeta correspondiente
    index.storage_context.persist(persist_dir)
    
    print(f"Índice para '{tipo}' creado y guardado en '{persist_dir}'")

    
    