"""Main FastAPI application"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import (
    get_swagger_ui_html,
    get_swagger_ui_oauth2_redirect_html,
    get_redoc_html,
)
from app.config import settings
from app.routes import paper
import os
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    os.makedirs(settings.upload_folder, exist_ok=True)
    print("PaperLens API started successfully")
    yield
    # Shutdown
    print("PaperLens API shutting down")


# Create FastAPI app with lifespan
app = FastAPI(
    title="PaperLens API",
    description="AI-Powered Research Paper Understanding System",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add trusted host middleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "*.vercel.app"]
)

# Include routers
app.include_router(paper.router)


# Custom Swagger UI endpoint (offline-friendly)
@app.get("/docs", include_in_schema=False)
async def get_docs():
    """Serve Swagger UI with offline assets"""
    return get_swagger_ui_html(
        title="PaperLens API - Swagger UI",
        openapi_url="/openapi.json",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@4/swagger-ui.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@4/swagger-ui.css",
        swagger_favicon_url="https://fastapi.tiangolo.com/img/favicon.png",
    )


@app.get("/redoc", include_in_schema=False)
async def get_redoc():
    """Serve ReDoc"""
    return get_redoc_html(
        title="PaperLens API - ReDoc",
        openapi_url="/openapi.json",
        redoc_js_url="https://cdn.jsdelivr.net/npm/redoc@next/bundles/redoc.standalone.js",
        redoc_favicon_url="https://fastapi.tiangolo.com/img/favicon.png",
    )


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "PaperLens API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/api/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "environment": settings.environment
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.server_host,
        port=settings.server_port,
        reload=(settings.environment == "development")
    )
