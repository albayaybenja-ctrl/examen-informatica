# FUNCIONES DEL SISTEMA FITPASS

# Leer opción del menú

def leer_opcion():

    while True:

        try:

            opcion = int(input("Ingrese opción: "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")

        except:
            print("Debe seleccionar una opción válida")


def cupos_tipo(tipo, planes, inscripciones):

    total = 0

    for codigo in planes:

        datos = planes[codigo]

        tipo_plan = datos[1]

        if tipo_plan.lower() == tipo.lower():

            cupos = inscripciones[codigo][1]

            total = total + cupos

    print("El total de cupos disponibles es:", total)


def busqueda_precio(p_min, p_max, planes, inscripciones):

    lista = []

    for codigo in inscripciones:

        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]

        if precio >= p_min and precio <= p_max:

            if cupos > 0:

                nombre = planes[codigo][0]

                texto = nombre + "--" + codigo

                lista.append(texto)

    lista.sort()

    if len(lista) == 0:

        print("No hay planes en ese rango de precios.")

    else:

        print("Los planes encontrados son:")

        print(lista)


def buscar_codigo(codigo, inscripciones):

    codigo = codigo.upper()

    for cod in inscripciones:

        if cod.upper() == codigo:

            return True

    return False


def actualizar_precio(codigo, nuevo_precio, inscripciones):

    existe = buscar_codigo(codigo, inscripciones)

    if existe:

        for cod in inscripciones:

            if cod.upper() == codigo.upper():

                inscripciones[cod][0] = nuevo_precio

                return True

    return False

def validar_codigo(codigo, planes):

    if codigo.strip() == "":
        return False

    for cod in planes:

        if cod.upper() == codigo.upper():
            return False

    return True

def validar_nombre(nombre):

    if nombre.strip() == "":
        return False

    return True


def validar_tipo(tipo):

    tipo = tipo.lower()

    if tipo == "mensual":
        return True

    elif tipo == "trimestral":
        return True

    elif tipo == "anual":
        return True

    else:
        return False

def validar_duracion(duracion):

    if duracion > 0:
        return True

    return False

def validar_acceso_piscina(valor):

    valor = valor.lower()

    if valor == "s":
        return True

    elif valor == "n":
        return True

    else:
        return False

def validar_incluye_clases(valor):

    valor = valor.lower()

    if valor == "s":
        return True

    elif valor == "n":
        return True

    else:
        return False

def validar_horario(horario):

    if horario.strip() == "":
        return False

    return True


def validar_precio(precio):

    if precio > 0:
        return True

    return False

def validar_cupos(cupos):

    if cupos >= 0:
        return True

    return False

def convertir_piscina(valor):

    if valor.lower() == "s":
        return True
    else:
        return False


def convertir_clases(valor):

    if valor.lower() == "s":
        return True
    else:
        return False


def agregar_plan(codigo, nombre, tipo, duracion,
                 acceso_piscina, incluye_clases,
                 horario, precio, cupos,
                 planes, inscripciones):

    # Verificar que el código no exista
    if buscar_codigo(codigo, inscripciones):
        return False

    codigo = codigo.upper()

    planes[codigo] = [
        nombre,
        tipo,
        duracion,
        acceso_piscina,
        incluye_clases,
        horario
    ]

    inscripciones[codigo] = [
        precio,
        cupos
    ]

    return True

def eliminar_plan(codigo, planes, inscripciones):

    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):

        for cod in list(inscripciones.keys()):

            if cod.upper() == codigo:

                del planes[cod]
                del inscripciones[cod]

                return True

    return False

# MOSTRAR PLANES (Opcional para probar)


def mostrar_planes(planes, inscripciones):

    print("\n------ PLANES REGISTRADOS ------")

    for codigo in planes:

        datos = planes[codigo]
        datos2 = inscripciones[codigo]

        print("------------------------------")
        print("Código:", codigo)
        print("Nombre:", datos[0])
        print("Tipo:", datos[1])
        print("Duración:", datos[2], "mes(es)")
        print("Piscina:", datos[3])
        print("Clases:", datos[4])
        print("Horario:", datos[5])
        print("Precio:", datos2[0])
        print("Cupos:", datos2[1])

    print("------------------------------")
