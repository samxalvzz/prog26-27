"""
2. Escribir tres funciones que impriman las siguientes salidas en función de la cantidad
de líneas que se desean (_ es un espacio en blanco):
"""

def cuadrado(n: int) -> None:
    """a) Imprime un cuadrado con el número de líneas indicado."""
    i = 0
    while i < n:
        print('*' * n)
        i += 1


def cuadrado_rec(n: int) -> None:
    """a) Versión recursiva de cuadrado."""
    if n == 0:
        return None
    def aux(filas: int) -> None:
        if filas == 0:
            return
        aux(filas - 1)
        print('*' * n)
    aux(n)


def diagonal(n: int) -> None:
    """b) Imprime una línea diagonal con el número de asteriscos indicado."""
    i = 1
    while i <= n:
        print(' ' * (i - 1), '*', sep='')
        i += 1


def diagonal_rec(n: int) -> None:
    """b) Versión recursiva de diagonal."""
    def aux(fila: int) -> None:
        if fila > n:
            return
        print(' ' * (fila - 1), '*', sep='')
        aux(fila + 1)
    aux(1)


def arbol(n: int) -> None:
    """c) Imprime un árbol con la altura indicada."""
    anchura = 2 * n - 1
    i = 1
    while i <= n:
        cant_ast = 2 * i - 1
        print(('*' * cant_ast).center(anchura))
        i += 1
    print('*'.center(anchura))


def intercalar(a: list, b: list) -> list:
    res = []
    n = min(len(a), len(b))
    i = 0
    while i < n:
        res.append(a[i])
        res.append(b[i])
        i += 1
    res += a[i:]
    res += b[i:]
    return res


def analizar_sec(lista: list[list[int]]) -> list[tuple[int, int, int]]:
    nueva = []
    l1 = ()
    l2 = ()

    l1 = l1 + (len(lista[0]),)
    l2 = l2 + (len(lista[1]),)

    l1 = l1 + (sum(lista[0]),)
    l2 = l2 + (sum(lista[1]),)

    l1 = l1 + (max(lista[0]),)
    l2 = l2 + (max(lista[1]),)

    nueva.append(l1)
    nueva.append(l2)
    return nueva