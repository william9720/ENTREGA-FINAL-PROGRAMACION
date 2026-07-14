# WILLIAM ANDRES GUERRERO ARIAS
# GRUPO: 213022_76 
# INGENIERIA DE SISTEMAS 
# CÓDIGO FUENTE: WILLIAM ANDRES GUERRERO ARIAS

def procesar_jornada_recurso(datos_recurso):
    
    nombre = datos_recurso[0]
    horas_diarias = datos_recurso[1:]
    total_horas = sum(horas_diarias)
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar" 
    return nombre, total_horas, clasificacion
def main():
    print("==================================================")
    print("      SISTEMA DE CONTROL DE HORAS SEMANALES       ")
    print("==================================================\n")

    matriz_empleados = [
        ["Alejandro Arias", 8, 8, 8, 8, 8],      
        ["Mayerly Delgado", 9, 10, 8, 9, 8], 
        ["Uberley", 8, 7, 8, 6, 8],            
        ["William Guerrero", 9, 9, 9, 9, 8]      
    ]
    print(f"{'RECURSO':<20} | {'HORAS TOTALES':<15} | {'CLASIFICACIÓN'}")
    print("-" * 55)
    
    for recurso in matriz_empleados:
        nombre, total, clase = procesar_jornada_recurso(recurso)

        print(f"{nombre:<20} | {total:<15} | {clase}")

    print("\n==================================================")

if __name__ == "__main__":
    main()