def es_consecutiva(secuencia) -> bool:
    nueva = tuple(secuencia)
    if len (nueva) <= 1:
        return True
    return nueva == tuple(range(nueva[0], nueva[0] + len(nueva)))

print(es_consecutiva([4, 5, 6, 7]))