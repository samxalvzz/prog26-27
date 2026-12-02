def suma2(iterable, total: int) -> list[int]:
    """
    Busca dos números en la lista que sumen el total.

    >>> suma2([1, 2, 3], 5)
    [2, 3]
    >>> suma2([4, 10, 8], 12)
    [4, 8]
    >>> suma2([4, 10, 8], 24)
    []
    """
    numeros = list(iterable)
    i = 0

    while i < len(numeros):
        j = i + 1
        while j < len(numeros):
            if numeros[i] + numeros[j] == total:
                return[numeros[i], numeros[j]]
            j += 1
        i += 1
    return []

print(suma2([4, 10, 8], 12))