import httpx
import asyncio
from typing import Optional, Tuple
import logging

logger = logging.getLogger(__name__)

async def geocode_address(address: str, retries: int = 3) -> Optional[Tuple[float, float]]:
    url = "https://nominatim.openstreetmap.org/search"
    # Using a clear UA is required by Nominatim policy
    headers = {"User-Agent": "DistanceCalculator/1.0 (contact: you@example.com)"}
    params = {"q": address, "format": "json", "limit": 1}

    for attempt in range(retries):
        try:
            # Nominatim asks for at least 1s between requests
            await asyncio.sleep(1)
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get(url, params=params, headers=headers)
                resp.raise_for_status()
                data = resp.json()
                if data:
                    lat = float(data[0]["lat"])
                    lon = float(data[0]["lon"])
                    logger.info("Geocoded %s -> (%s, %s)", address, lat, lon)
                    return (lat, lon)
                return None
        except Exception as e:
            logger.warning("Geocoding attempt %d failed: %s", attempt + 1, e)
            if attempt < retries - 1:
                await asyncio.sleep(2)
    return None
