ALFABETO = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
BASE = len(ALFABETO)


def decoder_base62(codigo_base62: str) -> int:
    # Validação para evitar entrada vazia
    if not codigo_base62:
        raise ValueError("A entrada não pode ser uma string vazia.")

    total = 0
    for char in codigo_base62:
        if char not in ALFABETO:
            raise ValueError(f"Caractere inválido para Base62: '{char}'")
        total = (total * BASE) + ALFABETO.index(char)

    return total