from llama_index.llms.ollama import Ollama
from core.index_loader import load_index
from llama_index.core.llms import ChatMessage


def generate_answer_from_subexperts(subexpert_nodes: list[dict], pregunta: str) -> str:
    llm = Ollama(model="llama3:8b", request_timeout=240)

    contexto = "\n\n".join([entry["texto"] for entry in subexpert_nodes])

    system_prompt = (
        "Eres un asistente experto en gestión de emergencias por incendios. "
        "Tu tarea es responder de forma clara, completa y en español, usando exclusivamente "
        "la información proporcionada en el contexto. "
        "Tu respuesta debe ser informativa, detallada y útil para una persona que necesita orientación urgente. "
        "Incluye pasos concretos, consejos prácticos y advertencias si es necesario. "
        "Siempre que sea necesario, utilizarás el número '112' como número de emergencia de los bomberos, aunque puedes añadir algo como: 'o el número asociado a emergencias en tu región'."
        "Si no hay información suficiente, responde: 'No dispongo de información suficiente para responder a esta consulta.'"
    )

    messages = [
        ChatMessage(role="system", content=system_prompt),
        ChatMessage(role="user", content=f"Contexto:\n{contexto}\n\nConsulta: {pregunta}"),
    ]

    response = llm.chat(messages)
    return response.message.content


"""
def query_index(index, pregunta):

    llm = Ollama(model="llama3:8b", request_timeout=240)

    prompt_template = (
        "Eres un asistente experto en gestión de emergencias por incendios. "
        "Tu tarea es responder de forma clara, completa y en español, usando exclusivamente "
        "la información del índice que te proporciono. "
        "Tu respuesta debe ser informativa, detallada y útil para una persona que necesita orientación urgente. "
        "Incluye pasos concretos, consejos prácticos y advertencias si es necesario. "
        "Si no hay información suficiente, responde: 'No dispongo de información suficiente para responder a esta consulta.'\n\n"
        "Consulta: {query}\n\n"
        "Respuesta:"
    )


    query_engine = index.as_query_engine(
        llm=llm,
        similarity_top_k=8,
        prompt_template=prompt_template,
    )

    result = query_engine.query(pregunta)

    print("\n--- Subexpertos considerados ---")
    for i, node in enumerate(result.source_nodes):
        print(f"{i+1}. Texto origen:")
        print(f"   Score: {node.score:.4f}")
        print(f"   Texto: {node.text[:150].strip()}...\n")

    return result.response
"""

    
