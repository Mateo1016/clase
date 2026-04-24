estudiantes = [
    {"nombre": "Juan", "nota": [3.0 ,4.0, 3.0]},
    {"nombre": "María", "nota":[5.0 ,4.0, 4.8] },
    {"nombre": "Pedro", "nota": [3.5 , 3.5, 4.8]}
]

print("Lista de estudiantes y sus notas:")
print(f"total de estudiantes: {len(estudiantes)}")

def calcular_promedio(lista_notas):
    """Calcula el promedio de una lista de notas."""
    if len(lista_notas) == 0:
        return 0
    suma = 0
    for i in lista_notas:
        suma += i
    return suma / len(lista_notas)

print("Prueba Promedio Juan", calcular_promedio(estudiantes[0]["nota"]))
