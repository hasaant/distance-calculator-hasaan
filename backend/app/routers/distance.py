
from fastapi import APIRouter, HTTPException, Request, Query
from pydantic import BaseModel, field_validator
from ..services.geocoding import geocode_address
from ..services.distance_calculator import calculate_distance
from ..database import connection as db
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

class AddressQuery(BaseModel):
    source: str
    destination: str

    @field_validator("source", "destination")
    @classmethod
    def not_empty(cls, v: str):
        if not v or not v.strip():
            raise ValueError("Must not be empty")
        return v.strip()

@router.post("/distance")
async def get_distance(payload: AddressQuery, request: Request):
    src = await geocode_address(payload.source)
    dst = await geocode_address(payload.destination)
    if not src or not dst:
        raise HTTPException(status_code=400, detail="Could not geocode one or both addresses")

    km = calculate_distance(src, dst)
    record = db.save_query({
        "source": payload.source,
        "destination": payload.destination,
        "source_lat": src[0], "source_lon": src[1],
        "dest_lat": dst[0], "dest_lon": dst[1],
        "distance_km": km
    })
    return {"distance_km": km, "route": [src, dst], "record": record}

@router.get("/history")
def get_query_history(limit: int = Query(20, ge=1, le=200), offset: int = Query(0, ge=0)):
    return {"items": db.get_history(limit=limit, offset=offset), "limit": limit, "offset": offset}

