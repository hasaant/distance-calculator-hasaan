from math import radians, sin, cos, sqrt, atan2
from typing import Tuple

def calculate_distance(coord1: Tuple[float, float], coord2: Tuple[float, float]) -> float:
    """
    This calculates the distance between two points on Earth
    It uses math to figure out the distance on a sphere (Earth is round!)
    Returns the distance in kilometers
    """
    
    lat1, lon1 = coord1  # First location's coordinates
    lat2, lon2 = coord2  # Second location's coordinates
    
    # Earth's radius in kilometers (Earth is about 6,371 km wide)
    R = 6371.0
    
    # Convert degrees to radians (math stuff)
    lat1_rad = radians(lat1)
    lat2_rad = radians(lat2)
    dlon = radians(lon2 - lon1)
    dlat = radians(lat2 - lat1)
    
    # Haversine formula (fancy math to calculate distance on a sphere)
    a = sin(dlat / 2)**2 + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    
    # Calculate the distance
    distance = R * c
    
    return distance