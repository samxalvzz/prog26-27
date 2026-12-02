def cuadrado(n: int) -> list[list[int]]:
    matriz = []
    i = 0
    while i < n:
        fila = []
        j = 0
        while j < n:
            numero = j - i + 1
            if numero <= 0:
                numero += n
            fila.append(numero)
            j += 1
        matriz.append(fila)
        i += 1
    return matriz

print(cuadrado(3))