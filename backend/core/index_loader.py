
from llama_index.core import StorageContext, VectorStoreIndex
from llama_index.core.indices.loading import load_index_from_storage
from llama_index.vector_stores.faiss import FaissVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding



def load_index(tipo):
    persist_dir = f"indices/{tipo}"
    storage_context = StorageContext.from_defaults(persist_dir=persist_dir)
    embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    index = load_index_from_storage(storage_context, embed_model=embed_model)
    return index

    

