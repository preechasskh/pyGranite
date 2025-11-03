"""FastAPI application for Granite-4.0 WebUI"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uvicorn
import json
import asyncio
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.config import settings
from backend.model_handler import model_handler
from backend.utils import logger, validate_generation_params, get_timestamp


# Pydantic models
class Message(BaseModel):
    role: str = Field(..., description="Role of the message sender (user/assistant/system)")
    content: str = Field(..., description="Content of the message")


class ChatRequest(BaseModel):
    messages: List[Message] = Field(..., description="List of chat messages")
    max_tokens: Optional[int] = Field(None, description="Maximum tokens to generate")
    temperature: Optional[float] = Field(None, description="Sampling temperature")
    top_p: Optional[float] = Field(None, description="Nucleus sampling parameter")
    top_k: Optional[int] = Field(None, description="Top-k sampling parameter")
    repetition_penalty: Optional[float] = Field(None, description="Repetition penalty")
    stream: bool = Field(False, description="Enable streaming response")


class ChatResponse(BaseModel):
    message: str
    timestamp: str
    model_info: Dict[str, Any]


# Initialize FastAPI app
app = FastAPI(
    title="Granite-4.0 WebUI",
    description="Web interface for IBM Granite-4.0-H-1B language model",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Startup event
@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    logger.info("Starting Granite-4.0 WebUI...")
    success = model_handler.load_model()
    if not success:
        logger.error("Failed to load model on startup")
    else:
        logger.info("Server ready!")


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down...")
    model_handler.unload_model()


# Routes
@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    """Serve the main UI"""
    index_path = Path(__file__).parent.parent / "frontend" / "index.html"
    if index_path.exists():
        return HTMLResponse(content=index_path.read_text(encoding='utf-8'), status_code=200)
    else:
        return HTMLResponse(
            content="<h1>Frontend not found</h1><p>Please ensure frontend files are in the correct location.</p>",
            status_code=404
        )


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model_handler.model is not None,
        "timestamp": get_timestamp()
    }


@app.get("/api/model/info")
async def get_model_info():
    """Get model information"""
    if not model_handler.model:
        raise HTTPException(status_code=503, detail="Model not loaded")

    return {
        "info": model_handler.get_info(),
        "timestamp": get_timestamp()
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat endpoint (non-streaming)"""
    if not model_handler.model:
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        # Convert Pydantic models to dicts
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]

        # Generate response
        response = model_handler.generate(
            messages=messages,
            max_new_tokens=request.max_tokens,
            temperature=request.temperature,
            top_p=request.top_p,
            top_k=request.top_k,
            repetition_penalty=request.repetition_penalty
        )

        return ChatResponse(
            message=response,
            timestamp=get_timestamp(),
            model_info=model_handler.get_info()
        )

    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/chat/stream")
async def chat_stream(request: ChatRequest):
    """Chat endpoint with streaming"""
    if not model_handler.model:
        raise HTTPException(status_code=503, detail="Model not loaded")

    async def generate():
        try:
            # Convert Pydantic models to dicts
            messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]

            # Simple streaming implementation using the generate method
            # Note: For true token-by-token streaming, you'd need to implement a custom generation loop
            response = model_handler.generate(
                messages=messages,
                max_new_tokens=request.max_tokens,
                temperature=request.temperature,
                top_p=request.top_p,
                top_k=request.top_k,
                repetition_penalty=request.repetition_penalty
            )

            # Simulate streaming by sending chunks
            chunk_size = 5  # Send 5 characters at a time
            for i in range(0, len(response), chunk_size):
                chunk = response[i:i + chunk_size]
                data = json.dumps({"chunk": chunk, "done": False})
                yield f"data: {data}\n\n"
                await asyncio.sleep(0.01)  # Small delay for smoother streaming

            # Send completion signal
            yield f"data: {json.dumps({'chunk': '', 'done': True})}\n\n"

        except Exception as e:
            logger.error(f"Error in streaming: {str(e)}")
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


@app.post("/api/model/reload")
async def reload_model():
    """Reload the model"""
    try:
        model_handler.unload_model()
        success = model_handler.load_model()

        if success:
            return {
                "status": "success",
                "message": "Model reloaded successfully",
                "timestamp": get_timestamp()
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to reload model")

    except Exception as e:
        logger.error(f"Error reloading model: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Mount static files
try:
    static_path = Path(__file__).parent.parent / "frontend"
    if static_path.exists():
        app.mount("/static", StaticFiles(directory=str(static_path)), name="static")
except Exception as e:
    logger.warning(f"Could not mount static files: {str(e)}")


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level="info"
    )
