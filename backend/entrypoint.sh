#!/bin/sh
set -e
mkdir -p /srv/backend/logs /srv/backend/tmp
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 2
