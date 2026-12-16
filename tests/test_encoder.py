import unittest
from src.encoder import encoder_base62

class TestEncoderBase62(unittest.TestCase):
    def test_zero_deve_retornar_primeiro_caractere(self) -> None:
        self.assertEqual(encoder_base62(0),"0")

    def test_valores_conecidos(self) -> None:
        self.assertEqual(encoder_base62(1), "1")
        self.assertEqual(encoder_base62(61), "z")
        self.assertEqual(encoder_base62(62), "10")
        self.assertEqual(encoder_base62(1), "1")
        self.assertEqual(encoder_base62(125), "21")

    def test_numero_negativo_deve_lancar_erro(self) -> None:
        with self.assertRaises(ValueError):
            encoder_base62(-1)


if __name__ == "__main__":
    unittest.main()
        