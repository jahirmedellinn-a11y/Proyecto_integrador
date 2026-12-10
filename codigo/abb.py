"""Módulo del Árbol Binario de Búsqueda (ABB) para TechAccess.

Administra los identificadores únicos de usuarios de forma ordenada
y provee recorridos preorden, inorden, postorden y por niveles.
"""

from collections import deque
from typing import Optional


class NodoABB:
    """Representa un nodo dentro del Árbol Binario de Búsqueda."""

    def __init__(self, id_usuario: int) -> None:
        self.id_usuario: int = id_usuario
        self.izquierdo: Optional["NodoABB"] = None
        self.derecho: Optional["NodoABB"] = None


class ArbolBinarioBusqueda:
    """Árbol Binario de Búsqueda para indexar identificadores de usuarios."""

    def __init__(self) -> None:
        self.raiz: Optional[NodoABB] = None

    def esta_vacio(self) -> bool:
        """Indica si el árbol no contiene nodos."""
        return self.raiz is None

    def insertar(self, id_usuario: int) -> bool:
        """Inserta un identificador en el ABB.

        Retorna True si se insertó correctamente o False si ya existía.
        """
        if self.raiz is None:
            self.raiz = NodoABB(id_usuario)
            return True

        actual = self.raiz
        while True:
            if id_usuario == actual.id_usuario:
                return False
            if id_usuario < actual.id_usuario:
                if actual.izquierdo is None:
                    actual.izquierdo = NodoABB(id_usuario)
                    return True
                actual = actual.izquierdo
            else:
                if actual.derecho is None:
                    actual.derecho = NodoABB(id_usuario)
                    return True
                actual = actual.derecho

    def buscar(self, id_usuario: int) -> bool:
        """Verifica si un identificador existe dentro del ABB."""
        actual = self.raiz
        while actual is not None:
            if id_usuario == actual.id_usuario:
                return True
            actual = actual.izquierdo if id_usuario < actual.id_usuario else actual.derecho
        return False

    def eliminar(self, id_usuario: int) -> bool:
        """Elimina un identificador del ABB manteniendo la propiedad de orden.

        Maneja los tres casos: nodo hoja, nodo con un hijo y nodo con dos hijos
        (reemplazando por el sucesor inorden). Retorna True si se eliminó.
        """
        self.raiz, eliminado = self._eliminar_recursivo(self.raiz, id_usuario)
        return eliminado

    def _eliminar_recursivo(
        self, nodo: Optional[NodoABB], id_usuario: int
    ) -> tuple[Optional[NodoABB], bool]:
        if nodo is None:
            return None, False

        if id_usuario < nodo.id_usuario:
            nodo.izquierdo, eliminado = self._eliminar_recursivo(nodo.izquierdo, id_usuario)
            return nodo, eliminado

        if id_usuario > nodo.id_usuario:
            nodo.derecho, eliminado = self._eliminar_recursivo(nodo.derecho, id_usuario)
            return nodo, eliminado

        # Caso 1 y 2: nodo sin hijos o con un solo hijo
        if nodo.izquierdo is None:
            return nodo.derecho, True
        if nodo.derecho is None:
            return nodo.izquierdo, True

        # Caso 3: nodo con dos hijos -> reemplazar con el sucesor inorden (mínimo del subárbol derecho)
        sucesor = self._obtener_minimo(nodo.derecho)
        nodo.id_usuario = sucesor.id_usuario
        nodo.derecho, _ = self._eliminar_recursivo(nodo.derecho, sucesor.id_usuario)
        return nodo, True

    @staticmethod
    def _obtener_minimo(nodo: NodoABB) -> NodoABB:
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual

    def preorden(self) -> list[int]:
        """Retorna los IDs en recorrido preorden (Raíz - Izquierdo - Derecho)."""
        resultado: list[int] = []
        self._preorden_rec(self.raiz, resultado)
        return resultado

    def _preorden_rec(self, nodo: Optional[NodoABB], resultado: list[int]) -> None:
        if nodo is None:
            return
        resultado.append(nodo.id_usuario)
        self._preorden_rec(nodo.izquierdo, resultado)
        self._preorden_rec(nodo.derecho, resultado)

    def inorden(self) -> list[int]:
        """Retorna los IDs en recorrido inorden (orden ascendente)."""
        resultado: list[int] = []
        self._inorden_rec(self.raiz, resultado)
        return resultado

    def _inorden_rec(self, nodo: Optional[NodoABB], resultado: list[int]) -> None:
        if nodo is None:
            return
        self._inorden_rec(nodo.izquierdo, resultado)
        resultado.append(nodo.id_usuario)
        self._inorden_rec(nodo.derecho, resultado)

    def postorden(self) -> list[int]:
        """Retorna los IDs en recorrido postorden (Izquierdo - Derecho - Raíz)."""
        resultado: list[int] = []
        self._postorden_rec(self.raiz, resultado)
        return resultado

    def _postorden_rec(self, nodo: Optional[NodoABB], resultado: list[int]) -> None:
        if nodo is None:
            return
        self._postorden_rec(nodo.izquierdo, resultado)
        self._postorden_rec(nodo.derecho, resultado)
        resultado.append(nodo.id_usuario)

    def por_niveles(self) -> list[int]:
        """Retorna los IDs en recorrido por niveles (BFS con cola)."""
        if self.raiz is None:
            return []

        resultado: list[int] = []
        cola: deque[NodoABB] = deque([self.raiz])
        while cola:
            actual = cola.popleft()
            resultado.append(actual.id_usuario)
            if actual.izquierdo is not None:
                cola.append(actual.izquierdo)
            if actual.derecho is not None:
                cola.append(actual.derecho)
        return resultado

    def contar_nodos(self) -> int:
        """Retorna la cantidad total de nodos almacenados en el ABB."""
        return len(self.inorden())

    def altura(self) -> int:
        """Calcula la altura del árbol (0 si está vacío)."""
        return self._altura_rec(self.raiz)

    def _altura_rec(self, nodo: Optional[NodoABB]) -> int:
        if nodo is None:
            return 0
        return 1 + max(self._altura_rec(nodo.izquierdo), self._altura_rec(nodo.derecho))
