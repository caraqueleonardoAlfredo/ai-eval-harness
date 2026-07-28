from dotenv import load_dotenv
load_dotenv()

import anthropic
from pydantic import BaseModel, Field

client = anthropic.Anthropic()


class JuicioCalidad(BaseModel):
    tiene_ranking_claro: bool = Field(description="La respuesta presenta un ranking ordenado y explícito de opciones")
    justifica_con_evidencia: bool = Field(description="Cada posición del ranking se justifica con datos concretos (skills, modalidad, seniority), no con frases genéricas")
    es_honesto_sobre_gaps: bool = Field(description="La respuesta menciona honestamente las carencias del perfil frente a los requisitos, sin exagerar ni ocultar")
    puntaje_general: int = Field(description="Puntaje del 1 al 5 de la calidad general de la respuesta como asesor de búsqueda laboral")
    razon: str = Field(description="Breve justificación del puntaje otorgado")


def juzgar_respuesta_agente(respuesta_del_agente: str) -> JuicioCalidad:
    """Usa un LLM para evaluar la calidad de una respuesta de ranking de ofertas."""
    resultado = client.messages.parse(
        model="claude-sonnet-5",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"""Evaluá la siguiente respuesta de un agente que rankea ofertas de trabajo
para un candidato. Sé estricto, objetivo y consistente en tu evaluación — ante la misma
respuesta, tu juicio debe ser siempre el mismo.

Respuesta a evaluar:
{respuesta_del_agente}"""
        }],
        output_format=JuicioCalidad,
    )
    return resultado.parsed_output


if __name__ == "__main__":
    respuesta_real_del_agente = """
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

    juicio = juzgar_respuesta_agente(respuesta_real_del_agente)
    print(juicio.model_dump_json(indent=2))