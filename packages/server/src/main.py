import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from adapters.primary import create_api_router
from di import DIContainer

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

container = DIContainer()
app.include_router(create_api_router(container))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
