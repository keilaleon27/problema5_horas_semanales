recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 8, 8, 8],
    ["Marta", 6, 7, 8, 7, 6],
    ["Carlos", 8, 8, 9, 8, 9],
    ]


HORAS_LIMITE = 40


def calcular_total_y_clasificacion(recurso):
    total_horas = 0
    for horas_del_dia in recurso[1:]:
        total_horas = total_horas + horas_del_dia

    if total_horas > HORAS_LIMITE:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas,clasificacion
print("Recurso | Total semana1 | Clasificacion")
for recurso in recursos:
    total, clasificacion = calcular_total_y_clasificacion(recurso)
    print(recurso[0], "|", total, "|", clasificacion)
    
