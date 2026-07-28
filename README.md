# AI Eval Harness — Arnés de evaluación para sistemas RAG y agentes

> Herramienta reusable que evalúa sistemas de IA construidos en proyectos anteriores (RAG y agentes) combinando dos enfoques complementarios: métricas automáticas verificables (recall@k) para tareas con respuesta objetiva, y LLM-as-judge para tareas con criterio de calidad más subjetivo. Genera un reporte consolidado en Markdown, listo para integrarse a un pipeline de CI.

![python](https://img.shields.io/badge/python-3.11+-blue) ![status](https://img.shields.io/badge/status-funcional-brightgreen) ![api](https://img.shields.io/badge/API-Anthropic-8A2BE2)

## Resultado

| Sistema evaluado | Método | Resultado |
|---|---|---|
| RAG (Proyecto 3) | Recall@5 (métrica automática) | 71.43% (5/7) |
| Agente evaluador de ofertas (Proyecto 4) | LLM-as-judge (criterio de calidad) | 5/5 |

Ver el reporte completo generado automáticamente en [`reporte_eval.md`](./reporte_eval.md).

## Por qué este proyecto

"Eval literacy" — la capacidad de medir objetivamente si un sistema de IA funciona, no solo probarlo a ojo — es, según el análisis de mercado que guio este roadmap, la señal más consistente de experiencia real construyendo con LLMs. Este proyecto no mide un solo sistema: construye una **herramienta reusable** que evalúa múltiples proyectos con el enfoque de métrica correcto para cada caso, algo más cercano a lo que un equipo de ingeniería mantiene en producción que a un script de prueba aislado.

## Stack

- **Lenguaje:** Python 3.11+
- **LLM:** Anthropic API (Claude Sonnet 5), tanto para el RAG evaluado como para el evaluador LLM-as-judge
- **Recuperación (RAG evaluado):** ChromaDB + embeddings multilingües
- **Validación de datos:** Pydantic

## Cómo correrlo

```bash
# 1. Cloná el repo
git clone https://github.com/caraqueleonardoAlfredo/ai-eval-harness.git
cd ai-eval-harness

# 2. Entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Dependencias
pip install -r requirements.txt

# 4. API key
cp .env.example .env
# Completá ANTHROPIC_API_KEY= en .env

# 5. Generar el reporte consolidado
python generar_reporte.py
```

Esto corre ambas evaluaciones y guarda el resultado en `reporte_eval.md`.

## Arquitectura

```
generar_reporte.py (orquestador)
      │
      ├──► rag_eval.py
      │      │
      │      ▼
      │    Indexa PDF → ChromaDB → recall@k sobre dataset de preguntas conocidas
      │
      └──► agent_eval.py
             │
             ▼
           Respuesta real del agente → Claude Sonnet 5 (juez) → JuicioCalidad (Pydantic)

      Ambos resultados se consolidan en reporte_eval.md
```

## Decisiones de diseño

- **Dos tipos de métrica, no uno solo.** Recall@k funciona cuando existe una respuesta objetivamente verificable (¿el chunk correcto está entre los recuperados?). Para evaluar la calidad de un ranking con justificaciones (una tarea más subjetiva), se usa un segundo LLM como juez, con un schema Pydantic que fuerza una evaluación estructurada y auditable — no solo un puntaje sin explicación.
- **El resultado de cada evaluación es un objeto estructurado, no texto suelto.** Tanto `calcular_recall_at_k` como `juzgar_respuesta_agente` devuelven datos procesables (diccionario / modelo Pydantic), no solo texto impreso — condición necesaria para poder consolidar ambos resultados en un reporte único y, eventualmente, integrarlos a un pipeline de CI.
- **El reindexado del RAG es autocontenido dentro del harness.** En vez de depender del repo original del Proyecto 3, este proyecto reconstruye el pipeline mínimo necesario (chunking, embeddings, Chroma) — permite que el eval harness se ejecute de forma independiente, sin acoplarse a la estructura de otro repositorio.

## Lo que aprendí

- **Un evaluador LLM-as-judge no es determinístico por defecto, y ya no se puede forzar con `temperature=0`.** Los modelos de esta generación (Claude Sonnet 5) deprecaron el control de temperatura como parámetro — la recomendación vigente de Anthropic es lograr consistencia mediante instrucciones explícitas en el prompt, no mediante configuración de muestreo. Es un cambio de paradigma real, no un detalle menor: la industria está moviendo el control de determinismo del nivel de API al nivel de prompt engineering.
- **Reproducir un experimento previo (mismo recall@5 = 71.43%) es en sí mismo una validación.** Confirmar que una versión "empaquetada" de un pipeline reproduce exactamente el resultado original demuestra que el reempaquetado no introdujo cambios de comportamiento — una práctica de ingeniería que da confianza antes de integrar algo a un sistema más grande.
- **Las métricas automáticas y el LLM-as-judge no compiten, se complementan.** Recall@k es objetivo pero ciego a matices de calidad (por ejemplo, no puede evaluar si una justificación es genuinamente convincente). LLM-as-judge captura esos matices, pero sacrifica algo de objetividad y reproducibilidad — usar ambos donde corresponde da una imagen más completa que forzar un solo enfoque para todo.

## Próximos pasos

- [ ] Integrar este eval harness a un pipeline de GitHub Actions (Proyecto 8), corriendo automáticamente en cada push a los repos evaluados
- [ ] Sumar un tercer tipo de evaluación: costo y latencia por request, no solo calidad de la respuesta
- [ ] Expandir el dataset de LLM-as-judge con múltiples respuestas del agente (no solo una), para medir consistencia del propio agente, no solo del evaluador

---

Construido por Leonardo Alfredo Caraque — [GitHub](https://github.com/caraqueleonardoAlfredo)