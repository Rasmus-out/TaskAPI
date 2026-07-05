from fastapi import FastAPI

from app.api.routes.tasks import router as tasks_router


app = FastAPI(
    title="Task API",
    description="Small asynchronous REST API for task management.",
    version="0.1.0",
)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(tasks_router)
