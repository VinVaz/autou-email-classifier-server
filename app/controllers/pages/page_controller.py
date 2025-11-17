from fastapi import APIRouter
from fastapi.requests import Request
from fastapi.responses import HTMLResponse

from app.views.main_view import main_page

router = APIRouter(
    prefix="",
    tags=["Pages"],
    default_response_class=HTMLResponse,
)

@router.get(
    "/",
    response_class=HTMLResponse,
    summary="Render the main page",
    description="Serves the main HTML page rendered from Jinja templates."
)
def get_main_page(req: Request) -> HTMLResponse:
    """
    Return the rendered main Jinja page.
    """
    return main_page(req)
