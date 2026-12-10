def mezclar_ordenadas(lst1: list[int], lst2: list[int]) -> list[int]:
    """
    Recibir dos listas ordenadas de números enteros de forma ascendente
    y devolver una única lista ordenada que contenga todos los elementos
    de ambas listas.

    >>> mezclar_ordenadas([1, 4, 5, 7], [2, 3, 6])
    [1, 2, 3, 4, 5, 6, 7]
    >>> mezclar_ordenadas([1, 4, 4], [2, 4, 8])
    [1, 2, 4, 4, 4, 8]
    >>> mezclar_ordenadas([], [2, 5])
    [2, 5]
    """
    if lst1 == []:
        return lst2[:]
    if lst2 == []:
        return lst1[:]
    if lst1[0] <= lst2[0]:
        return [lst1[0]] + mezclar_ordenadas(lst1[1:], lst2)
    return [lst2[0]] + mezclar_ordenadas(lst1, lst2[1:])