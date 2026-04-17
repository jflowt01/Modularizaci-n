"""Interfaz para interacción con el usuario."""

def mostrar_bienvenida():
    """Da contexto al usuario sobre el propósito del programa."""
    print("\n" + "="*45)
    print("      SISTEMA DE INSCRIPCIÓN: CARRERA DE LAS ESTRELLAS")
    print("="*45)
    print("Bienvenido. Registre a los corredores y obtenga su\ncomprobante de pago y estado de medallas.")

def mostrar_menu_categorias():
    """Muestrar los detalles de las categorías."""
    print("\n--- CATEGORÍAS DISPONIBLES ---")
    print("1-3: Infantil/Primaria ($50)")
    print("4-9: Juvenil/Adulto/Veterano ($80)")

def mostrar_resumen_corredor(datos):
    """Resumen de los datos ingresados."""
    print(f"\n>> RESUMEN REGISTRO:")
    print(f"   Nombre: {datos['nombre']} | Edad: {datos['edad']}")
    print(f"   Categoría: {datos['cat_nombre']} | Género: {datos['genero']}")