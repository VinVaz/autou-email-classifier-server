import importlib.resources as resources
from fastapi.templating import Jinja2Templates
from pathlib import Path

templates_dir = Path(resources.files("app") / "templates")

templates = Jinja2Templates(directory=str(templates_dir))
