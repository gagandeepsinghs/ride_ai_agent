from typing import List, Dict, Any, Tuple, Optional

class DecisionEngine:
    @staticmethod
    def get_recommendation(priority: str, rides: List[Dict[str, Any]], travel_duration: float) -> Tuple[Optional[str], str]:
        if not rides:
            return None, "No rides available."
            
        priority = priority.lower() if priority else "cheap"
            
        if priority == "cheap":
            best_ride = min(rides, key=lambda x: x["fare"])
            return best_ride["provider"], "Lowest fare with acceptable ETA."
            
        elif priority == "fast":
            # Extract numerical minute value for comparison
            def extract_minutes(eta_str):
                try:
                    return int(eta_str.split()[0])
                except Exception:
                    return 999
            
            best_ride = min(rides, key=lambda x: extract_minutes(x["eta"]))
            return best_ride["provider"], "Fastest arrival time."
            
        elif priority == "comfort":
            premium_rides = [r for r in rides if r["provider"] in ["Uber", "Ola"]]
            if premium_rides:
                best_ride = min(premium_rides, key=lambda x: x["fare"])
                return best_ride["provider"], "Recommended for best comfort among premium options."
            else:
                return rides[0]["provider"], "Recommended based on availability."
        
        # Default behavior (cheap)
        best_ride = min(rides, key=lambda x: x["fare"])
        return best_ride["provider"], "Lowest fare recommendation."

decision_engine = DecisionEngine()
