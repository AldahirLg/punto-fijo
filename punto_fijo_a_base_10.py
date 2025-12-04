# ...existing code...
import math

def punto_fijo_base_10(bits: str, I: int, n: int) -> float:
    """
    bits : cadena de bits en punto fijo (longitud I + n).
    I : número de bits de la parte entera, INCLUYE el bit de signo.
    n : número de bits de la parte fraccionaria.
    """
    assert I >= 1, "I debe ser >= 1 (incluye bit de signo)"
    assert n >= 0, "n debe ser >= 0"

    total_bits = I + n
    if len(bits) != total_bits:
        raise ValueError(f"Longitud inválida: se esperaban {total_bits} bits, se recibieron {len(bits)}")
    if any(c not in '01' for c in bits):
        raise ValueError("La cadena debe contener solo '0' o '1'")

    bit_de_signo = bits[0]
    int_val = int(bits, 2)

    if bit_de_signo == '0':
        z = int_val
    else:
        z = int_val - (1 << total_bits)

    resultado = z / (2 ** n)
    return resultado

if __name__ == "__main__":
    print(punto_fijo_base_10('01010010', 5, 3))  # imprime 10.25
# ...existing code...