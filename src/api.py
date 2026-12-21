from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

from src.decoder import decoder_base62
from src.encoder import encoder_base62
from src.storage import URLStorage


class ShortenRequest(BaseModel):
    url: str


class ShortenResponse(BaseModel):
    code: str
    short_url: str


def create_app(db_path: str = "urls.db") -> FastAPI:
    app = FastAPI(title="URL Shortener API")
    storage = URLStorage(db_path=db_path)

    @app.post("/shorten", response_model=ShortenResponse, status_code=201)
    def shorten_url(payload: ShortenRequest, request: Request) -> ShortenResponse:
        try:
            url_id = storage.save_url(payload.url)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

        code = encoder_base62(url_id)
        base_url = str(request.base_url).rstrip("/")
        return ShortenResponse(code=code, short_url=f"{base_url}/{code}")

    @app.get("/{code}")
    def redirect_to_url(code: str) -> RedirectResponse:
        try:
            url_id = decoder_base62(code)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

        original_url = storage.get_url(url_id)
        if original_url is None:
            raise HTTPException(status_code=404, detail="URL não encontrada.")

        return RedirectResponse(url=original_url)

    return app


app = create_app()