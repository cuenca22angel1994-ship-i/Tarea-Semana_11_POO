from datetime import datetime

class Venta:
    def __init__(self, usuario_id: str, producto_codigo: str, cantidad: int, fecha: str = None):
        if not usuario_id or not producto_codigo:
            raise ValueError("ID de usuario y código de producto son obligatorios")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = cantidad
        self.fecha = fecha if fecha else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def convertir_a_diccionario(self) -> dict:
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
            "fecha": self.fecha
        }

    @classmethod
    def desde_diccionario(cls, datos: dict):
        try:
            return cls(
                usuario_id=datos["usuario_id"],
                producto_codigo=datos["producto_codigo"],
                cantidad=datos["cantidad"],
                fecha=datos.get("fecha")
            )
        except KeyError as e:
            raise KeyError(f"Falta el campo obligatorio: {e}")