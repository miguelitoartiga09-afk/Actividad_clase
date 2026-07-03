usuarios = {
    "Abigail": "1234",
    "Carlos": "5678"
}

productos = ["Laptop", "Mouse", "Teclado"]

categorias = {"Tecnología", "Accesorios", "Electrónica"}

def iniciar_sesion():
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    if usuario in usuarios and usuarios[usuario] == contraseña:
        print("\n¡Bienvenida!", usuario)
        menu()
    else:
        print("\nUsuario o contraseña incorrectos.")

def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Ver productos")
        print("2. Ver categorías")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\nProductos:")
            for producto in productos:
                print(producto)

        elif opcion == "2":
            print("\nCategorías:")
            for categoria in categorias:
                print(categoria)

        elif opcion == "3":
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida.")

iniciar_sesion()