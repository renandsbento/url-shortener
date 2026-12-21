from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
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

    @app.get("/", response_class=HTMLResponse)
    def home() -> str:
        return """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Encurtador de URLs</title>
    <style>
        * { box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
            max-width: 820px;
            margin: 50px auto;
            padding: 0 20px;
            background: #f3f4f6;
            color: #1f2937;
        }
        .col-clicks { width: 85px; text-align: center; white-space: nowrap; font-weight: 600; color: #374151; }
        .card {
            background: #fff;
            padding: 28px;
            border-radius: 12px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.06);
            margin-bottom: 24px;
        }
        h1 { margin: 0 0 6px; font-size: 24px; color: #111827; }
        .subtitulo { margin: 0 0 18px; font-size: 14px; color: #6b7280; }
        h2 { margin: 0 0 16px; font-size: 18px; color: #111827; }
        .form-row { display: flex; gap: 10px; }
        input[type="url"] {
            flex: 1;
            padding: 12px 14px;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 14px;
            outline: none;
            transition: border-color 0.2s;
        }
        input[type="url"]:focus { border-color: #2563eb; }
        button.btn-primary {
            padding: 12px 22px;
            background: #2563eb;
            color: #fff;
            border: none;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            white-space: nowrap;
            transition: background 0.2s;
        }
        button.btn-primary:hover { background: #1d4ed8; }
        #resultado {
            margin-top: 16px;
            padding: 12px 16px;
            border-radius: 8px;
            display: none;
            font-size: 14px;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }
        .ok { background: #ecfdf5; color: #065f46; border: 1px solid #a7f3d0; }
        .erro { background: #fef2f2; color: #991b1b; border: 1px solid #fecaca; }
        table {
            width: 100%;
            border-collapse: collapse;
            table-layout: fixed;
            font-size: 14px;
        }
        th {
            text-align: left;
            padding: 10px 12px;
            border-bottom: 2px solid #e5e7eb;
            color: #4b5563;
            font-weight: 600;
            font-size: 13px;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }
        td {
            padding: 12px;
            border-bottom: 1px solid #f3f4f6;
            vertical-align: middle;
        }
        tbody tr:hover { background: #f9fafb; }
        tbody tr:last-child td { border-bottom: none; }
        .col-short { width: 220px; white-space: nowrap; }
        .col-action { width: 165px; text-align: right; white-space: nowrap; }
        .col-original {
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        a.short-link {
            color: #2563eb;
            font-weight: 600;
            text-decoration: none;
        }
        a.short-link:hover { text-decoration: underline; }
        a.orig-link {
            color: #4b5563;
            text-decoration: none;
        }
        a.orig-link:hover { color: #111827; text-decoration: underline; }
        button.btn-copy {
            padding: 6px 12px;
            background: #f3f4f6;
            color: #374151;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.15s;
        }
        button.btn-copy:hover { background: #e5e7eb; color: #111827; }
        button.btn-copy.copiado {
            background: #dcfce7;
            color: #166534;
            border-color: #86efac;
        }
        button.btn-delete {
            padding: 6px 12px;
            background: #fef2f2;
            color: #b91c1c;
            border: 1px solid #fecaca;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            margin-left: 6px;
            transition: all 0.15s;
        }
        button.btn-delete:hover { background: #fee2e2; color: #991b1b; }
        .vazio { color: #6b7280; font-size: 14px; margin: 0; }
        @media (max-width: 600px) {
            .form-row { flex-direction: column; }
            .col-short { width: auto; }
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>Encurtador de URLs</h1>
        <p class="subtitulo">Cole um link longo abaixo para gerar uma versão curta e fácil de compartilhar.</p>
        <form id="form">
            <div class="form-row">
                <input type="url" id="url" placeholder="https://exemplo.com/seu-link-muito-longo" required>
                <button type="submit" class="btn-primary">Encurtar Link</button>
            </div>
        </form>
        <div id="resultado"></div>
    </div>

    <div class="card">
        <h2>Histórico de links</h2>
        <div id="historico"><p class="vazio">Carregando...</p></div>
    </div>

    <script>
        function copiarLink(texto, botao) {
            navigator.clipboard.writeText(texto).then(() => {
                const textoOriginal = botao.textContent;
                botao.textContent = "Copiado!";
                botao.classList.add("copiado");
                setTimeout(() => {
                    botao.textContent = textoOriginal;
                    botao.classList.remove("copiado");
                }, 1500);
            });
        }

        async function excluirLink(code) {
            if (!confirm("Tem certeza que deseja excluir este link?")) return;
            const resp = await fetch(`/urls/${code}`, { method: "DELETE" });
            if (resp.ok) {
                carregarHistorico();
            } else {
                const data = await resp.json();
                alert(data.detail || "Erro ao excluir o link.");
            }
        }

        async function carregarHistorico() {
            const container = document.getElementById("historico");
            const resp = await fetch("/urls");
            const urls = await resp.json();

            if (!urls.length) {
                container.innerHTML = '<p class="vazio">Nenhum link encurtado ainda.</p>';
                return;
            }

            const linhas = urls.map(item => `
                <tr>
                    <td class="col-short">
                        <a class="short-link" href="${item.short_url}" target="_blank" onclick="setTimeout(carregarHistorico, 300)">${item.short_url}</a>
                    </td>
                    <td class="col-original" title="${item.original_url}">
                        <a class="orig-link" href="${item.original_url}" target="_blank">${item.original_url}</a>
                    </td>
                    <td class="col-clicks">${item.clicks}</td>
                    <td class="col-action">
                        <button type="button" class="btn-copy" onclick="copiarLink('${item.short_url}', this)">Copiar</button>
                        <button type="button" class="btn-delete" onclick="excluirLink('${item.code}')">Excluir</button>
                    </td>
                </tr>
            `).join("");

            container.innerHTML = `
                <table>
                    <thead>
                        <tr>
                            <th class="col-short">Link curto</th>
                            <th>URL original</th>
                            <th class="col-clicks">Cliques</th>
                            <th class="col-action"></th>
                        </tr>
                    </thead>
                    <tbody>${linhas}</tbody>
                </table>
            `;
        }

        document.getElementById("form").addEventListener("submit", async (e) => {
            e.preventDefault();
            const input = document.getElementById("url");
            const div = document.getElementById("resultado");
            div.style.display = "flex";

            const resp = await fetch("/shorten", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ url: input.value })
            });
            const data = await resp.json();

            if (resp.ok) {
                div.className = "ok";
                div.innerHTML = `
                    <span>Link curto: <a class="short-link" href="${data.short_url}" target="_blank">${data.short_url}</a></span>
                    <button type="button" class="btn-copy" onclick="copiarLink('${data.short_url}', this)">Copiar</button>
                `;
                input.value = "";
                carregarHistorico();
            } else {
                div.className = "erro";
                div.textContent = data.detail || "Erro ao encurtar a URL.";
            }
        });

        carregarHistorico();
    </script>
</body>
</html>"""

    @app.get("/urls")
    def list_urls(request: Request) -> list[dict]:
        base_url = str(request.base_url).rstrip("/")
        items = []
        for url_id, original_url, clicks in storage.list_urls():
            code = encoder_base62(url_id)
            items.append(
                {
                    "code": code,
                    "short_url": f"{base_url}/{code}",
                    "original_url": original_url,
                    "clicks": clicks,
                }
            )
        return items

    @app.delete("/urls/{code}")
    def delete_url(code: str) -> dict[str, str]:
        try:
            url_id = decoder_base62(code)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

        deleted = storage.delete_url(url_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="URL não encontrada.")

        return {"message": "URL excluída com sucesso."}

    @app.get("/{code}")
    def redirect_to_url(code: str) -> RedirectResponse:
        try:
            url_id = decoder_base62(code)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

        original_url = storage.get_url(url_id)
        if original_url is None:
            raise HTTPException(status_code=404, detail="URL não encontrada.")

        storage.increment_clicks(url_id)
        return RedirectResponse(url=original_url)

    return app


app = create_app()