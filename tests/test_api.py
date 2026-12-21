import os
import tempfile
import unittest
from fastapi.testclient import TestClient

from src.api import create_app


class TestURLShortenerAPI(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_file = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.temp_file.close()
        app = create_app(db_path=self.temp_file.name)
        self.client = TestClient(app)

    def tearDown(self) -> None:
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_shorten_and_redirect(self) -> None:
        original_url = "https://www.reddit.com/r/Piracy/?solution=fa99b2ea8db45cc5fa99b2ea8db45cc5&js_challenge=1&jsc_token=2824be10929bdc604753c70a67a1c33144a18b8e5b5626730c9023837d2161b1&jsc_orig_r=&rdt=39074"
        response = self.client.post("/shorten", json={"url": original_url})

        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertIn("code", data)
        self.assertIn("short_url", data)

        redirect_response = self.client.get(
            f"/{data['code']}", follow_redirects=False
        )
        self.assertEqual(redirect_response.status_code, 307)
        self.assertEqual(redirect_response.headers["location"], original_url)

    def test_shorten_url_vazia_retorna_400(self) -> None:
        response = self.client.post("/shorten", json={"url": "   "})
        self.assertEqual(response.status_code, 400)

    def test_codigo_invalido_retorna_400(self) -> None:
        response = self.client.get("/1@c")
        self.assertEqual(response.status_code, 400)

    def test_codigo_inexistente_retorna_404(self) -> None:
        response = self.client.get("/zzz")
        self.assertEqual(response.status_code, 404)

    def test_home_retorna_html(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])
        self.assertIn("Encurtador de URLs", response.text)

    def test_list_urls_retorna_historico(self) -> None:
        self.client.post("/shorten", json={"url": "https://www.google.com"})
        self.client.post("/shorten", json={"url": "https://www.wikipedia.org"})

        response = self.client.get("/urls")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["original_url"], "https://www.wikipedia.org")
        self.assertEqual(data[1]["original_url"], "https://www.google.com")

    def test_delete_url_remove_do_historico(self) -> None:
        resp_post = self.client.post("/shorten", json={"url": "https://www.google.com"})
        code = resp_post.json()["code"]

        resp_del = self.client.delete(f"/urls/{code}")
        self.assertEqual(resp_del.status_code, 200)

        # Garante que não existe mais no redirecionamento nem na lista
        self.assertEqual(self.client.get(f"/{code}").status_code, 404)
        self.assertEqual(self.client.get("/urls").json(), [])

    def test_delete_url_inexistente_retorna_404(self) -> None:
        response = self.client.delete("/urls/zzz")
        self.assertEqual(response.status_code, 404)

if __name__ == "__main__":
    unittest.main()