from pydantic import BaseModel


class DesignUIRequest(BaseModel):
    prompt: str


class DesignUIResponse(BaseModel):
    html: str
