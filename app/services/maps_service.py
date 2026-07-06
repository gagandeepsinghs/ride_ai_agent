import requests
from fastapi import HTTPException

from app.config import settings

from app.utils.constants import (
    ORS_GEOCODE_URL,
    ORS_DIRECTIONS_URL
)


class MapsService:

    def geocode(self, address: str):
        headers = {
            "Authorization": settings.ORS_API_KEY
        }
        params = {
            "text": address
        }
        
        response = requests.get(
            ORS_GEOCODE_URL,
            headers=headers,
            params=params
        )

        if response.status_code in (401, 403):
            raise HTTPException(status_code=401, detail="Invalid API key")
            
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Geocoding request failed")

        data = response.json()

        if "features" not in data or len(data["features"]) == 0:
            raise HTTPException(status_code=400, detail="Address not found")

        coordinates = data["features"][0]["geometry"]["coordinates"]

        return {
            "lat": coordinates[1],
            "lng": coordinates[0]
        }

    def distance(self, origin_coords: dict, dest_coords: dict):
        if not origin_coords or not dest_coords:
            raise HTTPException(status_code=400, detail="Route unavailable")
            
        headers = {
            "Authorization": settings.ORS_API_KEY
        }
        params = {
            "start": f"{origin_coords['lng']},{origin_coords['lat']}",
            "end": f"{dest_coords['lng']},{dest_coords['lat']}"
        }

        response = requests.get(
            ORS_DIRECTIONS_URL,
            headers=headers,
            params=params
        )

        if response.status_code in (401, 403):
            raise HTTPException(status_code=401, detail="Invalid API key")
            
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Route unavailable")

        data = response.json()

        if "features" not in data or len(data["features"]) == 0:
            raise HTTPException(status_code=400, detail="Route unavailable")

        properties = data["features"][0].get("properties", {})
        summary = properties.get("summary", {})
        
        if "distance" not in summary or "duration" not in summary:
            raise HTTPException(status_code=400, detail="Route unavailable")

        return {
            "distance_km": round(summary["distance"] / 1000, 2),
            "duration_minutes": round(summary["duration"] / 60, 2),
            "geometry": data["features"][0].get("geometry", {}).get("coordinates", [])
        }


maps_service = MapsService()