import logging
from fastapi import HTTPException
from typing import Dict, Any

from app.services.ai_service import ai_service
from app.core.prompt_builder import PromptBuilder
from app.core.parser import parser
from app.services.maps_service import maps_service
from app.services.fare_service import fare_service
from app.core.decision_engine import decision_engine

logger = logging.getLogger(__name__)

class RecommendationEngine:
    @staticmethod
    def generate_recommendation(message: str) -> Dict[str, Any]:
        try:
            # 1. Send prompt to Grok and extract JSON
            prompt = PromptBuilder.ride_prompt(message)
            ai_response = ai_service.chat(prompt)
            extracted_data = parser.parse_json(ai_response)
            
            pickup_str = extracted_data.get("pickup")
            dest_str = extracted_data.get("destination")
            priority = extracted_data.get("priority", "cheap")
            
            if not pickup_str or not dest_str:
                raise HTTPException(status_code=400, detail="Could not clearly extract pickup and destination from message.")
                
            # 2. Call OpenRouteService
            pickup_coords = maps_service.geocode(pickup_str)
            dest_coords = maps_service.geocode(dest_str)
            route_details = maps_service.distance(pickup_coords, dest_coords)
            
            distance_km = route_details["distance_km"]
            duration_minutes = route_details["duration_minutes"]
            route_geometry = route_details.get("geometry", [])
            
            # 3. Fare Engine
            fares = fare_service.calculate_fares(distance_km, duration_minutes)
            
            # Simulate realistic ETAs for each provider
            rides = [
                {"provider": "Uber Go", "fare": fares["Uber"], "eta": f"{round(duration_minutes)} min"},
                {"provider": "Rapido Bike", "fare": fares["Rapido"], "eta": f"{round(duration_minutes + 2)} min"},
                {"provider": "Ola Mini", "fare": fares["Ola"], "eta": f"{round(duration_minutes - 1)} min"},
                {"provider": "inDrive", "fare": fares["inDrive"], "eta": f"{round(duration_minutes + 5)} min"}
            ]
            
            # 4. Decision Engine
            recommended, reason = decision_engine.get_recommendation(priority, rides, duration_minutes)
            
            return {
                "pickup": pickup_str,
                "destination": dest_str,
                "pickup_coords": pickup_coords,
                "dest_coords": dest_coords,
                "route_geometry": route_geometry,
                "distance": f"{distance_km} km",
                "duration": f"{round(duration_minutes)} min",
                "rides": rides,
                "recommended": recommended,
                "reason": reason
            }

        except HTTPException as e:
            raise e
        except Exception as e:
            logger.error(f"Failed to generate recommendation: {str(e)}")
            raise HTTPException(status_code=500, detail="Failed to generate recommendation.")

recommendation_engine = RecommendationEngine()
