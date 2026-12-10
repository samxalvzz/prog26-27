def rotar(lista: list, k: int) -> list:
    """
    Recibir una lista y un entero, y devolver una nueva lista, con los
    elementos desplazados k posiciones hacia la derecha, y si es negativo,
    se va para la izquierda.

    >>> rotar([1, 2, 3, 4, 5], 2)
    [4, 5, 1, 2, 3]
    >>> rotar([1, 2, 3, 4, 5], -1)
    [2, 3, 4, 5, 1]
    >>> rotar([], 3)
    []
    """
    if lista == []:
        return []
    res = lista[:]
    if k > 0:
        saca, mete = -1, 0
    else:
        saca, mete = 0, len(lista)
    i = 0
    while i < abs(k):
        e = res.pop(saca)
        res.insert(mete, e)
        i += 1
    return res