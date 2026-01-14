from core.loader import load_document_from_db
from core.index_builder import build_index
from core.index_loader import load_index
from core.query_engine import generate_answer_from_subexperts
from core.expert_router import select_top_k_subexpert_texts

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


# EJECUTAR CONEXIÓN CON FRONTEND -> uvicorn main:app --reload


# Inicializamos FastAPI
app = FastAPI()

# Habilitamos CORS para permitir llamadas desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo de entrada Pydantic
class ConsultaRequest(BaseModel):
    consulta: str


"""
expertos = [

    "prevencion",
    "equipamiento",
    "heridas",
    "coordinacion",
    "alertas"
]

for experto in expertos:

    folder_path = f"doc/{experto}"
    persist_dir = f"indices/{experto}"

    print(f"Procesando documento de {experto}...")
    docs = load_document_from_db(experto)

    print(f"Procesando índice para {experto}...")
    build_index(experto)
"""


# Ruta de consulta
@app.post("/consulta")
def responder_consulta(req: ConsultaRequest):

    #Extrae la consulta del JSON
    pregunta = req.consulta

    # Paso 1: seleccionar los subexpertos más relevantes
    top_k_data = select_top_k_subexpert_texts(pregunta, top_k=7)

    # Paso 2: generar la respuesta (junto con subexpertos escogidos, textos y score)
    respuesta = generate_answer_from_subexperts(top_k_data, pregunta)

    return {

        "respuesta": respuesta,
        "subexpertos": [
            {
                "tipo": item["tipo"],
                "score": round(item["score"], 4),
                "texto": item["texto"]
            }
            for item in top_k_data
        ]
    }

# Mantener el modo consola para hacer pruebas en terminal
if __name__ == "__main__":
    pregunta = input("Haz tu consulta: \n> ")
    top_k_texts = select_top_k_subexpert_texts(pregunta, top_k=7)
    respuesta = generate_answer_from_subexperts(top_k_texts, pregunta)
    print("\nRespuesta:")
    print(respuesta)



