from core.articulo import Articulo

class InventarioServicio:
    def __init__(self):
        self.articulos = []

    def agregar_articulo(self, articulo: Articulo):
        if not isinstance(articulo, Articulo):
            raise TypeError("Se esperaba un objeto de tipo Articulo.")
        self.articulos.append(articulo)
        print(f"Artículo '{articulo.nombre}' agregado correctamente.")

    def obtener_todos_los_articulos(self):
        if not self.articulos:
            print("No hay artículos en el inventario.")
            return []
        print("
--- Todos los Artículos en Inventario ---")
        for articulo in self.articulos:
            print(articulo)
        return self.articulos

    def obtener_articulos_bajo_stock(self, limite: int = 10):
        articulos_bajo_stock = [articulo for articulo in self.articulos if articulo.stock < limite]
        if not articulos_bajo_stock:
            print(f"No hay artículos con stock menor a {limite}.")
            return []
        print(f"
--- Artículos con Stock Menor a {limite} ---")
        for articulo in articulos_bajo_stock:
            print(articulo)
        return articulos_bajo_stock
