#!/usr/bin/env bash
export PYTHONPATH=src
cd src
uvicorn aether.main:app --port 8001 --reload