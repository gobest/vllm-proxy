import logging
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_config
from app.routes import v1
from app.services.proxy import get_proxy


def setup_logging():
    config = get_config()
    log_level = getattr(logging, config.logging.level.upper(), logging.INFO)
    
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    config = get_config()
    logging.info(f"Starting vLLM Proxy on {config.server.host}:{config.server.port}")
    logging.info(f"Registered models: {list(config.models.keys())}")
    
    yield
    
    proxy = get_proxy()
    await proxy.close()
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
    
    @app.get("/health")
    async def health():
        return {"status": "ok"}
    
    @app.get("/")
    async def root():
        return {
            "name": "vLLM Proxy",
            "version": "1.0.0",
            "docs": "/docs",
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