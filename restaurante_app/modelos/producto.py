class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, stock: int = 0):
        if not codigo or not nombre:
            raise ValueError("Código y nombre son obligatorios")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def vender(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        if self.stock < cantidad:
            raise ValueError("Stock insuficiente")
        self.stock -= cantidad

    def convertir_a_diccionario(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock
        }

    @classmethod
    def desde_diccionario(cls, datos: dict):
        try:
            return cls(
                codigo=datos["codigo"],
                nombre=datos["nombre"],
                precio=datos["precio"],
                stock=datos.get("stock", 0)
            )
        except KeyError as e:
            raise KeyError(f"Falta el campo obligatorio: {e}")