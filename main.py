"""
READ.AI - Main Application (Production Ready)
"""

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Criar aplicação FastAPI básica
app = FastAPI(
    title="READ.AI",
    description="Sistema de Transcrições de Reuniões",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Rota principal"""
    return {
        "message": "READ.AI - Sistema de Transcrições",
        "status": "✅ Funcionando",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "test": "/test"
        }
    }

@app.get("/health")
async def health_check():
    """Health check"""
    return {
        "status": "healthy",
        "service": "READ.AI",
        "version": "1.0.0",
        "environment": os.environ.get("RENDER", "local"),
        "port": os.environ.get("PORT", "8000")
    }

@app.get("/test")
async def test():
    """Endpoint de teste"""
    return {
        "message": "✅ Teste OK",
        "timestamp": "2025-09-16",
        "render_deployed": True,
        "environment_vars": {
            "PORT": os.environ.get("PORT", "Not set"),
            "RENDER": os.environ.get("RENDER", "Not set")
        }
    }

@app.post("/webhook/hubspot")
async def hubspot_webhook(payload: dict = None):
    """Webhook HubSpot básico"""
    return {
        "message": "Webhook recebido",
        "status": "success",
        "payload_received": payload is not None
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=False
    )