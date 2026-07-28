from dotenv import load_dotenv
load_dotenv()

from pypdf import PdfReader
import chromadb
from chromadb.utils import embedding_functions

# --- Reindexado mínimo, autocontenido (mismo pipeline del Proyecto 3) ---

funcion_embeddings = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2"
)

chroma_client = chromadb.PersistentClient(path="./chroma_db_eval")


def cargar_pdf(ruta_pdf: str) -> str:
    reader = PdfReader(ruta_pdf)
    texto_completo = ""
    for pagina in reader.pages:
        texto_completo += pagina.extract_text() + "\n"
    return texto_completo


def trocear_texto(texto: str, tamano_chunk: int = 500, overlap: int = 50) -> list[str]:
    chunks = []
    inicio = 0
    while inicio < len(texto):
        chunks.append(texto[inicio:inicio + tamano_chunk])
        inicio += tamano_chunk - overlap
    return chunks


def indexar_documento(ruta_pdf: str, nombre_documento: str):
    try:
        chroma_client.delete_collection(name="documentos_eval")
    except Exception:
        pass

    coleccion = chroma_client.get_or_create_collection(
        name="documentos_eval",
        embedding_function=funcion_embeddings,
    )
    texto = cargar_pdf(ruta_pdf)
    chunks = trocear_texto(texto)
    ids = [f"{nombre_documento}_chunk_{i}" for i in range(len(chunks))]
    coleccion.upsert(documents=chunks, ids=ids)
    return coleccion


def buscar_chunks_raw(coleccion, pregunta: str, k: int = 5) -> list[str]:
    resultados = coleccion.query(query_texts=[pregunta], n_results=k)
    return resultados["documents"][0]


# --- Dataset de evaluación (mismo del Proyecto 3, con la fuente de cada palabra clave) ---

RAG_EVAL_DATASET = [
    {"pregunta": "¿Cómo era el clima al principio del cuento?", "palabra_clave": "verano"},
    {"pregunta": "¿Qué idioma hablaba la cigüeña?", "palabra_clave": "egipcio"},
    {"pregunta": "¿Qué apiló el campesino sobre las praderas?", "palabra_clave": "heno"},
    {"pregunta": "¿Dónde cayó el patito feo cuando huyó asustado en la casa del campesino?", "palabra_clave": "manteca"},
    {"pregunta": "¿Qué le ofrecieron los gansos silvestres al patito feo?", "palabra_clave": "gansitas"},
    {"pregunta": "¿Qué querían hacer los niños de la casa con el patito?", "palabra_clave": "jugar"},
    {"pregunta": "¿Cómo describían los animales al patito feo?", "palabra_clave": "feo"},
]


def calcular_recall_at_k(coleccion, dataset: list[dict], k: int = 5) -> dict:
    """Devuelve el recall@k y el detalle por pregunta, no solo el número final."""
    resultados_detalle = []
    aciertos = 0

    for caso in dataset:
        chunks = buscar_chunks_raw(coleccion, caso["pregunta"], k=k)
        encontrado = any(caso["palabra_clave"].lower() in c.lower() for c in chunks)
        if encontrado:
            aciertos += 1
        resultados_detalle.append({
            "pregunta": caso["pregunta"],
            "palabra_clave": caso["palabra_clave"],
            "encontrado": encontrado,
        })

    return {
        "metrica": "recall@k",
        "k": k,
        "total_casos": len(dataset),
        "aciertos": aciertos,
        "recall": aciertos / len(dataset),
        "detalle": resultados_detalle,
    }


if __name__ == "__main__":
    coleccion = indexar_documento("docs/el_patito_feo_andersen.pdf", "patito_feo")
    resultado = calcular_recall_at_k(coleccion, RAG_EVAL_DATASET, k=5)

    print(f"Recall@{resultado['k']}: {resultado['recall']:.2%} ({resultado['aciertos']}/{resultado['total_casos']})")
    for item in resultado["detalle"]:
        estado = "✅" if item["encontrado"] else "❌"
        print(f"  {estado} {item['pregunta'][:50]}... -> '{item['palabra_clave']}'")