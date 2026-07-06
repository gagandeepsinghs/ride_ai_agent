from typing import Dict

class FareService:
    @staticmethod
    def calculate_fares(distance_km: float, duration_minutes: float) -> Dict[str, float]:
        # Realistic pricing models: Base Fare + Per KM Charge + Per Minute Charge
        uber_fare = 50 + (12 * distance_km) + (1.5 * duration_minutes)
        ola_fare = 45 + (13 * distance_km) + (1.5 * duration_minutes)
        rapido_fare = 20 + (5 * distance_km) + (1.0 * duration_minutes)
        indrive_fare = 40 + (11 * distance_km) # inDrive is typically fixed distance-based negotiation
        
        # Intercity discount: rates drop slightly for very long trips (>100km)
        if distance_km > 100:
            uber_fare *= 0.85
            ola_fare *= 0.85
            indrive_fare *= 0.85
            # Bike rates aren't discounted for intercity as it's impractical
            
        return {
            "Uber": round(uber_fare),
            "Rapido": round(rapido_fare),
            "Ola": round(ola_fare),
            "inDrive": round(indrive_fare)
        }

fare_service = FareService()
