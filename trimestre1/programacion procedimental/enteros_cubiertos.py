def enteros_cubiertos(lista: list[tuple[int, int]]) -> int:
    vistos = []
    i = 0
    while i < len(lista):
        inferior, superior = lista[i]
        num = inferior
        while num <= superior:
            if num not in vistos:
                vistos.append(num)
            num += 1
        i += 1
    return len(vistos)

print(enteros_cubiertos([(80, 81), (1, 2), (9, 11)]))