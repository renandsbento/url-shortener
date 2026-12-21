import unittest
from src.decoder import decoder_base62
from src.encoder import encoder_base62


class TestDecoderBase62(unittest.TestCase):
    def test_decode_zero(self):
        self.assertEqual(decoder_base62("0"), 0)

    def test_decode_valores_conhecidos(self):
        self.assertEqual(decoder_base62("z"), 61)
        self.assertEqual(decoder_base62("10"), 62)
        self.assertEqual(decoder_base62("21"), 125)

    def test_round_trip_com_encoder(self):
        for numero in [0, 1, 61, 62, 100, 125, 99999]:
            codigo = encoder_base62(numero)
            self.assertEqual(decoder_base62(codigo), numero)

    def test_decode_string_vazia_gera_erro(self):
        with self.assertRaises(ValueError):
            decoder_base62("")

    def test_decode_caractere_invalido_gera_erro(self):
        with self.assertRaises(ValueError):
            decoder_base62("1@c")


if __name__ == "__main__":
    unittest.main()