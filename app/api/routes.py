from fastapi import APIRouter
from app.models.request_models import CodeRequest
from app.services.analysis_service import AnalysisService
from app.services.cache_service import SimpleCache

router = APIRouter()
service = AnalysisService()
cache = SimpleCache()

@router.post("/explain")
async def explain(req: CodeRequest):
    if cached := cache.get(req.code):
        return {"cached": True, "result": cached}

    result = await service.explain_code(req.code)
    cache.set(req.code, result)
    return {"cached": False, "result": result}

@router.post("/refactor")
async def refactor(req: CodeRequest):
    result = await service.refactor_code(req.code)
    return {"result": result}
