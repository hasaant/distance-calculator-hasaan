# AGENTS.md

## Cursor Cloud specific instructions

### Product overview
This repo is a **Delivery Distance Calculator** with two services:
- **backend/** — FastAPI app (`app.main:app`). Geocodes two addresses via the public
  Nominatim (OpenStreetMap) API, computes the great-circle distance, and stores each query
  in a Postgres `query_history` table. Endpoints: `GET /health`, `POST /api/distance`, `GET /api/history`.
- **frontend/** — SvelteKit + Vite app; a single page that posts to the backend and shows the distance.

### Running the services (both must run for the app to work end to end)
- **Backend** (from `backend/`): run uvicorn on **port 8000** — the frontend hardcodes
  `http://localhost:8000` and CORS only allows `http://localhost:5173`, so the ports matter:
  `~/.venvs/distance-backend/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000`
- **Frontend** (from `frontend/`): `npm run dev` (serves on port 5173; see `frontend/package.json`).

### Python venv lives OUTSIDE the repo
The repo mistakenly committed two broken macOS virtualenvs (`backend/venv/` and `backend/.venv/`);
they do not run on Linux. Do **not** use or "fix" them. The working venv is created out of tree at
`~/.venvs/distance-backend` by the startup update script. Reference that path directly (as above).
Because `backend/.venv`, `backend/venv`, and various `__pycache__/*.pyc` files are tracked, running
the app dirties them — never `git add` those; only stage files you intentionally changed.

### Database
`backend/.env` already contains a `DATABASE_URL` pointing at a hosted Neon Postgres instance, and the
`query_history` table already exists there. No local database is needed; just ensure network egress.

### Known issue: Nominatim blocks the hardcoded User-Agent (geocoding 403)
`backend/app/services/geocoding.py` hardcodes `User-Agent: DistanceCalculator/1.0 (contact: you@example.com)`.
Nominatim rejects that placeholder address with **HTTP 403**, so `POST /api/distance` fails with
`"Could not geocode one or both addresses"`. The properly configured `settings.nominatim_ua`
(from `backend/.env`) is accepted. The one-line fix is to send `settings.nominatim_ua` as the
User-Agent instead of the hardcoded string. Until that is committed, geocoding will fail from any host.

### Tests / lint / build
- No automated tests exist (`pytest` collects 0) and no linter/formatter is configured.
- Frontend build check: `npm run build` in `frontend/` (uses `adapter-auto`; prints a harmless
  "Could not detect a supported production environment" note).
