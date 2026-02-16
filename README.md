# FloatChat

FloatChat is a reference architecture for an oceanographic assistant that blends conversational interfaces with scientific ARGO float data. The repository is intentionally organized as a mono-repo so every layer—from ingestion pipelines to visualization UIs—can evolve together.

## Repository Layout

```
backend/   FastAPI application, services, NLP, RAG, ML, and scraper utilities
frontend/  React single-page application for chat, maps, and analytics
data/      Local working copies of ARGO netCDF files and metadata backups
docs/      High-level documentation and presentation assets
```

Each backend subpackage contains focused responsibilities (APIs, services, NLP, RAG, ML, scraper, storage, and utilities). The frontend uses React components for chat, dashboards, comparison views, and helper APIs for talking to the backend.

## Getting Started

1. **Backend**
   - Create a Python virtual environment.
   - Install dependencies with `pip install -r backend/requirements.txt`.
   - Duplicate `.env` into your local environment and update the secrets.
   - Run the API server via `uvicorn backend.main:app --reload`.

2. **Frontend**
   - `cd frontend`
   - Install dependencies with `npm install`.
   - Start the dev server using `npm run dev` (Vite) or `npm start` (CRA) depending on your chosen toolkit.

3. **Data**
   - Drop raw or processed ARGO files into the `data/` tree. Placeholder `.gitkeep` files keep the folders under version control; replace them with real datasets.

## Next Steps

- Hook FastAPI routers to real services or databases.
- Implement the scraper scheduler to keep metadata fresh.
- Replace placeholder ML logic with trained models stored under `backend/ml/trained_models`.
- Wire the frontend API helpers to the backend routes.

This project is scaffolded for rapid experimentation—customize freely to match your scientific workflow.
