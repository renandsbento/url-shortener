
alfabeto = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

def encoder_base62(entrada_decimal):
    resultado_parcial = []

    if entrada_decimal < 0:
        raise ValueError("A entrada deve ser um número inteiro não negativo.")

    if entrada_decimal == 0:
        return alfabeto[0]
    
    while entrada_decimal > 0: #como entrada_decimal = quociente, quando quociente = 0 interrompe, old quociente = 999 e quociente != 0
        

        quociente = entrada_decimal // 62
        resto = entrada_decimal % 62
        base62parcial = alfabeto[resto]
        resultado_parcial.append(base62parcial)
        entrada_decimal = quociente 

        # print('quociente: ',quociente)
        # print('resto: ',resto)
        # print('base62parcial: ',base62parcial)
        # print('resultado_parcial: ',resultado_parcial)

    resultado_base62 = "".join(reversed(resultado_parcial))
    return resultado_base62




