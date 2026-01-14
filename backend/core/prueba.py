from llama_index.llms.ollama import Ollama

llm = Ollama(model="llama3.1:8b")

response = llm.complete("¿Cómo puedo prevenir un incendio en mi casa?")
print("Respuesta del modelo:", response)
