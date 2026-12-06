import math
import statistics
import csv

# ==========================================
# LABORATORIO VIRTUAL DEL PENDULO SIMPLE
# ==========================================

# Lista global para almacenar las mediciones
# Cada medicion sera una tupla (L, T)

mediciones = []


# ==========================================
# 1. FUNCION PARA CALCULAR LA GRAVEDAD
# ==========================================

def calcular_g(L, T):
    g = (4 * math.pi**2 * L) / (T**2)
    return g


# ==========================================
# 2. VALIDAR ENTRADAS NUMERICAS
# ==========================================

def pedir_numero(mensaje):

    while True:
        try:
            numero = float(input(mensaje))

            if numero > 0:
                return numero
            else:
                print("Error: el valor debe ser positivo.")

        except ValueError:
            print("Error: debe ingresar un numero valido.")


# ==========================================
# 3. AGREGAR UNA MEDICION
# ==========================================

def agregar_medicion():

    print("\n--- AGREGAR MEDICION ---")

    L = pedir_numero("Ingrese la longitud L (m): ")
    T = pedir_numero("Ingrese el periodo T (s): ")

    # Guardar los datos como una tupla
    mediciones.append((L, T))

    print("Medicion agregada correctamente.")


# ==========================================
# 4. MOSTRAR TABLA DE DATOS
# ==========================================

def mostrar_tabla():

    print("\n--- TABLA DE MEDICIONES ---")

    if len(mediciones) == 0:
        print("No hay mediciones registradas.")
        return

    print("-" * 62)
    print(f"{'Numero':<10}{'Longitud (m)':<17}{'Periodo (s)':<17}{'g (m/s2)':<15}")
    print("-" * 62)

    for i, (L, T) in enumerate(mediciones, start=1):

        g = calcular_g(L, T)

        print(f"{i:<10}{L:<17.4f}{T:<17.4f}{g:<15.4f}")

    print("-" * 62)


# ==========================================
# 5. CALCULAR PROMEDIO E INCERTIDUMBRE
# ==========================================

def calcular_estadisticas():

    print("\n--- ESTADISTICAS DE GRAVEDAD ---")

    n = len(mediciones)

    if n < 2:
        print("Se necesitan al menos 2 mediciones.")
        return

    # Calcular la gravedad de cada medicion
    valores_g = []

    for L, T in mediciones:
        valores_g.append(calcular_g(L, T))

    # Calcular promedio
    promedio = statistics.mean(valores_g)

    # Desviacion estandar muestral
    desviacion = statistics.stdev(valores_g)

    # Incertidumbre estandar de la media
    incertidumbre = desviacion / math.sqrt(n)

    print(f"Numero de mediciones: {n}")
    print(f"Gravedad promedio: {promedio:.4f} m/s2")
    print(f"Desviacion estandar: {desviacion:.4f} m/s2")
    print(f"Incertidumbre estandar: {incertidumbre:.4f} m/s2")

    print(f"Resultado: g = {promedio:.4f} +/- {incertidumbre:.4f} m/s2")


# ==========================================
# 6. AJUSTE LINEAL T^2 CONTRA L
# ==========================================

def ajuste_lineal():

    print("\n--- AJUSTE LINEAL T^2 VS L ---")

    n = len(mediciones)

    if n < 2:
        print("Se necesitan al menos 2 mediciones.")
        return

    # Crear listas de longitudes y periodos al cuadrado
    valores_L = []
    valores_T2 = []

    for L, T in mediciones:
        valores_L.append(L)
        valores_T2.append(T**2)

    # Calcular las sumatorias necesarias
    suma_L = sum(valores_L)
    suma_T2 = sum(valores_T2)

    suma_L2 = sum(L**2 for L in valores_L)

    suma_LT2 = sum(
        L * T2 for L, T2 in zip(valores_L, valores_T2)
    )

    # Calcular pendiente
    denominador = n * suma_L2 - suma_L**2

    if abs(denominador) < 1e-12:
        print("No se puede realizar el ajuste.")
        print("Las longitudes no presentan variacion.")
        return

    m = (n * suma_LT2 - suma_L * suma_T2) / denominador

    # Calcular intercepto
    b = (suma_T2 - m * suma_L) / n

    # Calcular gravedad mediante la pendiente
    if abs(m) < 1e-12:
        print("La pendiente es practicamente cero.")
        print("No se puede estimar la gravedad.")
        print(f"Ecuacion ajustada: T^2 = {m:.6f}L + {b:.6f}")
        return

    g_ajuste = (4 * math.pi**2) / m

    print(f"Pendiente (m): {m:.6f}")
    print(f"Intercepto (b): {b:.6f}")

    print(f"Ecuacion ajustada: T^2 = {m:.6f}L + {b:.6f}")

    print(f"Gravedad por ajuste: {g_ajuste:.4f} m/s2")


# ==========================================
# 4. DETECTAR POSIBLES OUTLIERS
# ==========================================

def detectar_outliers():

    print("\n--- DETECCION DE OUTLIERS ---")

    n = len(mediciones)

    if n < 3:
        print("Se necesitan al menos 3 mediciones.")
        return

    # Calcular gravedad para cada medicion
    valores_g = []

    for L, T in mediciones:
        valores_g.append(calcular_g(L, T))

    # Calcular promedio y desviacion estandar
    promedio = statistics.mean(valores_g)
    desviacion = statistics.pstdev(valores_g)

    # Evitar division entre cero
    if desviacion == 0:
        print("No hay variacion entre los valores de gravedad.")
        print("No se detectaron outliers.")
        return

    encontrados = False

    print("\nPosibles mediciones atipicas:")
    print("-" * 65)

    for i, (L, T) in enumerate(mediciones, start=1):

        g = valores_g[i - 1]

        # Calcular puntuacion Z
        z = (g - promedio) / desviacion

        if abs(z) > 2:

            encontrados = True

            print(f"Medicion numero: {i}")
            print(f"Longitud: {L:.4f} m")
            print(f"Periodo: {T:.4f} s")
            print(f"Gravedad: {g:.4f} m/s2")
            print(f"Valor Z: {z:.4f}")
            print("-" * 65)

    if not encontrados:
        print("No se encontraron posibles outliers.")


# ==========================================
# 8. GUARDAR DATOS EN CSV
# ==========================================

def guardar_csv():

    print("\n--- GUARDAR DATOS ---")

    if len(mediciones) == 0:
        print("No hay mediciones para guardar.")
        return

    try:

        with open("datos_pendulo.csv", "w", newline="", encoding="utf-8") as archivo:

            escritor = csv.writer(archivo)

            # Escribir encabezados
            escritor.writerow(["L_m", "T_s"])

            # Escribir las mediciones
            for L, T in mediciones:
                escritor.writerow([L, T])

        print("Datos guardados correctamente en datos_pendulo.csv")

    except OSError as error:
        print(f"Error al guardar el archivo: {error}")


# ==========================================
# 9. CARGAR DATOS DESDE CSV
# ==========================================

def cargar_csv():

    global mediciones

    print("\n--- CARGAR DATOS ---")

    try:

        # Abrir archivo CSV
        with open("datos_pendulo.csv", "r", newline="", encoding="utf-8") as archivo:

            lector = csv.DictReader(archivo)

            # Comprobar encabezados
            if lector.fieldnames is None or not {"L_m", "T_s"}.issubset(lector.fieldnames):
                print("Error: el archivo no tiene los encabezados requeridos.")
                return

            nuevas_mediciones = []

            # Leer cada fila
            for numero, fila in enumerate(lector, start=2):

                try:
                    L = float(fila["L_m"])
                    T = float(fila["T_s"])

                except (ValueError, TypeError, KeyError):
                    print(f"Error: datos invalidos en la fila {numero}.")
                    return

                if not math.isfinite(L) or not math.isfinite(T) or L <= 0 or T <= 0:
                    print(f"Error: valores no positivos o no validos en la fila {numero}.")
                    return

                nuevas_mediciones.append((L, T))

            # Reemplazar los datos anteriores solamente si todo es valido
            mediciones = nuevas_mediciones

            print(f"Se cargaron {len(mediciones)} mediciones correctamente.")

    except FileNotFoundError:
        print("Error: no se encontro el archivo datos_pendulo.csv.")

    except (OSError, csv.Error) as error:
        print(f"Error al leer el archivo: {error}")


# ==========================================
# 10. MOSTRAR MENU PRINCIPAL
# ==========================================

def mostrar_menu():

    print("\n========================================")
    print("   LABORATORIO VIRTUAL DEL PENDULO")
    print("========================================")

    print("1. Agregar medicion")
    print("2. Mostrar tabla de datos")
    print("3. Calcular g promedio e incertidumbre")
    print("4. Ajuste lineal T^2 vs L")
    print("5. Detectar posibles outliers")
    print("6. Guardar datos en CSV")
    print("7. Cargar datos desde CSV")
    print("8. Salir")

    print("========================================")


# ==========================================
# 11. PROGRAMA PRINCIPAL
# ==========================================

def main():

    while True:

        mostrar_menu()

        opcion = input("Elige una opcion: ")

        if opcion == "1":
            agregar_medicion()

        elif opcion == "2":
            mostrar_tabla()

        elif opcion == "3":
            calcular_estadisticas()

        elif opcion == "4":
            ajuste_lineal()

        elif opcion == "5":
            detectar_outliers()

        elif opcion == "6":
            guardar_csv()

        elif opcion == "7":
            cargar_csv()

        elif opcion == "8":
            print("Gracias por utilizar el laboratorio virtual espero que te sirviera .")
            break

        else:
            print("Opcion invalida, pot favor intente nuevamente.")


# Ejecutar el programa

if __name__ == "__main__":
    main()
