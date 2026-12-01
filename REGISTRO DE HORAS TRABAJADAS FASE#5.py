print("=============== BIENVENIDO ===============")
print(" INGENERIA DE SISTEMA ")
print("CODIGO FUENTE: AUTORIA PROPIA")
print("ESTUDIANTE: JOSE ALFREDO SANCHEZ ROYERO")
print("EJERCICIO #5: REGISTRO DE HORAS TRABAJADAS")
print("==========================================")


# Matriz con los recursos y las horas trabajadas

# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

matriz_horas = [

    ["Carlos", 8, 8, 9, 8, 9],

    ["María", 8, 7, 8, 8, 8],

    ["Andrés", 9, 9, 9, 9, 8],

    ["Laura", 6, 8, 7, 8, 7]

]

# Función para calcular el total de horas semanales

def calcular_horas(recurso):

    total = sum(recurso[1:6])

    return total

# Función para clasificar la jornada laboral

def clasificar_jornada(total):

    if total > 40:

        return "Sobretiempo"

    else:

        return "Horario estándar"

# Función principal para mostrar los resultados

def mostrar_resultados(matriz):

    print("\n==============================================")

    print("       REPORTE DE HORAS SEMANALES")

    print("==============================================")

    print(f"{'RECURSO':<15}{'TOTAL HORAS':<15}{'CLASIFICACIÓN'}")

    print("----------------------------------------------")

    for recurso in matriz:

        nombre = recurso[0]

        total = calcular_horas(recurso)

        jornada = clasificar_jornada(total)

        print(f"{nombre:<15}{total:<15}{jornada}")

    print("==============================================")

# Llamado a la función principal

mostrar_resultados(matriz_horas)