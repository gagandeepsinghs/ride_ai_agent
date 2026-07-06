from pydantic import BaseModel
from typing import List

class RideRequest(BaseModel):
    message: str

class RideOption(BaseModel):
    provider: str
    fare: float
    eta: str

class RideRecommendationResponse(BaseModel):
    pickup: str
    destination: str
    distance: str
    duration: str
    rides: List[RideOption]
    recommended: str
    reason: str
