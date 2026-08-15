from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import configure_logging
from app.routes.health import router as health_router

configure_logging()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="RBAC-ready WhatsApp-inspired messaging backend foundation.",
    debug=settings.debug,
)

allowed_origins = [
    origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "WhatsApp Clone backend is running"}
