"""
Módulo de lógica para el sistema de inscripción.
Contiene las reglas de cálculo y asignación de categorías.
"""

def obtener_detalles_categoria(opcion):
    """
    Determina el nombre y precio basándose en el número de categoría.
    Args:
        opcion (int): Número del 1 al 9.
    Returns:
        tuple: (Nombre de categoría, Precio) o (None, None) si falla.
    """
    categorias = {
        1: ("Infantil A", 50), 2: ("Infantil B", 50), 3: ("Primaria", 50),
        4: ("Juvenil A", 80), 5: ("Juvenil B", 80), 6: ("Adulto A", 80),
        7: ("Adulto B", 80), 8: ("Veterano A", 80), 9: ("Veterano B", 80)
    }
    return categorias.get(opcion, (None, None))

def calcular_precio_pareja(precio_base):
    """Calcula el costo total para dos personas con descuento."""
    return 80 if precio_base == 50 else 150