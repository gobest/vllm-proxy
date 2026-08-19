import logging
import sys
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_config
from app.routes import v1
from app.routes import dashboard
from app.services.proxy import get_proxy
from app.services.database import get_database


def setup_logging():
    config = get_config()
    log_level = getattr(logging, config.logging.level.upper(), logging.INFO)
    log_path = Path(config.logging.path)
    log_path.mkdir(parents=True, exist_ok=True)

    fmt = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    logging.basicConfig(
        level=log_level,
        format=fmt,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_path / "app.log", encoding="utf-8"),
        ],
    )

    err_handler = logging.FileHandler(log_path / "error.log", encoding="utf-8")
    err_handler.setLevel(logging.ERROR)
    err_handler.setFormatter(logging.Formatter(fmt))
    logging.getLogger().addHandler(err_handler)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    db = get_database()
    await db.init()
    config = get_config()
    logging.info(f"Starting vLLM Proxy on {config.server.host}:{config.server.port}")
    logging.info(f"Registered models: {list(config.models.keys())}")

    yield

    proxy = get_proxy()
    await proxy.close()
    await db.close()
    logging.info("vLLM Proxy stopped")


def create_app() -> FastAPI:
    config = get_config()

    app = FastAPI(
        title="vLLM Proxy",
        description="LLM Gateway for OpenCode",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(v1.router)
    app.include_router(dashboard.router)

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    @app.get("/")
    async def root():
        return {
            "name": "vLLM Proxy",
            "version": "1.0.0",
            "docs": "/docs",
            "dashboard": "/dashboard",
        }

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    config = get_config()
    uvicorn.run(
        "app.main:app",
        host=config.server.host,
        port=config.server.port,
        reload=True,
    )