def particiones_crecientes(xs: list[int]) -> list[list[int]]:
    """
    Recibir lista de enteros y la divide en una lista de sublistas,
    donde cada sublista sea una secuencia estrictamente creciente máxima.

    >>> [1, 2, 3, 1, 2, 0, 5]
    [[1, 2, 3], [1, 2], [0, 5]]
    """
    if xs == []:
        return []

    res = []
    elem = [xs[0]]
    i = 1

    while i < len(xs):
        if xs[i] > xs[i - 1]:
            elem.append(xs[i])
        else:
            res.append(elem)
            elem = [xs[i]]
        i += 1

    res.append(elem)
    return res

print(particiones_crecientes([1, 2, 3, 1, 2, 0, 5]))