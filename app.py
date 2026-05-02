# app.py
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from PIL import Image
import io
import base64
import traceback
from datetime import datetime

# Import your existing modules (same as before)
from gemini_handler import GeminiMedicalAnalyzer
from config import APP_NAME, APP_ICON, APP_DESCRIPTION, SUPPORTED_IMAGE_TYPES, GEMINI_API_KEY, GEMINI_MODEL

# -------------------- FASTAPI APP --------------------
app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version="1.0.0"
)

# CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- REQUEST MODELS --------------------
class TextAnalysisRequest(BaseModel):
    report_text: str
    analysis_type: Optional[str] = "auto"

class ImageAnalysisRequest(BaseModel):
    image_base64: str
    report_text: Optional[str] = None
    analysis_type: Optional[str] = "auto"

class BothAnalysisRequest(BaseModel):
    image_base64: str
    report_text: str
    analysis_type: Optional[str] = "auto"

# -------------------- RESPONSE MODELS --------------------
class AnalysisResponse(BaseModel):
    success: bool
    status: str
    accuracy: int
    urgency: str
    recommendations: Dict[str, Any]
    full_analysis: str
    error: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    api_configured: bool
    model: str

# -------------------- INITIALIZE ANALYZER --------------------
analyzer = None
if GEMINI_API_KEY:
    try:
        analyzer = GeminiMedicalAnalyzer(GEMINI_API_KEY)
    except Exception as e:
        print(f"❌ Analyzer Initialization Error: {str(e)}")

# -------------------- API ENDPOINTS --------------------
@app.get("/")
async def root():
    return {
        "message": f"{APP_ICON} {APP_NAME}",
        "description": APP_DESCRIPTION,
        "version": "1.0.0",
        "status": "Active",
        "model": GEMINI_MODEL,
        "endpoints": {
            "POST /analyze/text": "Analyze text medical report",
            "POST /analyze/image": "Analyze medical image",
            "POST /analyze/both": "Analyze both image and text (best accuracy)",
            "GET /health": "Health check"
        }
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        api_configured=analyzer is not None,
        model=GEMINI_MODEL
    )

@app.post("/analyze/text", response_model=AnalysisResponse)
async def analyze_text(request: TextAnalysisRequest):
    """Analyze text medical report"""
    try:
        if analyzer is None:
            raise HTTPException(status_code=503, detail="API not configured. Check GEMINI_API_KEY in .env")
        
        result = analyzer.analyze_with_accuracy(
            image=None,
            report_text=request.report_text,
            analysis_type=request.analysis_type
        )
        
        return AnalysisResponse(
            success=True,
            status=result['status'],
            accuracy=result['accuracy'],
            urgency=result['urgency'],
            recommendations=result['recommendations'],
            full_analysis=result['full_analysis'],
            error=None
        )
        
    except Exception as e:
        return AnalysisResponse(
            success=False,
            status="ERROR",
            accuracy=0,
            urgency="UNKNOWN",
            recommendations={},
            full_analysis="",
            error=str(e)
        )

@app.post("/analyze/image", response_model=AnalysisResponse)
async def analyze_image(
    file: UploadFile = File(...),
    report_text: Optional[str] = Form(None),
    analysis_type: Optional[str] = Form("auto")
):
    """Analyze medical image"""
    try:
        if analyzer is None:
            raise HTTPException(status_code=503, detail="API not configured. Check GEMINI_API_KEY in .env")
        
        # Read and validate image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        result = analyzer.analyze_with_accuracy(
            image=image,
            report_text=report_text,
            analysis_type=analysis_type
        )
        
        return AnalysisResponse(
            success=True,
            status=result['status'],
            accuracy=result['accuracy'],
            urgency=result['urgency'],
            recommendations=result['recommendations'],
            full_analysis=result['full_analysis'],
            error=None
        )
        
    except Exception as e:
        return AnalysisResponse(
            success=False,
            status="ERROR",
            accuracy=0,
            urgency="UNKNOWN",
            recommendations={},
            full_analysis="",
            error=str(e)
        )

@app.post("/analyze/both", response_model=AnalysisResponse)
async def analyze_both(
    file: UploadFile = File(...),
    report_text: str = Form(...),
    analysis_type: Optional[str] = Form("auto")
):
    """Analyze both image and text (best accuracy)"""
    try:
        if analyzer is None:
            raise HTTPException(status_code=503, detail="API not configured. Check GEMINI_API_KEY in .env")
        
        # Read and validate image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        result = analyzer.analyze_with_accuracy(
            image=image,
            report_text=report_text,
            analysis_type=analysis_type
        )
        
        return AnalysisResponse(
            success=True,
            status=result['status'],
            accuracy=result['accuracy'],
            urgency=result['urgency'],
            recommendations=result['recommendations'],
            full_analysis=result['full_analysis'],
            error=None
        )
        
    except Exception as e:
        return AnalysisResponse(
            success=False,
            status="ERROR",
            accuracy=0,
            urgency="UNKNOWN",
            recommendations={},
            full_analysis="",
            error=str(e)
        )

# -------------------- RUN --------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)