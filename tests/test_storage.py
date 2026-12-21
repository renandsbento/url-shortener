import os
import tempfile
import unittest
from src.storage import URLStorage


class TestURLStorage(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_file = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.temp_file.close()
        self.storage = URLStorage(self.temp_file.name)

    def tearDown(self) -> None:
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_save_and_get_url(self) -> None:
        url = "https://www.reddit.com/r/Piracy/?solution=fa99b2ea8db45cc5fa99b2ea8db45cc5&js_challenge=1&jsc_token=2824be10929bdc604753c70a67a1c33144a18b8e5b5626730c9023837d2161b1&jsc_orig_r=&rdt=39074"
        url_id = self.storage.save_url(url)

        self.assertIsInstance(url_id, int)
        self.assertEqual(self.storage.get_url(url_id), url)

    def test_get_url_inexistente_retorna_none(self) -> None:
        self.assertIsNone(self.storage.get_url(999))

    def test_save_url_vazia_gera_erro(self) -> None:
        with self.assertRaises(ValueError):
            self.storage.save_url("   ")


if __name__ == "__main__":
    unittest.main()