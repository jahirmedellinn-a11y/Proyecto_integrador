"""Pruebas unitarias automatizadas para validar ABB y SistemaTechAccess."""

import unittest

from abb import ArbolBinarioBusqueda
from sistema_techaccess import SistemaTechAccess


class TestArbolBinarioBusqueda(unittest.TestCase):
    def test_recorridos_y_eliminacion_dos_hijos(self) -> None:
        abb = ArbolBinarioBusqueda()
        for clave in [50, 30, 70, 20, 40, 60, 80, 10, 25, 90]:
            self.assertTrue(abb.insertar(clave))

        self.assertFalse(abb.insertar(50))
        self.assertEqual(abb.inorden(), [10, 20, 25, 30, 40, 50, 60, 70, 80, 90])
        self.assertEqual(abb.preorden(), [50, 30, 20, 10, 25, 40, 70, 60, 80, 90])
        self.assertEqual(abb.postorden(), [10, 25, 20, 40, 30, 60, 90, 80, 70, 50])
        self.assertEqual(abb.por_niveles(), [50, 30, 70, 20, 40, 60, 80, 10, 25, 90])

        # Eliminar nodo con 2 hijos (20) -> se reemplaza por sucesor inorden (25)
        self.assertTrue(abb.eliminar(20))
        self.assertFalse(abb.buscar(20))
        self.assertEqual(abb.inorden(), [10, 25, 30, 40, 50, 60, 70, 80, 90])
        # Eliminar raíz (50) -> sucesor inorden (60)
        self.assertTrue(abb.eliminar(50))
        self.assertEqual(abb.inorden(), [10, 25, 30, 40, 60, 70, 80, 90])


class TestSistemaTechAccess(unittest.TestCase):
    def test_flujo_completo_pruebas_obligatorias(self) -> None:
        s = SistemaTechAccess(precargar=True)
        self.assertEqual(len(s.usuarios), 10)
        self.assertEqual(s.arbol.contar_nodos(), 10)

        # 1 y 2: Búsquedas
        self.assertIsNotNone(s.buscar_usuario(70))
        self.assertIsNone(s.buscar_usuario(99))

        # 3 y 4: Registro nuevo y rechazo duplicado
        ok, _ = s.registrar_usuario(65, "Roberto", "Desarrollo", {"Consultar", "Editar"})
        self.assertTrue(ok)
        ok_dup, _ = s.registrar_usuario(50, "Ana2", "Calidad", set())
        self.assertFalse(ok_dup)

        # 5 y 6: Asignación y rechazo de permiso duplicado
        ok_p1, _ = s.asignar_permiso(50, "Reportar")
        self.assertTrue(ok_p1)
        ok_p2, _ = s.asignar_permiso(50, "Consultar")
        self.assertFalse(ok_p2)

        # 7: Comparación de conjuntos entre 50 y 40
        ok_cmp, cmp_res = s.comparar_permisos(50, 40)
        self.assertTrue(ok_cmp)
        assert isinstance(cmp_res, dict)
        self.assertEqual(cmp_res["union"], ["Consultar", "Desplegar", "Editar", "Reportar"])
        self.assertEqual(cmp_res["interseccion"], ["Consultar", "Editar"])
        self.assertEqual(cmp_res["diferencia_a_b"], ["Desplegar", "Reportar"])
        self.assertEqual(cmp_res["diferencia_simetrica"], ["Desplegar", "Reportar"])

        # 8: Retirar permiso
        ok_ret, _ = s.retirar_permiso(40, "Editar")
        self.assertTrue(ok_ret)
        self.assertNotIn("Editar", s.buscar_usuario(40)["permisos"])

        # 9: Departamento Desarrollo (10, 40, 50, 65)
        des = s.consultar_por_departamento("Desarrollo")
        self.assertEqual([uid for uid, _ in des], [10, 40, 50, 65])

        # 10 y 11: Eliminación sincronizada de 20 y recorrido inorden
        ok_del, _ = s.eliminar_usuario(20)
        self.assertTrue(ok_del)
        self.assertNotIn(20, s.usuarios)
        self.assertFalse(s.arbol.buscar(20))
        self.assertEqual(s.arbol.inorden(), [10, 25, 30, 40, 50, 60, 65, 70, 80, 90])

        # 12: Estadísticas
        stats = s.obtener_estadisticas()
        self.assertEqual(stats["total_usuarios_diccionario"], 10)
        self.assertEqual(stats["total_nodos_abb"], 10)
        self.assertEqual(
            stats["permisos_unicos"],
            ["Administrar", "Consultar", "Desplegar", "Editar", "Probar", "Reportar", "Resolver"],
        )


if __name__ == "__main__":
    unittest.main()
