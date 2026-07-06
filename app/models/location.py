from pydantic import BaseModel


class LocationRequest(BaseModel):
    pickup: str
    destination: str