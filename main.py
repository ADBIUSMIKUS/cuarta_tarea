from application.inventario_servicio import InventarioServicio
from core.articulo import Articulo

def mostrar_menu():
    print("
--- Menú de Inventario ---")
    print("1. Agregar nuevo artículo")
    print("2. Consultar todos los artículos")
    print("3. Consultar artículos con stock menor a 10")
    print("4. Salir")
    print("--------------------------")

def main():
    servicio = InventarioServicio()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            print("
--- Agregar Nuevo Artículo ---")
            try:
                nombre = input("Nombre del artículo: ")
                color = input("Color del artículo: ")
                marca = input("Marca del artículo: ")
                precio = float(input("Precio del artículo: "))
                stock = int(input("Stock del artículo: "))
                articulo = Articulo(nombre, color, marca, precio, stock)
                servicio.agregar_articulo(articulo)
            except ValueError as e:
                print(f"Error al agregar artículo: {e}")
            except Exception as e:
                print(f"Ocurrió un error inesperado: {e}")
        elif opcion == '2':
            servicio.obtener_todos_los_articulos()
        elif opcion == '3':
            servicio.obtener_articulos_bajo_stock()
        elif opcion == '4':
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()
