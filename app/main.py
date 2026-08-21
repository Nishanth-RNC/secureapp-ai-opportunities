from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.llm_client import LLMService
from app.middleware import RateLimitMiddleware


app = FastAPI(
    title="SecureApp LLM Integration",
    description="LLM-assisted authentication security analysis",
    version="1.0.0",
)


# Rate limiting middleware
app.add_middleware(
    RateLimitMiddleware,
    max_requests=10,
    window_seconds=60,
)


class LoginRequest(BaseModel):
    user_id: str
    login_time: str
    location: str
    ip_address: str
    device: str
    failed_attempts: int
    normal_pattern: str


@app.get("/")
async def root():
    return {
        "service": "SecureApp LLM Integration",
        "status": "running"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }


@app.post("/analyze-login")
async def analyze_login(request: LoginRequest):

    try:
        llm_service = LLMService()

        result = await llm_service.analyze_login_risk(
            request.model_dump()
        )

        return {
            "status": "success",
            "analysis": result,
            "final_security_decision": (
                "Must be determined by SecureApp policy engine"
            )
        }

    except RuntimeError as exc:

        raise HTTPException(
            status_code=503,
            detail=str(exc)
        )