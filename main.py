from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models.request import AnalyzeRequest
from models.response import AnalyzeResponse
from services import vertex_service
from services import parser

app = FastAPI(title="Nihongo Breakdown API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest):
    """
    Analyze a Japanese sentence and return structured linguistic breakdown.
    
    Args:
        req: AnalyzeRequest containing the Japanese sentence
        
    Returns:
        AnalyzeResponse with translation, words, grammar, kanji, and politeness
    """
    # Validate input
    if not req.sentence or not req.sentence.strip():
        raise HTTPException(status_code=400, detail="Sentence cannot be empty")
    
    # Limit sentence length to prevent abuse
    if len(req.sentence) > 500:
        raise HTTPException(status_code=400, detail="Sentence is too long (max 500 characters)")
    
    try:
        # Call Vertex AI service
        vertex_response = vertex_service.analyze(req.sentence.strip())
        
        # Normalize response
        normalized = parser.normalize_response(vertex_response)
        
        # Convert to response model
        return AnalyzeResponse(**normalized)
        
    except ValueError as e:
        # Configuration errors
        raise HTTPException(status_code=500, detail=f"Configuration error: {str(e)}")
    except Exception as e:
        # Generic errors - return format matching spec
        from fastapi.responses import JSONResponse
        return JSONResponse(
            status_code=500,
            content={"error": "Invalid request or analysis failed."}
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)

