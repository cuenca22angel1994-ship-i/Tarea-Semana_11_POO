# Tarea Semana 11 — restaurante_app
**Estudiante:** ANGEL RAFAEL CUENCA TAMAYO
**Asignatura:** Programación Orientada a Objetos
Fundamentos de colecciones aplicados a relaciones, ventas y persistencia JSON en restaurante_app
 
 # Objetivo General #
 
Evolucionar tu  restaurante_app  para manejar usuarios, productos con stock, ventas relacionadas entre ambos, con persistencia JSON completa y manejo de excepciones.
 
# Estructura Obligatoria del Proyecto
   
restaurante_app/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md
  
##  Descripción
Sistema de administración de productos, usuarios y ventas para un restaurante con **persistencia JSON completa**. Relaciona usuarios con productos mediante la entidad Venta, controla stock disponible y conserva toda la información al reiniciar el programa.

##  Estructura del Proyecto
 
restaurante_app/
├── datos/ → archivos JSON de persistencia
├── modelos/ → clases del dominio (Producto, Usuario, Venta)
├── servicios/ → lógica de negocio y manejo de archivos
├── main.py → menú e interacción
└── README.md

##  Flujo de Persistencia
- **Al iniciar:** Carga automáticamente `productos.json`, `usuarios.json`, `ventas.json` → reconstruye objetos
- **Al guardar:** Cada colección se convierte a diccionario → `json.dump()` → archivo correspondiente
- **Tras cada operación:** Se actualizan los archivos afectados automáticamente

##  Lógica de Venta
1. Validar que el usuario exista
2. Validar que el producto exista
3. Validar cantidad > 0
4. Validar stock suficiente
5. Crear objeto Venta
6. Disminuir stock del producto
7. Guardar `ventas.json` y `productos.json`

##  Excepciones Controladas
| Excepción | Manejo |
|---|---|
| `FileNotFoundError` | Inicia con lista vacía |
| `JSONDecodeError` | Avisa formato inválido → inicia vacío |
| `PermissionError` | Avisa falta de permisos → continúa |
| `KeyError` | Omite registros incompletos |
| `ValueError` | Valida datos y reglas de negocio |

 # Pruebas Realizadas
 
Registro y persistencia de productos con stock
Registro y persistencia de usuarios
Venta con stock suficiente → stock disminuye
Venta con stock insuficiente → rechazada
Consulta de ventas por usuario
Cierre y reinicio → datos recuperados correctamente
ventas.json  y  productos.json  actualizados tras cada venta
 
