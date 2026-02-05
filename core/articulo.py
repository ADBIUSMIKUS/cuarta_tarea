class Articulo:
    def __init__(self, nombre: str, color: str, marca: str, precio: float, stock: int):
        if not isinstance(nombre, str) or not nombre:
            raise ValueError("El nombre debe ser una cadena no vacía.")
        if not isinstance(color, str) or not color:
            raise ValueError("El color debe ser una cadena no vacía.")
        if not isinstance(marca, str) or not marca:
            raise ValueError("La marca debe ser una cadena no vacía.")
        if not isinstance(precio, (int, float)) or precio <= 0:
            raise ValueError("El precio debe ser un número positivo.")
        if not isinstance(stock, int) or stock < 0:
            raise ValueError("El stock debe ser un entero no negativo.")

        self.nombre = nombre
        self.color = color
        self.marca = marca
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f"Articulo(Nombre: {self.nombre}, Color: {self.color}, Marca: {self.marca}, Precio: {self.precio}, Stock: {self.stock})"

    def __repr__(self):
        return self.__str__()
