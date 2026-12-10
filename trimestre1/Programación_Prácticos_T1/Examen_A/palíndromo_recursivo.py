def es_palindromo(lista: list) -> bool:
    """
    Comprueba si una lista es un palíndromo.

    >>> es_palindromo([1, 2, 3, 2, 1])
    True
    >>> es_palindromo(['a', 'b', 'b', 'a'])
    True
    >>> es_palindromo([1, 2, 3, 4])
    False
    >>> es_palindromo([])
    True
    """
    if lista == []:
        return True
    if lista[0] != lista[-1]:
        return False
    return es_palindromo(lista[1:-1])
