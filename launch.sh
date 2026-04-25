#!/bin/bash
set -e
echo "🚀 G.E.M.I.N.I Launching..."
docker compose up -d postgres redis
sleep 5
docker compose up -d api celery-worker celery-beat dashboard
echo "✅ Online: API http://localhost:8000 | Dashboard http://localhost:8501"
