# ==========================================
# CATÁLOGO DE LIBROS
# ==========================================

print("======================================")
print("     CATÁLOGO DE LIBROS FAVORITOS")
print("======================================\n")

# Diccionario con información de los libros
libros = {
    "L001": {
        "titulo": "El Principito",
        "autor": "Antoine de Saint-Exupéry",
        "año": 1943,
        "genero": "Fantasía"
    },
    "L002": {
        "titulo": "Harry Potter y la Piedra Filosofal",
        "autor": "J.K. Rowling",
        "año": 1997,
        "genero": "Aventura"
    },
    "L003": {
        "titulo": "Mujercitas",
        "autor": "Louisa May Alcott",
        "año": 1868,
        "genero": "Novela"
    }
}

# Lista con las calificaciones
calificaciones = [5, 4, 5]

# Tupla con los días recomendados para leer
dias_lectura = ("Lunes", "Miércoles", "Viernes")

print("LIBROS DISPONIBLES\n")

for codigo, datos in libros.items():
    print(f"Código: {codigo}")
    print(f"Título: {datos['titulo']}")
    print(f"Autor: {datos['autor']}")
    print(f"Año: {datos['año']}")
    print(f"Género: {datos['genero']}")
    print("-" * 30)

# Promedio de calificaciones
promedio = sum(calificaciones) / len(calificaciones)

print("\nCalificaciones de los lectores:", calificaciones)
print(f"Promedio de calificación: {promedio:.1f}/5")

print("\nDías recomendados para leer:")
for dia in dias_lectura:
    print("-", dia)

print("\n¡La lectura es una puerta hacia nuevos mundos!")