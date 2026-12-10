def clasificar_notas(estudiantes: list[tuple[str, float]]) -> list[tuple[str, list[str]]]:
    """
    Clasificar las notas de los alumnos.
    
    >>> clasificar_notas([("Ana", 9.5), ("Luis", 4.8), ("Marta", 9.2), ("Pedro", 4.0)])
    [('Susp', ['Luis', 'Pedro']), ('Aprob', []), ('Sob', ['Ana', 'Marta'])]
    """
    susp, aprob, sob = [], [], []
    i = 0
    while i < len(estudiantes):
        nombre, nota = estudiantes[i]
        if nota < 5.0:
            susp.append(nombre)
        elif nota < 9.0:
            aprob.append(nombre)
        else:
            sob.append(nombre)
        i += 1
    return [('Susp', susp), ('Aprob', aprob), ('Sob', sob)]