"""Lógica central del sistema TechAccess v1.0.

Integra un diccionario para el almacenamiento de usuarios, conjuntos para
el manejo de permisos únicos y un Árbol Binario de Búsqueda (ABB) para
mantener indexados y ordenados los identificadores.
"""

from typing import Any, Iterable, Optional

from abb import ArbolBinarioBusqueda
from datos_iniciales import USUARIOS_INICIALES


def _normalizar_texto(texto: str) -> str:
    """Normaliza espacios y minúsculas (y tildes básicas) para comparaciones."""
    reemplazos = str.maketrans("áéíóúÁÉÍÓÚ", "aeiouAEIOU")
    return texto.strip().translate(reemplazos).lower()


class SistemaTechAccess:
    """Sistema integral de administración de usuarios y permisos."""

    def __init__(self, precargar: bool = True) -> None:
        self.usuarios: dict[int, dict[str, Any]] = {}
        self.arbol = ArbolBinarioBusqueda()
        if precargar:
            self.cargar_datos_iniciales()

    def cargar_datos_iniciales(
        self, datos: Iterable[tuple[int, str, str, Iterable[str]]] = USUARIOS_INICIALES
    ) -> None:
        """Carga los registros iniciales manteniendo sincronizados dict y ABB."""
        for id_usuario, nombre, departamento, permisos in datos:
            self.registrar_usuario(id_usuario, nombre, departamento, permisos)

    def registrar_usuario(
        self,
        id_usuario: int,
        nombre: str,
        departamento: str,
        permisos: Optional[Iterable[str]] = None,
    ) -> tuple[bool, str]:
        """Registra un usuario nuevo en el diccionario y en el ABB."""
        if id_usuario <= 0:
            return False, "El identificador debe ser un número entero positivo."

        nombre_limpio = nombre.strip()
        depto_limpio = departamento.strip()
        if not nombre_limpio or not depto_limpio:
            return False, "El nombre y el departamento son obligatorios."

        if id_usuario in self.usuarios or self.arbol.buscar(id_usuario):
            return False, f"Error: ya existe un usuario registrado con el ID {id_usuario}."

        conjunto_permisos = {
            p.strip() for p in (permisos or []) if isinstance(p, str) and p.strip()
        }

        self.usuarios[id_usuario] = {
            "nombre": nombre_limpio,
            "departamento": depto_limpio,
            "permisos": conjunto_permisos,
        }
        self.arbol.insertar(id_usuario)
        return True, f"Usuario {id_usuario} ({nombre_limpio}) registrado correctamente."

    def buscar_usuario(self, id_usuario: int) -> Optional[dict[str, Any]]:
        """Busca un usuario por su identificador en O(1) promedio."""
        return self.usuarios.get(id_usuario)

    def actualizar_usuario(
        self,
        id_usuario: int,
        nuevo_nombre: Optional[str] = None,
        nuevo_departamento: Optional[str] = None,
    ) -> tuple[bool, str]:
        """Actualiza nombre y/o departamento de un usuario existente."""
        usuario = self.usuarios.get(id_usuario)
        if usuario is None:
            return False, f"No existe ningún usuario con el ID {id_usuario}."

        if nuevo_nombre is not None and nuevo_nombre.strip():
            usuario["nombre"] = nuevo_nombre.strip()
        if nuevo_departamento is not None and nuevo_departamento.strip():
            usuario["departamento"] = nuevo_departamento.strip()

        return True, f"Usuario {id_usuario} actualizado correctamente."

    def eliminar_usuario(self, id_usuario: int) -> tuple[bool, str]:
        """Elimina un usuario tanto del diccionario como del ABB."""
        if id_usuario not in self.usuarios:
            return False, f"No existe ningún usuario con el ID {id_usuario}."

        nombre = self.usuarios[id_usuario]["nombre"]
        del self.usuarios[id_usuario]
        eliminado_abb = self.arbol.eliminar(id_usuario)

        if not eliminado_abb:
            return True, (
                f"Usuario {id_usuario} ({nombre}) eliminado del diccionario "
                "(no se encontró nodo en el ABB)."
            )
        return True, f"Usuario {id_usuario} ({nombre}) eliminado del diccionario y del ABB."

    def asignar_permiso(self, id_usuario: int, permiso: str) -> tuple[bool, str]:
        """Asigna un permiso a un usuario evitando duplicados mediante conjuntos."""
        usuario = self.usuarios.get(id_usuario)
        if usuario is None:
            return False, f"No existe ningún usuario con el ID {id_usuario}."

        permiso_limpio = permiso.strip()
        if not permiso_limpio:
            return False, "El permiso no puede estar vacío."

        permisos: set[str] = usuario["permisos"]
        if permiso_limpio in permisos:
            return False, (
                f"El usuario {id_usuario} ya cuenta con el permiso '{permiso_limpio}' "
                "(no se permiten duplicados)."
            )

        permisos.add(permiso_limpio)
        return True, f"Permiso '{permiso_limpio}' asignado al usuario {id_usuario}."

    def retirar_permiso(self, id_usuario: int, permiso: str) -> tuple[bool, str]:
        """Retira un permiso de un usuario si lo posee."""
        usuario = self.usuarios.get(id_usuario)
        if usuario is None:
            return False, f"No existe ningún usuario con el ID {id_usuario}."

        permiso_limpio = permiso.strip()
        permisos: set[str] = usuario["permisos"]
        if permiso_limpio not in permisos:
            return False, f"El usuario {id_usuario} no posee el permiso '{permiso_limpio}'."

        permisos.remove(permiso_limpio)
        return True, f"Permiso '{permiso_limpio}' retirado del usuario {id_usuario}."

    def verificar_permiso(self, id_usuario: int, permiso: str) -> tuple[bool, bool, str]:
        """Verifica si un usuario posee un permiso específico.

        Retorna (usuario_existe, tiene_permiso, mensaje).
        """
        usuario = self.usuarios.get(id_usuario)
        if usuario is None:
            return False, False, f"No existe ningún usuario con el ID {id_usuario}."

        permiso_limpio = permiso.strip()
        tiene = permiso_limpio in usuario["permisos"]
        estado = "SÍ" if tiene else "NO"
        return True, tiene, (
            f"El usuario {id_usuario} ({usuario['nombre']}) {estado} tiene el permiso "
            f"'{permiso_limpio}'."
        )

    def comparar_permisos(
        self, id_usuario_a: int, id_usuario_b: int
    ) -> tuple[bool, dict[str, Any] | str]:
        """Ejecuta las cuatro operaciones de conjuntos entre dos usuarios."""
        usuario_a = self.usuarios.get(id_usuario_a)
        if usuario_a is None:
            return False, f"No existe ningún usuario con el ID {id_usuario_a}."

        usuario_b = self.usuarios.get(id_usuario_b)
        if usuario_b is None:
            return False, f"No existe ningún usuario con el ID {id_usuario_b}."

        permisos_a: set[str] = usuario_a["permisos"]
        permisos_b: set[str] = usuario_b["permisos"]

        resultado = {
            "usuario_a": (id_usuario_a, usuario_a["nombre"], sorted(permisos_a)),
            "usuario_b": (id_usuario_b, usuario_b["nombre"], sorted(permisos_b)),
            "union": sorted(permisos_a | permisos_b),
            "interseccion": sorted(permisos_a & permisos_b),
            "diferencia_a_b": sorted(permisos_a - permisos_b),
            "diferencia_b_a": sorted(permisos_b - permisos_a),
            "diferencia_simetrica": sorted(permisos_a ^ permisos_b),
        }
        return True, resultado

    def consultar_por_departamento(self, departamento: str) -> list[tuple[int, dict[str, Any]]]:
        """Retorna los usuarios de un departamento dado, ordenados por ID."""
        objetivo = _normalizar_texto(departamento)
        # Permite que "Soporte Técnico" coincida también con "Soporte"
        if objetivo == "soporte tecnico":
            objetivo = "soporte"

        coincidencias: list[tuple[int, dict[str, Any]]] = []
        for id_usuario in self.arbol.inorden():
            datos = self.usuarios.get(id_usuario)
            if datos is not None and _normalizar_texto(datos["departamento"]) == objetivo:
                coincidencias.append((id_usuario, datos))
        return coincidencias

    def obtener_usuarios_ordenados(self) -> list[tuple[int, dict[str, Any]]]:
        """Obtiene todos los usuarios ordenados por ID usando el recorrido inorden del ABB."""
        lista_ordenada: list[tuple[int, dict[str, Any]]] = []
        for id_usuario in self.arbol.inorden():
            datos = self.usuarios.get(id_usuario)
            if datos is not None:
                lista_ordenada.append((id_usuario, datos))
        return lista_ordenada

    def obtener_recorridos_arbol(self) -> dict[str, list[int]]:
        """Devuelve los cuatro recorridos requeridos del ABB."""
        return {
            "preorden": self.arbol.preorden(),
            "inorden": self.arbol.inorden(),
            "postorden": self.arbol.postorden(),
            "por_niveles": self.arbol.por_niveles(),
        }

    def obtener_estadisticas(self) -> dict[str, Any]:
        """Calcula métricas globales del sistema: totales, permisos únicos y conteos."""
        permisos_unicos: set[str] = set()
        por_departamento: dict[str, int] = {}

        for datos in self.usuarios.values():
            permisos_unicos.update(datos["permisos"])
            depto = datos["departamento"]
            por_departamento[depto] = por_departamento.get(depto, 0) + 1

        return {
            "total_usuarios_diccionario": len(self.usuarios),
            "total_nodos_abb": self.arbol.contar_nodos(),
            "altura_abb": self.arbol.altura(),
            "permisos_unicos": sorted(permisos_unicos),
            "total_permisos_unicos": len(permisos_unicos),
            "usuarios_por_departamento": dict(sorted(por_departamento.items())),
        }
