import math

def punto_fijo(y, I, n):
    
    # Requerimientos 
    """
    y: número en base 10 negativo o positivo.
    I: número de bits de la parte entera, INCLUYE el bit de signo.
    n: número de bits de la parte fraccionaria.
    """
    # garantizar que I tenga al menos 1 bit para el signo
    assert I >= 1, "I debe ser >= 1 (incluye bit de signo)"
    assert n >= 0, "n debe ser >= 0"
    
    # 1.- Escalar
    z = math.floor(y * (2 ** n))
    print("Paso 1: z =", z)
    
    # 2.- Representación en binario con complemento a2
    total_bits = I + n

    # Comprobación de rango para complemento a 2
    min_z = -(1 << (total_bits - 1))
    max_z = (1 << (total_bits - 1)) - 1
    if not (min_z <= z <= max_z):
        raise OverflowError(f"z={z} no cabe en {total_bits} bits (rango {min_z}..{max_z})")
    
    if z >= 0:
        w = format(z, '0{}b'.format(total_bits))
    else:
        w = format((1 << total_bits) + z, '0{}b'.format(total_bits))
    print("Paso 2: w =", w)
    
    # 3.- Separar parte entera y fraccionaria
    
    int_bits = w[:I] if n > 0 else w
    frac_bits = w[-n:] if n > 0 else ''
    
    print("Paso 3: Parte entera =", int_bits)
    print("Paso 3: Parte fraccionaria =", frac_bits)
    
    return w

punto_fijo(10.4, 5, 4)