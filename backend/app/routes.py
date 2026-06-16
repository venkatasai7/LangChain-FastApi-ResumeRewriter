from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any
from app.services.jd_service import analyze_jd
from app.services.resume_service import generate_resume
# from app.services.pdf_service import generate_pdf



router = APIRouter()

class JDRequest(BaseModel):
    jd_text: str

class JDJsonReq(BaseModel):
    jd_json: Dict[str, Any]


@router.post("/analyze-jd")
def analyze_jd_route(req: JDRequest):
    jd_json = analyze_jd(req.jd_text)
    return jd_json



@router.post("/generate-resume")
def generate_resume_route(req: JDJsonReq):

    jd_json = req.jd_json
    resume_latex = generate_resume(jd_json)

    return {
        "jd": jd_json,
        "latex": resume_latex
    }