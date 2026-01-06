from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ports import UIGeneratorPort


class DesignUIRequest(BaseModel):
    prompt: str


class DesignUIResponse(BaseModel):
    html: str


def create_design_ui_router(ui_generator: UIGeneratorPort) -> APIRouter:
    router = APIRouter()

    @router.post("/api/design-ui", response_model=DesignUIResponse)
    async def design_ui(request: DesignUIRequest):
        if not request.prompt:
            raise HTTPException(status_code=400, detail="prompt is required")

        html = await ui_generator.generate(request.prompt)
        return DesignUIResponse(html=html)

    return router
