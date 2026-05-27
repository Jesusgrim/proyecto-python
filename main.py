# -------------------------------------------------------------------------
# Curso: Fundamentos de Programación - Fase 5
# Problema 5: Registro y Clasificación de Horas Trabajadas
# -------------------------------------------------------------------------

def inicializar_matriz():
    # Inicializamos la matriz con 4 recursos y 5 días en 0
    return [
        ["Recurso 1", 0, 0, 0, 0, 0],
        ["Recurso 2", 0, 0, 0, 0, 0],
        ["Recurso 3", 0, 0, 0, 0, 0],
        ["Recurso 4", 0, 0, 0, 0, 0]
    ]

def registrar_horas(matriz):
    print("\n--- REGISTRO DE HORAS TRABAJADAS ---")
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    for i in range(4):
        print(f"\nConfiguración para el recurso #{i + 1}:")
        nombre = input("Ingrese el nombre del recurso: ").strip()
        
        # Asignación del nombre del recurso
        matriz[i][0] = nombre if nombre else f"Recurso {i + 1}"
        
        for d in range(5):
            while True:
                try:
                    msg = f"  Horas trabajadas el {dias[d]}: "
                    horas = float(input(msg))
                    if horas >= 0:
                        matriz[i][d + 1] = horas
                        break
                    else:
                        print("  [Error] Las horas no pueden ser negativas.")
                except ValueError:
                    print("  [Error] Ingrese un valor numérico válido.")
                    
    print("\n[INFO] ¡Todos los datos han sido registrados con éxito!")

def procesar_y_clasificar_jornada(matriz):
    """
    MÓDULO SOLICITADO: Calcula la suma total de horas semanales
    por recurso y clasifica su jornada según el umbral de 40 horas.
    """
    resultados = []
    UMBRAL_HORAS = 40.0

    for recurso in matriz:
        nombre = recurso[0]
        # Sumamos desde el índice 1 al 5 (Lunes a Viernes)
        total_horas = sum(recurso[1:])
        
        if total_horas > UMBRAL_HORAS:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
            
        resultados.append({
            "nombre": nombre,
            "total_horas": total_horas,
            "clasificacion": clasificacion
        })
        
    return resultados

def mostrar_reporte_salida(resultados):
    if not resultados:
        print("\n[Alerta] No hay datos procesados. Ejecute la opción 2.")
        return

    print("\n" + "="*73)
    print("                      REPORTE DE HORAS SEMANALES                         ")
    print("="*73)
    print(f"{'Nombre del Recurso':<25} | {'Total Horas':<15} | {'Clasificación':<20}")
    print("-" * 73)
    
    for r in resultados:
        print(f"{r['nombre']:<25} | {r['total_horas']:<15.2f} | {r['clasificacion']:<20}")
    print("="*73 + "\n")

def menu_principal():
    matriz_datos = inicializar_matriz()
    resultados_calculados = None
    datos_ingresados = False

    while True:
        print("┌──────────────────────────────────────────────┐")
        print("│               MENÚ DE OPCIONES               │")
        print("├──────────────────────────────────────────────┤")
        print("│ 1. Registrar / Modificar datos de recursos   │")
        print("│ 2. Procesar y clasificar jornadas (Módulo)   │")
        print("│ 3. Mostrar reporte final de salida           │")
        print("│ 4. Salir del programa                        │")
        print("└──────────────────────────────────────────────┘")
        
        opcion = input("Seleccione una opción (1-4): ").strip()

        if opcion == "1":
            registrar_horas(matriz_datos)
            datos_ingresados = True
            resultados_calculados = None 
            
        elif opcion == "2":
            if datos_ingresados:
                resultados_calculados = procesar_y_clasificar_jornada(matriz_datos)
                print("\n[INFO] ¡Jornadas procesadas con éxito!")
            else:
                print("\n[Alerta] Debe registrar datos (Opción 1) primero.")
                
        elif opcion == "3":
            if resultados_calculados:
                mostrar_reporte_salida(resultados_calculados)
            else:
                print("\n[Alerta] Primero debe procesar los datos en la Opción 2.")
                
        elif opcion == "4":
            print("\nSaliendo del programa. ¡Muchos éxitos!")
            break
        else:
            print("\n[Error] Opción no válida. Intente de nuevo.\n")

if __name__ == "__main__":
    menu_principal()
