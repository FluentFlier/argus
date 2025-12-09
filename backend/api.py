from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
# Fix imports to be relative now that they are in the same package
from .graph import app_graph
from .config import AD8_CATEGORIES

router = APIRouter()

class AnalysisRequest(BaseModel):
    project_topic: str
    input_text: Optional[str] = None

class AnalysisResponse(BaseModel):
    match_score: float
    ad8_evidence: List[Dict[str, Any]]
    scout_report: Dict[str, Any]
    features: Dict[str, Any]

@router.post("/analyze", response_model=AnalysisResponse)
async def run_analysis(request: AnalysisRequest):
    """
    Trigger the multi-agent workflow.
    """
    try:
        # Default text if none provided (e.g. relying solely on topic scout)
        text = request.input_text or f"Policy context for {request.project_topic}"
        
        initial_state = {
            "input_text": text,
            "project_topic": request.project_topic,
            "ad8_evidence": [],
            "scout_report": {},
            "features": {},
            "match_score": 0.0
        }
        
        result = app_graph.invoke(initial_state)
        
        return AnalysisResponse(
            match_score=result["match_score"],
            ad8_evidence=result.get("ad8_evidence", []),
            scout_report=result.get("scout_report", {}),
            features=result.get("features", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/config/ad8")
def get_ad8_definitions():
    return AD8_CATEGORIES
