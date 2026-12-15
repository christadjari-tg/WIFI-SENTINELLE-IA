# WIFI SENTINEL AI

Plateforme locale d'analyse et d'audit de sécurité Wi-Fi, avec CLI et API web.
Phase 1 : fondations du dépôt, FastAPI, PostgreSQL et interface terminal.

## Prérequis
- Linux (Kali, Ubuntu ou Debian)
- Python 3.11+
- Docker Engine et Docker Compose

## Installation rapide
```bash
cp .env.example .env
docker compose up -d db
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
sentinel doctor
sentinel serve
```
Ouvrir http://127.0.0.1:8000/docs

## Commandes
```bash
sentinel --help
sentinel version
sentinel doctor
sentinel serve
```

## API
- `GET /` : état du service
- `GET /health` : santé de l'application et de PostgreSQL
- `GET /api/v1/system/info` : informations système
- `GET /docs` : documentation OpenAPI

Le serveur écoute par défaut sur `127.0.0.1`. Ne pas l'exposer sur un réseau sans sécurisation.
Utiliser uniquement sur des systèmes et réseaux pour lesquels vous êtes autorisé.

## Tests
```bash
pytest
ruff check .
```

Licence prévue : GPL-3.0-or-later. Vérifier l'inclusion du texte intégral de la licence avant publication.
