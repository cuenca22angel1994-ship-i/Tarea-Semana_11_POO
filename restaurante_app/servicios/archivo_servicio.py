import json
import os
from typing import List, TypeVar, Generic

T = TypeVar('T')

class ArchivoServicio:
    def __init__(self, carpeta_datos: str = "datos"):
        self.carpeta = carpeta_datos
        os.makedirs(carpeta_datos, exist_ok=True)

    def _ruta_archivo(self, nombre_archivo: str) -> str:
        return os.path.join(self.carpeta, nombre_archivo)

    def cargar(self, nombre_archivo: str, clase) -> List[T]:
        ruta = self._ruta_archivo(nombre_archivo)
        if not os.path.exists(ruta):
            print(f" Archivo {nombre_archivo} no existe. Se inicia con lista vacía.")
            return []
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                datos = json.load(f)
            return [clase.desde_diccionario(item) for item in datos]
        except json.JSONDecodeError:
            print(f" Formato JSON inválido en {nombre_archivo}. Se inicia con lista vacía.")
            return []
        except PermissionError:
            print(f" Sin permisos para leer {nombre_archivo}. Se inicia con lista vacía.")
            return []
        except Exception as e:
            print(f" Error al cargar {nombre_archivo}: {e}")
            return []

    def guardar(self, nombre_archivo: str, objetos: List[T]) -> bool:
        ruta = self._ruta_archivo(nombre_archivo)
        try:
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump([obj.convertir_a_diccionario() for obj in objetos], f, ensure_ascii=False, indent=2)
            return True
        except PermissionError:
            print(f" Sin permisos para escribir {nombre_archivo}.")
            return False
        except Exception as e:
            print(f" Error al guardar {nombre_archivo}: {e}")
            return False