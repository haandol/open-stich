from fastapi import APIRouter, HTTPException

from ports import UIGeneratorPort
from ports.dto.design_ui import DesignUIRequest, DesignUIResponse


class DesignUIController:
    def __init__(self, ui_generator: UIGeneratorPort):
        self.ui_generator = ui_generator
        self.router = APIRouter()
        self.router.add_api_route("/api/design-ui", self.design_ui, methods=["POST"])

    async def design_ui(self, request: DesignUIRequest) -> DesignUIResponse:
        if not request.prompt:
            raise HTTPException(status_code=400, detail="prompt is required")
        html = await self.ui_generator.generate(request.prompt)
        return DesignUIResponse(html=html)
