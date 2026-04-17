"""Programa principal: Orquestador del sistema de inscripción."""
from logica import obtener_detalles_categoria, calcular_precio_pareja
import interfaz

# Estado global del stock
inscritos_totales = 99

def capturar_datos_validos(numero_corredor):
    """Ciclo de captura que no permite avanzar hasta que los datos sean correctos."""
    while True:
        print(f"\n--- Datos Corredor {numero_corredor} ---")
        nombre = input("Nombre completo: ").strip()
        if not nombre:
            print("Error: El nombre es obligatorio.")
            continue
            
        try:
            edad = int(input("Edad: "))
            genero = input("Género (M/F): ").upper()
            if genero not in ('M', 'F'): raise ValueError
            
            interfaz.mostrar_menu_categorias()
            cat_num = int(input("Seleccione número de categoría: "))
            nombre_cat, precio = obtener_detalles_categoria(cat_num)
            
            if nombre_cat:
                datos = {
                    "nombre": nombre, "edad": edad, 
                    "genero": genero, "cat_nombre": nombre_cat, "precio": precio
                }
                interfaz.mostrar_resumen_corredor(datos)
                return datos
            else:
                print("Error: Categoría inexistente.")
        except ValueError:
            print("Error: Entrada inválida. Intente de nuevo.")

def main():
    global inscritos_totales
    interfaz.mostrar_bienvenida()
    
    # Validación de tipo de inscripción
    tipo = ""
    while tipo not in ('I', 'P'):
        tipo = input("\nTipo de inscripción (I: Individual / P: Pareja): ").upper()
    
    corredor1 = capturar_datos_validos(1)
    
    if tipo == 'I':
        inscritos_totales += 1
        estado_medalla = "GANÓ MEDALLA" if inscritos_totales <= 100 else "MEDALLA AGOTADA"
        print(f"\nTOTAL A PAGAR: ${corredor1['precio']}")
        print(f"ESTADO: {estado_medalla}")
        
    else:
        corredor2 = capturar_datos_validos(2)
        if corredor1['precio'] != corredor2['precio']:
            print("\nAVISO: No aplica precio de pareja (Categorías distintas).")
            total = corredor1['precio'] + corredor2['precio']
        else:
            total = calcular_precio_pareja(corredor1['precio'])
            
        # Procesar medallas
        print(f"\n--- RESULTADOS FINALES ---")
        for i in range(2):
            inscritos_totales += 1
            res = "GANÓ MEDALLA" if inscritos_totales <= 100 else "MEDALLA AGOTADA"
            print(f"Corredor {i+1}: {res}")
        print(f"TOTAL FINAL A PAGAR: ${total}")

if __name__ == "__main__":
    main()