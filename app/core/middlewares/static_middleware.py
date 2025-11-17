from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import importlib.resources as resources
from pathlib import Path


def add(app: FastAPI):
    static_path = Path(resources.files("app.static"))

    if not static_path.exists():
        raise RuntimeError(f"Static directory not found: {static_path}")

    app.mount("/static", StaticFiles(directory=static_path), name="static")
