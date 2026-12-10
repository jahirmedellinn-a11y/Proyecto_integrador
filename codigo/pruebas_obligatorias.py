"""Script de ejecución de las 12 pruebas obligatorias de TECHACCESS v1.0.

Permite correr de principio a fin los 12 escenarios solicitados en la
diapositiva 8, mostrando el resultado exacto obtenido para cada caso.
"""

from sistema_techaccess import SistemaTechAccess


def imprimir_cabecera(numero: int, descripcion: str) -> None:
    print(f"\n{'=' * 65}")
    print(f"PRUEBA {numero}: {descripcion}")
    print("-" * 65)


def ejecutar_pruebas_obligatorias() -> None:
    sistema = SistemaTechAccess(precargar=True)
    print("TECHACCESS v1.0 - EJECUCIÓN DE PRUEBAS OBLIGATORIAS")
    print(f"Registros iniciales cargados: {len(sistema.usuarios)}")
    print(f"Inorden inicial del ABB: {sistema.arbol.inorden()}")

    # 1. Buscar el usuario 70.
    imprimir_cabecera(1, "Buscar el usuario 70")
    u70 = sistema.buscar_usuario(70)
    print(f"Resultado: {u70}")

    # 2. Buscar el usuario 99, que no existe.
    imprimir_cabecera(2, "Buscar el usuario 99 (no existe)")
    u99 = sistema.buscar_usuario(99)
    print(
        "Resultado: Usuario 99 no encontrado."
        if u99 is None
        else f"Resultado: {u99}"
    )

    # 3. Registrar al usuario 65, Roberto, Desarrollo, con permisos Consultar y Editar.
    imprimir_cabecera(3, "Registrar usuario 65 (Roberto, Desarrollo, {Consultar, Editar})")
    ok, msg = sistema.registrar_usuario(65, "Roberto", "Desarrollo", {"Consultar", "Editar"})
    print(f"Estado: {ok} | Mensaje: {msg}")
    print(f"Verificación en diccionario: {sistema.buscar_usuario(65)}")
    print(f"Inorden actualizado: {sistema.arbol.inorden()}")

    # 4. Intentar registrar nuevamente el ID 50.
    imprimir_cabecera(4, "Intentar registrar nuevamente el ID 50")
    ok, msg = sistema.registrar_usuario(50, "Duplicado", "Calidad", {"Consultar"})
    print(f"Estado: {ok} | Mensaje: {msg}")

    # 5. Asignar el permiso Reportar al usuario 50.
    imprimir_cabecera(5, "Asignar el permiso 'Reportar' al usuario 50")
    ok, msg = sistema.asignar_permiso(50, "Reportar")
    print(f"Estado: {ok} | Mensaje: {msg}")
    print(f"Permisos actuales usuario 50: {sorted(sistema.buscar_usuario(50)['permisos'])}")

    # 6. Asignar nuevamente el permiso Consultar al usuario 50.
    imprimir_cabecera(6, "Asignar nuevamente el permiso 'Consultar' al usuario 50")
    ok, msg = sistema.asignar_permiso(50, "Consultar")
    print(f"Estado: {ok} | Mensaje: {msg}")
    print(f"Permisos actuales usuario 50: {sorted(sistema.buscar_usuario(50)['permisos'])}")

    # 7. Comparar los permisos de los usuarios 50 y 40 mediante las cuatro operaciones.
    imprimir_cabecera(7, "Comparar permisos de usuarios 50 y 40 (4 operaciones)")
    ok, comp = sistema.comparar_permisos(50, 40)
    assert ok and isinstance(comp, dict)
    print(f"Usuario 50 ({comp['usuario_a'][1]}): {comp['usuario_a'][2]}")
    print(f"Usuario 40 ({comp['usuario_b'][1]}): {comp['usuario_b'][2]}")
    print(f"Unión:                  {comp['union']}")
    print(f"Intersección:           {comp['interseccion']}")
    print(f"Diferencia (50 - 40):   {comp['diferencia_a_b']}")
    print(f"Diferencia (40 - 50):   {comp['diferencia_b_a']}")
    print(f"Diferencia simétrica:   {comp['diferencia_simetrica']}")

    # 8. Retirar el permiso Editar del usuario 40.
    imprimir_cabecera(8, "Retirar el permiso 'Editar' del usuario 40")
    ok, msg = sistema.retirar_permiso(40, "Editar")
    print(f"Estado: {ok} | Mensaje: {msg}")
    print(f"Permisos actuales usuario 40: {sorted(sistema.buscar_usuario(40)['permisos'])}")

    # 9. Mostrar los usuarios del departamento Desarrollo.
    imprimir_cabecera(9, "Mostrar los usuarios del departamento Desarrollo")
    depto_des = sistema.consultar_por_departamento("Desarrollo")
    for id_u, datos in depto_des:
        print(f"  ID {id_u}: {datos['nombre']} | Permisos: {sorted(datos['permisos'])}")

    # 10. Eliminar al usuario 20 del diccionario y del árbol.
    imprimir_cabecera(10, "Eliminar al usuario 20 del diccionario y del árbol")
    ok, msg = sistema.eliminar_usuario(20)
    print(f"Estado: {ok} | Mensaje: {msg}")
    print(f"¿Existe 20 en diccionario?: {sistema.buscar_usuario(20) is not None}")
    print(f"¿Existe 20 en ABB?:         {sistema.arbol.buscar(20)}")

    # 11. Mostrar el recorrido inorden final.
    imprimir_cabecera(11, "Mostrar el recorrido inorden final")
    rec = sistema.obtener_recorridos_arbol()
    print(f"Inorden final:     {rec['inorden']}")
    print(f"Preorden final:    {rec['preorden']}")
    print(f"Postorden final:   {rec['postorden']}")
    print(f"Por niveles final: {rec['por_niveles']}")

    # 12. Mostrar la cantidad de usuarios y todos los permisos únicos del sistema.
    imprimir_cabecera(12, "Mostrar cantidad de usuarios y todos los permisos únicos")
    stats = sistema.obtener_estadisticas()
    print(f"Cantidad de usuarios (dict): {stats['total_usuarios_diccionario']}")
    print(f"Cantidad de nodos (ABB):     {stats['total_nodos_abb']}")
    print(f"Permisos únicos ({stats['total_permisos_unicos']}): {stats['permisos_unicos']}")
    print(f"Usuarios por departamento:   {stats['usuarios_por_departamento']}")


if __name__ == "__main__":
    ejecutar_pruebas_obligatorias()
