from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routes import account, analyses, orders, renders, webhooks
from app.services.site_photos import seed_in_background
from app.bench import bench_in_background
from app.services.keepalive import keepalive_in_background
from app.smoke import check_agents_in_background


@asynccontextmanager
async def lifespan(application: FastAPI):
    seed_in_background()
    check_agents_in_background()
    bench_in_background()
    keepalive_in_background()
    yield


def create_app() -> FastAPI:
    application = FastAPI(title="Odile API", lifespan=lifespan)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[get_settings().frontend_url],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    application.include_router(account.router)
    application.include_router(analyses.router)
    application.include_router(orders.router)
    application.include_router(renders.router)
    application.include_router(webhooks.router)
    application.add_api_route("/health", lambda: {"status": "ok"}, methods=["GET"])
    return application


app = create_app()
