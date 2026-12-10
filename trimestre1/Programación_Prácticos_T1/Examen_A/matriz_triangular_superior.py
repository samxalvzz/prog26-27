def es_triangular_superior(matriz: list[list[int]]) -> bool:
    """
    >>> es_triangular_superior([[1, 2, 3], [0, 5, 6], [0, 0, 9]])
    True
    >>> es_triangular_superior([[1, 2, 3], [4, 5, 6], [0, 0, 9]])
    False
    >>> es_triangular_superior([[5]])
    True
    """
    i = 0
    while i < len(matriz):
        j = 0
        while j < len(matriz[i]):
            if i == j:
                break
            if matriz[i][j] != 0:
                return False
            j += 1
        i += 1
    return True