
import psycopg2
import psycopg2.extras
from typing import Any, Dict, List
from app.config import settings

def _get_conn():
    return psycopg2.connect(
        settings.database_url,
        cursor_factory=psycopg2.extras.RealDictCursor
    )

def save_query(row: Dict[str, Any]) -> Dict[str, Any]:
    sql = """
    INSERT INTO query_history
      (source, destination, source_lat, source_lon, dest_lat, dest_lon, distance_km)
    VALUES
      (%(source)s, %(destination)s, %(source_lat)s, %(source_lon)s, %(dest_lat)s, %(dest_lon)s, %(distance_km)s)
    RETURNING *;
    """
    with _get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql, row)
        return dict(cur.fetchone())

def get_history(limit: int = 20, offset: int = 0) -> List[Dict[str, Any]]:
    sql = """
    SELECT id, source, destination, source_lat, source_lon, dest_lat, dest_lon, distance_km, created_at
    FROM query_history
    ORDER BY created_at DESC
    LIMIT %s OFFSET %s;
    """
    with _get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql, (limit, offset))
        return [dict(r) for r in cur.fetchall()]

