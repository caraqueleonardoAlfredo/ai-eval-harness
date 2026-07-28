from dotenv import load_dotenv
load_dotenv()

from datetime import datetime

from rag_eval import indexar_documento, calcular_recall_at_k, RAG_EVAL_DATASET
from agent_eval import juzgar_respuesta_agente


RESPUESTA_AGENTE_PROYECTO_4 = """
Con tu stack (LLM APIs de Anthropic/OpenAI, RAG con ChromaDB, agentes en LangGraph, FastAPI) analicé 5 ofertas remotas activas y las ordené según el nivel de match técnico y potencial de crecimiento inmediato.

1. Senior Python AI Engineer — WorkAnywhere.pro (Remote, Worldwide)
Match fuerte: Cubrís prácticamente todo el core técnico: LangChain/LangGraph, RAG pipelines, vector DBs (menciona explícitamente Chroma), integración con OpenAI/Anthropic, prompt engineering con structured output.
Áreas de desarrollo: Fine-tuning con LoRA/QLoRA y evaluación con DeepEval/Ragas, y AWS Bedrock.
Por qué priorizarla: Es la oferta con mayor densidad de skills que ya dominás, y el gap (fine-tuning) es justo tu roadmap declarado.

2. AI Engineer — pulsESG (US Remote)
Match fuerte: LangChain + LangGraph con foco explícito en "autonomous agents, tools, memory management", RAG con embeddings y reranking.
Áreas de desarrollo: Fine-tuning LoRA/QLoRA y experiencia con React para UI.
Por qué priorizarla: Requiere 5+ años totales pero solo 2 en AI/LLM — tu perfil encaja bien en ese framing.

3. AI-Native Engineer (Full-Stack / Agentic AI) — Vecten (Remote)
Match fuerte: FastAPI explícito, LLM providers, RAG systems, agentic frameworks (LangChain, LangGraph, CrewAI).
Áreas de desarrollo: Infraestructura cloud con Terraform/AWS/GCP y React en frontend.

4. AI Engineer — CodeTact Recruit (Remote, Worldwide)
Match fuerte: RAG pipelines, vector databases, OpenAI/Anthropic, prompt engineering, REST APIs.
Áreas de desarrollo: Docker en producción (requisito explícito, no solo nice-to-have).

5. Lead AI Engineer, Agentic and RAG Systems — EPAM Systems (Remote)
Match parcial: RAG avanzado, vector DBs, integración con AWS Bedrock/OpenAI/Anthropic.
Áreas de desarrollo: Es un rol de Lead, con fuerte énfasis en Kubernetes/Docker en producción real, excede tu experiencia actual.
Por qué está en último lugar: El nivel de seniority esperado está un escalón por encima de tu etapa actual de desarrollo.

Recomendación de acción: Aplicá primero a WorkAnywhere.pro y pulsESG en paralelo. Mientras avanza el proceso, dedicá tiempo a un proyecto rápido de fine-tuning y Docker en producción.
"""


def generar_reporte_markdown(resultado_rag: dict, juicio_agente) -> str:
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

    lineas = [
        f"# Reporte de Evaluación — {fecha}",
        "",
        "## 1. RAG (Proyecto 3) — Métrica automática: Recall@k",
        "",
        f"- **Recall@{resultado_rag['k']}:** {resultado_rag['recall']:.2%} ({resultado_rag['aciertos']}/{resultado_rag['total_casos']})",
        "",
        "| Pregunta | Palabra clave | Encontrado |",
        "|---|---|---|",
    ]

    for item in resultado_rag["detalle"]:
        estado = "✅" if item["encontrado"] else "❌"
        lineas.append(f"| {item['pregunta']} | `{item['palabra_clave']}` | {estado} |")

    lineas += [
        "",
        "## 2. Agente evaluador de ofertas (Proyecto 4) — LLM-as-judge",
        "",
        f"- **Puntaje general:** {juicio_agente.puntaje_general}/5",
        f"- **Ranking claro:** {'✅' if juicio_agente.tiene_ranking_claro else '❌'}",
        f"- **Justificado con evidencia:** {'✅' if juicio_agente.justifica_con_evidencia else '❌'}",
        f"- **Honesto sobre gaps:** {'✅' if juicio_agente.es_honesto_sobre_gaps else '❌'}",
        "",
        f"**Razón del juez:** {juicio_agente.razon}",
        "",
        "---",
        "",
        "*Reporte generado automáticamente por `generar_reporte.py`.*",
    ]

    return "\n".join(lineas)


if __name__ == "__main__":
    print("Evaluando RAG...")
    coleccion = indexar_documento("docs/el_patito_feo_andersen.pdf", "patito_feo")
    resultado_rag = calcular_recall_at_k(coleccion, RAG_EVAL_DATASET, k=5)

    print("Evaluando agente con LLM-as-judge...")
    juicio_agente = juzgar_respuesta_agente(RESPUESTA_AGENTE_PROYECTO_4)

    print("Generando reporte...")
    reporte = generar_reporte_markdown(resultado_rag, juicio_agente)

    with open("reporte_eval.md", "w", encoding="utf-8") as f:
        f.write(reporte)

    print("\nReporte guardado en reporte_eval.md")
    print(f"\nResumen: RAG recall@{resultado_rag['k']} = {resultado_rag['recall']:.2%} | Agente = {juicio_agente.puntaje_general}/5")