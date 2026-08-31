class Usuario:
    def __init__(self, identificacion: str, nombre: str, correo: str = ""):
        if not identificacion or not nombre:
            raise ValueError("Identificación y nombre son obligatorios")
        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    def convertir_a_diccionario(self) -> dict:
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo
        }

    @classmethod
    def desde_diccionario(cls, datos: dict):
        try:
            return cls(
                identificacion=datos["identificacion"],
                nombre=datos["nombre"],
                correo=datos.get("correo", "")
            )
        except KeyError as e:
            raise KeyError(f"Falta el campo obligatorio: {e}")