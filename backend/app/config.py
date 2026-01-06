from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # API Configuration
    openai_api_key: Optional[str] = None
    gemini_api_key: Optional[str] = None
    ollama_api_url: Optional[str] = "http://localhost:11434"
    llm_model: str = "gemini-2.5-flash"  # or llama2 for Ollama
    llm_provider: str = "gemini"  # gemini, ollama, or openai
    
    # Server Configuration
    server_host: str = "0.0.0.0"
    server_port: int = 8000
    environment: str = "development"
    
    # File Upload Configuration
    max_file_size: int = 50000000  # 50MB
    upload_folder: str = "uploads"
    allowed_extensions: str = "pdf"
    
    # CORS Configuration
    frontend_url: str = "http://localhost:5173"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
