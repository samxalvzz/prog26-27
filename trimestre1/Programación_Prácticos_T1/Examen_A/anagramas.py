def son_anagramas(palabra1: str, palabra2: str) -> bool:
    """
    >>> son_anagramas("Roma", "Amor")
    True
    >>> son_anagramas("La frase", "Falsa re")
    True
    >>> son_anagramas("Python", "Java")
    False
    """
    palabra1 = sorted(list(''.join(palabra1.lower().split())))
    palabra2 = sorted(list(''.join(palabra2.lower().split())))
    return palabra1 == palabra2