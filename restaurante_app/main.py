from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import RestauranteServicio

def mostrar_menu():
    print("\n" + "="*40)
    print("        SISTEMA RESTAURANTE — SEMANA 11")
    print("="*40)
    print("1.  Gestión de Productos")
    print("2.  Gestión de Usuarios")
    print("3.  Realizar Venta")
    print("4.  Consultar Ventas por Usuario")
    print("5.  Listar todas las Ventas")
    print("0.  Salir")
    print("-"*40)

def menu_productos(servicio: RestauranteServicio):
    while True:
        print("\n---  MENÚ PRODUCTOS ---")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("0. Volver")
        op = input("Seleccione: ")
        if op == "0": break
        try:
            if op == "1":
                cod = input("Código: ")
                nom = input("Nombre: ")
                pre = float(input("Precio: "))
                stk = int(input("Stock inicial: "))
                if servicio.registrar_producto(Producto(cod, nom, pre, stk)):
                    print(" Producto registrado")
            elif op == "2":
                for p in servicio.listar_productos():
                    print(f" {p.codigo} | {p.nombre} | ${p.precio:.2f} | Stock: {p.stock}")
            elif op == "3":
                cod = input("Código a actualizar: ")
                nom = input("Nuevo nombre (enter = sin cambio): ") or None
                pre_str = input("Nuevo precio (enter = sin cambio): ")
                pre = float(pre_str) if pre_str else None
                stk_str = input("Nuevo stock (enter = sin cambio): ")
                stk = int(stk_str) if stk_str else None
                servicio.actualizar_producto(cod, nom, pre, stk) and print(" Actualizado")
            elif op == "4":
                cod = input("Código a eliminar: ")
                servicio.eliminar_producto(cod) and print(" Eliminado")
        except ValueError as e:
            print(f" Datos inválidos: {e}")

def menu_usuarios(servicio: RestauranteServicio):
    while True:
        print("\n---  MENÚ USUARIOS ---")
        print("1. Registrar usuario")
        print("2. Listar usuarios")
        print("0. Volver")
        op = input("Seleccione: ")
        if op == "0": break
        try:
            if op == "1":
                ide = input("Identificación: ")
                nom = input("Nombre: ")
                cor = input("Correo: ")
                if servicio.registrar_usuario(Usuario(ide, nom, cor)):
                    print(" Usuario registrado")
            elif op == "2":
                for u in servicio.listar_usuarios():
                    print(f" {u.identificacion} | {u.nombre} | {u.correo}")
        except ValueError as e:
            print(f" {e}")

def main():
    print(" Cargando sistema...")
    servicio = RestauranteServicio()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "0":
            print(" ¡Hasta luego!")
            break
        elif opcion == "1":
            menu_productos(servicio)
        elif opcion == "2":
            menu_usuarios(servicio)
        elif opcion == "3":
            print("\n---  REALIZAR VENTA ---")
            id_usuario = input("Identificación del usuario: ")
            cod_prod = input("Código del producto: ")
            cant = int(input("Cantidad a comprar: "))
            servicio.vender_producto(cod_prod, id_usuario, cant)
        elif opcion == "4":
            print("\n---  VENTAS POR USUARIO ---")
            id_usuario = input("Identificación del usuario: ")
            ventas = servicio.ventas_por_usuario(id_usuario)
            if not ventas:
                print(" No hay ventas para este usuario.")
                continue
            for v in ventas:
                prod = servicio.buscar_producto(v.producto_codigo)
                nom_prod = prod.nombre if prod else "Desconocido"
                print(f" {v.fecha} | Producto: {v.producto_codigo} - {nom_prod} | Cantidad: {v.cantidad}")
        elif opcion == "5":
            print("\n---  TODAS LAS VENTAS ---")
            for v in servicio.listar_ventas():
                print(f" {v.fecha} | Usuario: {v.usuario_id} | Producto: {v.producto_codigo} | Cantidad: {v.cantidad}")
        else:
            print(" Opción inválida.")

if __name__ == "__main__":
    main()