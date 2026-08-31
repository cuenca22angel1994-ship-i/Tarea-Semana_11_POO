from typing import List, Optional
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio

class RestauranteServicio:
    def __init__(self):
        self.archivo = ArchivoServicio()
        self._productos: List[Producto] = self.archivo.cargar("productos.json", Producto)
        self._usuarios: List[Usuario] = self.archivo.cargar("usuarios.json", Usuario)
        self._ventas: List[Venta] = self.archivo.cargar("ventas.json", Venta)

    # === PRODUCTOS ===
    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        return next((p for p in self._productos if p.codigo == codigo), None)

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo):
            print(" El producto ya existe.")
            return False
        self._productos.append(producto)
        self.archivo.guardar("productos.json", self._productos)
        return True

    def actualizar_producto(self, codigo: str, nombre: str = None, precio: float = None, stock: int = None) -> bool:
        producto = self.buscar_producto(codigo)
        if not producto:
            return False
        if nombre: producto.nombre = nombre
        if precio is not None: producto.precio = precio
        if stock is not None and stock >= 0: producto.stock = stock
        self.archivo.guardar("productos.json", self._productos)
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if not producto:
            return False
        self._productos.remove(producto)
        self.archivo.guardar("productos.json", self._productos)
        return True

    def listar_productos(self) -> List[Producto]:
        return self._productos.copy()

    # === USUARIOS ===
    def buscar_usuario(self, identificacion: str) -> Optional[Usuario]:
        return next((u for u in self._usuarios if u.identificacion == identificacion), None)

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion):
            print(" El usuario ya existe.")
            return False
        self._usuarios.append(usuario)
        self.archivo.guardar("usuarios.json", self._usuarios)
        return True

    def actualizar_usuario(self, identificacion: str, nombre: str = None, correo: str = None) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if not usuario:
            return False
        if nombre: usuario.nombre = nombre
        if correo: usuario.correo = correo
        self.archivo.guardar("usuarios.json", self._usuarios)
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if not usuario:
            return False
        self._usuarios.remove(usuario)
        self.archivo.guardar("usuarios.json", self._usuarios)
        return True

    def listar_usuarios(self) -> List[Usuario]:
        return self._usuarios.copy()

    # === VENTAS ===
    def vender_producto(self, codigo_producto: str, id_usuario: str, cantidad: int) -> bool:
        usuario = self.buscar_usuario(id_usuario)
        producto = self.buscar_producto(codigo_producto)
        if not usuario:
            print(" Usuario no encontrado.")
            return False
        if not producto:
            print(" Producto no encontrado.")
            return False
        if cantidad <= 0:
            print(" La cantidad debe ser mayor a cero.")
            return False
        if producto.stock < cantidad:
            print(f" Stock insuficiente. Disponible: {producto.stock}")
            return False
        producto.vender(cantidad)
        venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        self._ventas.append(venta)
        self.archivo.guardar("productos.json", self._productos)
        self.archivo.guardar("ventas.json", self._ventas)
        print(f" Venta registrada. Stock restante: {producto.stock}")
        return True

    def ventas_por_usuario(self, id_usuario: str) -> List[Venta]:
        return [v for v in self._ventas if v.usuario_id == id_usuario]

    def listar_ventas(self) -> List[Venta]:
        return self._ventas.copy()