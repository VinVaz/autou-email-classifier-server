import json
import importlib.resources as resources

def load_mock(mode: str):
    filename = f"mock_{mode}.json"
    with resources.files("app.tests.data").joinpath(filename).open("r", encoding="utf-8") as f:
        return json.load(f)
