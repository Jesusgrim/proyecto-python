# -*- coding: utf-8 -*-
"""
UNAD - Fundamentos de Programación
Fase 5 - Evaluación Final POA - Problema 5
Sistema de Control de Tiempos y Jornadas Laborales (Versión Interactiva)
"""

# =====================================================================
# MÓDULOS / FUNCIONES OBLIGATORIAS Y COMPLEMENTARIAS
# =====================================================================

def validar_horas(horas):
    """
    Función complementaria: Valida que las horas registradas 
    sean correctas, numéricas y estén en un rango realista (0 a 24 horas).
    """
    for hora in horas:
        if not isinstance(hora, (int, float)):
            return False, "Error: Hay valores no numericos."
        if hora < 0 or hora > 24:
            return False, "Error: Horas deben estar entre 0 y 24."
    return True, "OK"


def calcular_suma_semanal(horas_recurso):
    """
    Función obligatoria: Calcula la suma total de horas semanales de un recurso.
    """
    try:
        return sum(horas_recurso)
    except TypeError:
        return 0


def clasificar_jornada(total_horas, umbral=40):
    """
    Función obligatoria: Clasifica la jornada laboral según la lógica de negocio.
    """
    if total_horas > umbral:
        return "Sobretiempo"
    else:
        return "Horario Estandar"


def generar_reporte_consola(matriz):
    """
    Función de interfaz: Coordina el procesamiento de la matriz,
    invoca los módulos de cálculo y validación, y da formato al reporte.
    """
    print("\n" + "="*70)
    print("           SISTEMA DE CONTROL DE TIEMPOS - REPORTE SEMANAL          ")
    print("="*70)
    print("RECURSO (Empleado)     | HORAS TOT. | ESTADO JORNADA")
    print("-"*70)

    hubo_error = False
    for fila in matriz:
        nombre_recurso = fila[0]
        horas_dias = fila[1:]

        es_valido, mensaje = validar_horas(horas_dias)
        if not es_valido:
            print(f"{nombre_recurso:<22} | --         | [Fila Omitida] -> {mensaje}")
            hubo_error = True
            continue

        total_horas = calcular_suma_semanal(horas_dias)
        estado = clasificar_jornada(total_horas)
        print(f"{nombre_recurso:<22} | {total_horas:^10} | {estado:<18}")

    print("="*70)
    if hubo_error:
        print(" Nota: Algunos registros invalidos se omitieron para proteger el sistema.")
        print("="*70)


# =====================================================================
# MODULO ADICIONAL: INGRESO MANUAL DE DATOS (EJEMPLO SEMANA REAL)
# =====================================================================
def registrar_semana_manual():
    """
    Permite al usuario ingresar los datos de los 4 recursos para una 
    semana de trabajo, solicitando las horas día por día.
    """
    print("\n" + "-"*50)
    print("       REGISTRO DE HORAS TRABAJADAS EN LA SEMANA")
    print("-"*50)
    
    nueva_matriz = []
    dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
    
    for i in range(1, 5): # Bucle para registrar 4 recursos de forma estricta
        print(f"\n-> Configurando Recurso #{i}:")
        nombre = input(f"   Ingrese el nombre del empleado: ")
        
        horas_empleado = [nombre]
        for dia in dias:
            while True:
                try:
                    horas = float(input(f"   Horas del dia {dia}: "))
                    # Validamos la entrada inmediatamente usando nuestra función
                    es_valido, mensaje = validar_horas([horas])
                    if es_valido:
                        horas_empleado.append(horas)
                        break
                    else:
                        print(f"   ⚠️ {mensaje} Intente de nuevo.")
                except ValueError:
                    print("   ⚠️ Error: Debe ingresar un valor numerico.")
                    
        nueva_matriz.append(horas_empleado)
        
    return nueva_matriz


# =====================================================================
# BLOQUE PRINCIPAL (MENÚ INTERACTIVO POR PARTES)
# =====================================================================
if __name__ == "__main__":
    # Datos cargados por defecto (Ejemplo base de la guía)
    matriz_actual = [
        ["Ana Gomez", 8, 9, 8, 8, 10],       
        ["Juan Perez", 8, 8, 8, 8, 7],       
        ["Carlos Ruiz", 9, 10, 9, 9, 8],     
        ["Maria Lopez", 8, 7, 8, 6, 8]       
    ]

    while True:
        print("\n" + "==================================================")
        print("       MENU DE CONTROL - EVALUACION FINAL POA")
        print("==================================================")
        print(" 1. Ver datos actuales de la semana")
        print(" 2. Probar Modulo 1: Validar horas de los recursos")
        print(" 3. Probar Modulo 2: Calcular Sumas y Clasificar (Reporte)")
        print(" 4. Registrar datos de una Nueva Semana (Manual)")
        print(" 5. Salir del programa")
        print("==================================================")
        
        opcion = input("Seleccione una opcion (1-5): ")
        
        if opcion == "1":
            print("\n--- Datos cargados actualmente en la Matriz ---")
            for fila in matriz_actual:
                print(f"Empleado: {fila[0]:<12} | Horas (L a V): {fila[1:]}")
                
        elif opcion == "2":
            print("\n--- Ejecutando Modulo de Validacion ---")
            for fila in matriz_actual:
                res, msg = validar_horas(fila[1:])
                print(f"Recurso: {fila[0]:<12} | Validacion: {msg}")
                
        elif opcion == "3":
            # Ejecuta el procesamiento y muestra el reporte final formateado
            generar_reporte_consola(matriz_actual)
            
        elif opcion == "4":
            # Reemplaza la matriz con datos reales capturados desde el teclado
            matriz_actual = registrar_semana_manual()
            print("\n✅ Datos de la semana guardados con exito. Use la opcion 3 para procesarlos.")
            
        elif opcion == "5":
            print("\nEl programa ha finalizado correctamente.")
            input("Presiona ENTER para cerrar definitivamente la ventana...")
            break
        else:
            print("\n⚠️ Opcion no valida. Por favor, seleccione un numero del 1 al 5.")