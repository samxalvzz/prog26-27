def ahorcado(intento: str) -> None:
    """Juega un turno del juego del ahorcado.
    
    >>> ahorcado('MANZANA')
    _N___MA___A
    >>> ahorcado('MATEMATICAS')
    i____MATICA
    >>> ahorcado('INFORMATICA')
    ¡Enhorabuena!
    
    """
    solucion = "INFORMATICA"
    if intento == solucion:
        print("¡Enhorabuena!")
    else:
        res = ""
        i = 0
        while i < len(solucion):
            if solucion[i] in intento:
                res += solucion[i]
            else:
                res += "_"
            i += 1
        print(res)