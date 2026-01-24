from fastapi import APIRouter

from adapters.primary import PingController, DesignUIController
from di.container import DIContainer


def create_api_router(container: DIContainer) -> APIRouter:
    """Instantiate primary adapters and set routes for FastAPI"""
    ping_controller = PingController()
    design_ui_controller = DesignUIController(container.ui_generator)

    router = APIRouter()
    router.include_router(ping_controller.router, tags=["health"])
    router.include_router(design_ui_controller.router, tags=["design"])

    return router
