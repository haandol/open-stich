import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from adapters import create_design_ui_router, BedrockUIGenerator

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# DI: Create adapter and wire to router
ui_generator = BedrockUIGenerator()
app.include_router(create_design_ui_router(ui_generator))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
