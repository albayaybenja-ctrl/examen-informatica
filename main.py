from funciones import *

# ======================================
# DICCIONARIOS INICIALES
# ======================================

planes = {
    "F001": ["Plan Básico", "mensual", 1, False, False, "libre"],
    "F002": ["Plan Full", "mensual", 1, True, True, "libre"],
    "F003": ["Plan Estudiante", "trimestral", 3, False, True, "tarde"],
    "F004": ["Plan Senior", "trimestral", 3, True, False, "mañana"],
    "F005": ["Plan Anual Pro", "anual", 12, True, True, "libre"],
    "F006": ["Plan Nocturno", "mensual", 1, False, True, "noche"]
}

inscripciones = {
    "F001": [14990, 30],
    "F002": [22990, 10],
    "F003": [39990, 0],
    "F004": [35990, 6],
    "F005": [159990, 2],
    "F006": [18990, 15]
}

# ======================================
# MENÚ PRINCIPAL
# ======================================

while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("====================================")

    opcion = leer_opcion()

    # ======================================
    # OPCIÓN 1
    # ======================================

    if opcion == 1:

        tipo = input("Ingrese tipo de plan: ")

        cupos_tipo(tipo, planes, inscripciones)

    # ======================================
    # OPCIÓN 2
    # ======================================

    elif opcion == 2:

        while True:

            try:

                precio_min = int(input("Ingrese precio mínimo: "))
                precio_max = int(input("Ingrese precio máximo: "))

                if precio_min >= 0 and precio_max >= 0:

                    if precio_min <= precio_max:
                        break

                print("El rango ingresado no es válido.")

            except:

                print("Debe ingresar valores enteros")

        busqueda_precio(
            precio_min,
            precio_max,
            planes,
            inscripciones
        )

    # ======================================
    # OPCIÓN 3
    # ======================================

    elif opcion == 3:

        seguir = "s"

        while seguir == "s":

            codigo = input("Ingrese código del plan: ")

            while True:

                try:

                    nuevo_precio = int(input("Ingrese nuevo precio: "))

                    if validar_precio(nuevo_precio):
                        break
                    else:
                        print("El precio debe ser mayor que cero.")

                except:

                    print("Debe ingresar un número entero.")

            resultado = actualizar_precio(
                codigo,
                nuevo_precio,
                inscripciones
            )

            if resultado:
                print("Precio actualizado")
            else:
                print("El código no existe")

            seguir = input(
                "¿Desea actualizar otro precio (s/n)? "
            ).lower()

          # ======================================
    # OPCIÓN 4
    # ======================================

    elif opcion == 4:

        codigo = input("Ingrese código del plan: ")
        nombre = input("Ingrese nombre del plan: ")
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ").lower()

        # Duración
        try:
            duracion = int(input("Ingrese duración en meses: "))
        except:
            print("La duración debe ser un número entero.")
            continue

        # Piscina
        acceso = input("¿Incluye acceso a piscina? (s/n): ").lower()

        # Clases
        clases = input("¿Incluye clases grupales? (s/n): ").lower()

        horario = input("Ingrese horario: ")

        # Precio
        try:
            precio = int(input("Ingrese precio: "))
        except:
            print("El precio debe ser un número entero.")
            continue

        # Cupos
        try:
            cupos = int(input("Ingrese cupos disponibles: "))
        except:
            print("Los cupos deben ser un número entero.")
            continue

        # Validaciones

        if not validar_codigo(codigo, planes):
            print("Código inválido o ya existe.")

        elif not validar_nombre(nombre):
            print("Nombre inválido.")

        elif not validar_tipo(tipo):
            print("Tipo de plan inválido.")

        elif not validar_duracion(duracion):
            print("Duración inválida.")

        elif not validar_acceso_piscina(acceso):
            print("Debe ingresar solamente s o n para piscina.")

        elif not validar_incluye_clases(clases):
            print("Debe ingresar solamente s o n para clases.")

        elif not validar_horario(horario):
            print("Horario inválido.")

        elif not validar_precio(precio):
            print("Precio inválido.")

        elif not validar_cupos(cupos):
            print("Cantidad de cupos inválida.")

        else:

            acceso_piscina = convertir_piscina(acceso)
            incluye_clases = convertir_clases(clases)

            agregado = agregar_plan(
                codigo,
                nombre,
                tipo,
                duracion,
                acceso_piscina,
                incluye_clases,
                horario,
                precio,
                cupos,
                planes,
                inscripciones
            )

            if agregado:
                print("Plan agregado")
            else:
                print("El código ya existe")


    # ======================================
    # OPCIÓN 5
    # ======================================

    elif opcion == 5:

        codigo = input("Ingrese código del plan que desea eliminar: ")

        eliminado = eliminar_plan(
            codigo,
            planes,
            inscripciones
        )

        if eliminado:
            print("Plan eliminado")
        else:
            print("El código no existe")


    # ======================================
    # OPCIÓN 6
    # ======================================

    elif opcion == 6:

        print("Programa finalizado.")
        break
