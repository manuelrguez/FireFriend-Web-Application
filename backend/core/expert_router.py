from llama_index.core import VectorStoreIndex, Document
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.settings import Settings
from llama_index.core.prompts import PromptTemplate



experts_info = {

    "prevencion": (
        "La prevención de incendios incluye todas las medidas destinadas a evitar que se produzcan fuegos, tanto en entornos"
        "forestales como en viviendas o edificios. Esto abarca la educación ambiental, el mantenimiento de instalaciones eléctricas,"
        "el uso correcto de electrodomésticos, la supervisión de fuentes de calor y la creación de planes de contingencia."
    ),
    "equipamiento": (
        "El equipamiento contra incendios incluye extintores, mantas ignífugas, hidratantes, detectores de humo, sistema de rociadores,"
        "y trajes especiales para bomberos. Su correcta instalación, mantenimiento y uso adecuado pueden ser crucial para evitar la propagación"
        "del fuego y proteger a las personas."
    ),
    "heridas": (
        "El tratamiento de heridas y quemaduras en el contexto de incendios requiere conocimientos básicos de primeros auxilios."
        "Esto incluye cómo actuar ante quemaduras de primer, segundo o tercer grado, cómo enfriar adecuadamente una zona afectada, evitar infecciones"
        "y cuando llamar a emergencias médicas."
    ),
    "coordinacion": (
        "La coordinación entre ciudadanos, brigadas de emergencia, bomberos, servicios sanitarios y autoridades locales es vital para una respuesta"
        "eficaz ante incendios. Esto incluye protocolos de evacuación, puntos de encuentro, cadenas de comunicación, sistemas de aviso y planes de"
        "emergencia comunitarios."
    ),
    "alertas": (
        "El sistema de alertas incluye señales acústicas, avisos meteorológicos, notificaciones móviles, y sistemas de predicción de incendios. Estas alertas"
        "permiten anticiparse al riesgo y actuar de forma preventiva, tanto a nivel individual como institucional."
    )
}


# Crear documentos solo una vez
documents = [
    Document(text=f"{tipo.upper()}:\n{texto}", metadata={"tipo": tipo})
    for tipo, texto in experts_info.items()
]

# Configurar embedding y LLM directamente en Settings
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
Settings.llm = Ollama(model="llama3:8b", request_timeout=240)

# Crear el índice y el motor de consulta (ya usan Settings implícitamente)
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine(similarity_top_k=8)

# Función de enrutamiento

# NUEVA FUNCIÓN: en vez de retornar solo un tipo, devuelve los textos de los top-k subexpertos,
# además del score del subexperto y textos desde los que se ha extraído la información
def select_top_k_subexpert_texts(pregunta: str, top_k: int = 3) -> list[dict]:
    result = query_engine.query(pregunta)
    top_k_nodes = result.source_nodes[:top_k]
    #top_k_texts = [node.text for node in top_k_nodes]

    seleccionados = []
    
    print("\n--- Subexpertos seleccionados ---")
    for i, node in enumerate(top_k_nodes):

        tipo = node.metadata["tipo"]
        score = node.score
        texto = node.text

        print(f"{i+1}. Tipo: {tipo} | Score: {score:.4f}")
        print(f"   Texto: {texto[:120].strip()}...\n")

        seleccionados.append ({
            "tipo": tipo,
            "texto": texto,
            "score": score
        })
        
    return seleccionados

"""
def select_subexpert(pregunta: str) -> str:
    result = query_engine.query(pregunta)
    #print("Respuesta generada por el LLM:\n", result.response)  # Opcional
    best_type = result.source_nodes[0].metadata["tipo"]
    return best_type
"""

