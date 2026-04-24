def mostrar_menu():
    print("\n-----Gestor de Inventario-----")
    print("1. Agregar producto")
    print("2. Ver inventario completo")
    print("3. Buscar en el inventario")
    print("4. Salir")

def main():
    inventario =  []
    while True:
        mostrar_menu()
        opcion  = input("Seleccione una opcion: ")

        if opcion == "1":
            print("\n ---Ingrese el nombre del producto---")
            nombre = input("Nombre: ")

            try:
                precio = float(input("Precio: "))
                stock = int(input("Cantidad de Stock: "))

                producto = {
                    "nombre": nombre,
                    "precio": precio,
                    "stock": stock
                }

                inventario.append(producto)
                print("Producto agregado con exito")
            except ValueError:
                print("Error: El precio o stock tiene que ser numeros.")
                pass
        elif opcion == "2":
            print("\n Inventario Actual")
            if len(inventario) == 0:
                print("Inventario vacio")
            else:
                for item in inventario:
                    print(f"Nombre: {item['nombre']}, Precio: {item['precio']}, Stock: {item['stock']}")
            
        elif opcion == "3":
            busqueda = input("\nIngrese el nombre del producto a buscar: ").lower()
            encotrado = False
            for item in inventario:
                if item["nombre"].lower() == busqueda:
                    print(f"ENCOTRADO: precio ${item['precio']}, stock {item['stock']}")
                    encotrado = True
                    break
            if not encotrado:
                print("Producto no encontrado en el inventario.")
            
        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opcion no valida, por favor intente de nuevo.")
    
if __name__ == "__main__":
    main()
