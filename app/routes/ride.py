from fastapi import APIRouter, HTTPException
import logging
from app.models.ride import RideRequest, RideRecommendationResponse
from app.core.recommendation_engine import recommendation_engine

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/ride",
    tags=["Ride"]
)

@router.post("/recommend", response_model=RideRecommendationResponse)
async def recommend_ride(request: RideRequest) -> RideRecommendationResponse:
    try:
        recommendation = recommendation_engine.generate_recommendation(request.message)
        return RideRecommendationResponse(**recommendation)
    except HTTPException as e:
        raise e
    except Exception as e:
        logger.error(f"Error generating recommendation: {str(e)}")
        raise HTTPException(status_code=500, detail="An internal error occurred while processing the request.")
