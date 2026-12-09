from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routes import analyses, orders, renders, webhooks


def create_app() -> FastAPI:
    application = FastAPI(title="Odile API")
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[get_settings().frontend_url],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    application.include_router(analyses.router)
    application.include_router(orders.router)
    application.include_router(renders.router)
    application.include_router(webhooks.router)
    application.add_api_route("/health", lambda: {"status": "ok"}, methods=["GET"])
    return application


app = create_app()
