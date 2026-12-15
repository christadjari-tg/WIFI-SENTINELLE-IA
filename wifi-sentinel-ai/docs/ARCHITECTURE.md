# Architecture

- CLI et dashboard utiliseront les mêmes services applicatifs.
- FastAPI fournit l'API et la documentation OpenAPI.
- Les modules système restent séparés de l'API HTTP.
- Les opérations privilégiées seront déléguées à un service minimal à liste blanche.
- L'IA proposera des actions structurées ; aucun shell arbitraire ne sera exécuté par le modèle.

Phase 1 : FastAPI, configuration, PostgreSQL, CLI, health checks.
Évolutions : Alembic, authentification locale, WebSockets, moteur Wi-Fi en lecture seule,
AI Router local/cloud et rapports.
