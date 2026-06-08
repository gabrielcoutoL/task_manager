from fastapi import FastAPI

from routes import health_router, tasks_router  # tasks_router estava faltando

tags_metadata = [
    {
        "name": "Health",
        "description": "Operações de health check da aplicação (liveness e readiness)",
    },
    {"name": "Tasks", "description": "Operações de CRUD de tarefas"},
]

app = FastAPI(
    title="Task Manager",
    version="1.0.0",
    description="Aplicativo para gerenciamento de tarefas",
    openapi_tags=tags_metadata,
)

app.include_router(health_router.router)
app.include_router(tasks_router.router)
