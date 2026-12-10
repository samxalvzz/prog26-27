def evaluar_posfija(expresion: str) -> int:
    """
    Recibir una cadena con una expresión matemática en notación polaca
    inversa, con números enteros y los operadores separados por espacios.

    >>> evaluar_posfija("3 4 + 2 *")
    14 # (3 + 4) * 2 = 14
    >>> evaluar_posfija("10 3 - 4 *")
    28 # (10 - 3) * 4 = 28
    >>> evaluar_posfija("5 1 2 + 4 * + 3 - ")
    14
    """
    pila = []
    exp = expresion.split()
    i = 0
    while i < len(exp):
        token = exp[i]
        if token in ('+', '-', '*'):
            op1, op2 = pila.pop(), pila.pop()

            match token:
                case '+':
                    res = op2 + op1
                case '-':
                    res = op2 - op1
                case '*':
                    res = op2 * op1
        else:
            res = int(token)
        pila.append(res)
        i += 1
    return pila[-1]
