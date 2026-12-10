def es_alternante(secuencia: list[int]) -> bool:
    """
    Recibir una lista de números enteros y devolver TRUE, si sus elementos
    alternan estrictamente su paridad o FALSE, en caso contrario. Pero si
    la lista esta vacía, devuelve TRUE

    >>> es_alternante([4, 5, 6, 7])
    True
    >>> es_alternante([4, 6, 7])
    False
    >>> es_alternante([10])
    True
    >>> es_alternante([])
    True
    """
    if len(secuencia) <= 1:
        return True
    i = 0
    while i < len(secuencia) - 1:
        if secuencia[i] % 2 == secuencia[i + 1] % 2:
            return False
        i += 1
    return True