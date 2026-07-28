# Reporte de Evaluación — 2026-07-28 08:30

## 1. RAG (Proyecto 3) — Métrica automática: Recall@k

- **Recall@5:** 71.43% (5/7)

| Pregunta | Palabra clave | Encontrado |
|---|---|---|
| ¿Cómo era el clima al principio del cuento? | `verano` | ✅ |
| ¿Qué idioma hablaba la cigüeña? | `egipcio` | ✅ |
| ¿Qué apiló el campesino sobre las praderas? | `heno` | ✅ |
| ¿Dónde cayó el patito feo cuando huyó asustado en la casa del campesino? | `manteca` | ❌ |
| ¿Qué le ofrecieron los gansos silvestres al patito feo? | `gansitas` | ✅ |
| ¿Qué querían hacer los niños de la casa con el patito? | `jugar` | ❌ |
| ¿Cómo describían los animales al patito feo? | `feo` | ✅ |

## 2. Agente evaluador de ofertas (Proyecto 4) — LLM-as-judge

- **Puntaje general:** 5/5
- **Ranking claro:** ✅
- **Justificado con evidencia:** ✅
- **Honesto sobre gaps:** ✅

**Razón del juez:** La respuesta presenta un ranking explícito de 5 ofertas, cada una justificada con detalles técnicos concretos (LangGraph, RAG, ChromaDB, FastAPI, Docker, Kubernetes, seniority) en vez de frases genéricas. Además es honesta sobre los gaps del candidato (fine-tuning, AWS Bedrock, Docker en producción, nivel de seniority para el rol Lead) sin exagerar ni ocultar, y cierra con una recomendación de acción concreta y coherente con el análisis.

---

*Reporte generado automáticamente por `generar_reporte.py`.*