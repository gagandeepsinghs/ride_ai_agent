from fastapi import APIRouter

from app.models.location import LocationRequest

from app.services.maps_service import maps_service

router = APIRouter(

    prefix="/location",

    tags=["Location"]

)


@router.post("/")
async def location(request: LocationRequest):

    pickup = maps_service.geocode(request.pickup)

    destination = maps_service.geocode(request.destination)

    distance = maps_service.distance(
        pickup,
        destination
    )

    return {

        "pickup": pickup,

        "destination": destination,

        "route": distance

    }