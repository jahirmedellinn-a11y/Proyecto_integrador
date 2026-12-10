"""Interfaz de consola para TECHACCESS v1.0.

Implementa el menú funcional de 13 opciones especificado en la Fase 5.
"""

from typing import Any

from sistema_techaccess import SistemaTechAccess


def leer_entero(mensaje: str) -> int:
    """Solicita un número entero positivo válido al usuario."""
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
            if valor <= 0:
                print("  [!] Ingresa un número entero positivo mayor a 0.")
                continue
            return valor
        except ValueError:
            print("  [!] Entrada inválida. Debes ingresar un número entero.")


def leer_texto_no_vacio(mensaje: str) -> str:
    """Solicita un texto no vacío al usuario."""
    while True:
        entrada = input(mensaje).strip()
        if entrada:
            return entrada
        print("  [!] Este campo no puede estar vacío.")


def imprimir_usuario(id_usuario: int, datos: dict[str, Any]) -> None:
    """Muestra la ficha de un usuario en formato legible."""
    permisos = ", ".join(sorted(datos["permisos"])) if datos["permisos"] else "Sin permisos"
    print(
        f"  ID: {id_usuario:>3} | Nombre: {datos['nombre']:<12} | "
        f"Depto: {datos['departamento']:<15} | Permisos: {{{permisos}}}"
    )


def mostrar_menu() -> None:
    """Imprime el menú principal de TECHACCESS v1.0."""
    print("\n" + "=" * 62)
    print("                     TECHACCESS v1.0")
    print("       Sistema de administración de usuarios y permisos")
    print("=" * 62)
    print("  1. Registrar usuario")
    print("  2. Buscar usuario")
    print("  3. Actualizar usuario")
    print("  4. Eliminar usuario")
    print("  5. Asignar permiso")
    print("  6. Retirar permiso")
    print("  7. Verificar permiso")
    print("  8. Comparar permisos de usuarios")
    print("  9. Mostrar usuarios de departamentos")
    print(" 10. Mostrar usuarios ordenados por ID")
    print(" 11. Mostrar recorridos de árbol")
    print(" 12. Mostrar estadísticas del sistema")
    print(" 13. Salir")
    print("=" * 62)


def ejecutar_aplicacion() -> None:
    """Bucle principal del menú interactivo."""
    sistema = SistemaTechAccess(precargar=True)
    print("\n[Sistema iniciado con los 10 registros académicos precargados]")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-13): ").strip()

        if opcion == "1":
            print("\n--- 1. Registrar usuario ---")
            id_u = leer_entero("ID de usuario: ")
            nombre = leer_texto_no_vacio("Nombre: ")
            depto = leer_texto_no_vacio(
                "Departamento (Desarrollo/Soporte/Administración/Calidad): "
            )
            permisos_raw = input("Permisos iniciales separados por coma (opcional): ").strip()
            permisos = [p.strip() for p in permisos_raw.split(",") if p.strip()]
            _, msg = sistema.registrar_usuario(id_u, nombre, depto, permisos)
            print(f"  -> {msg}")

        elif opcion == "2":
            print("\n--- 2. Buscar usuario ---")
            id_u = leer_entero("ID de usuario a buscar: ")
            datos = sistema.buscar_usuario(id_u)
            if datos is None:
                print(f"  -> Usuario con ID {id_u} no encontrado.")
            else:
                imprimir_usuario(id_u, datos)

        elif opcion == "3":
            print("\n--- 3. Actualizar usuario ---")
            id_u = leer_entero("ID de usuario a actualizar: ")
            if sistema.buscar_usuario(id_u) is None:
                print(f"  -> No existe ningún usuario con el ID {id_u}.")
                continue
            nuevo_nombre = input("Nuevo nombre (deja vacío para conservar actual): ")
            nuevo_depto = input("Nuevo departamento (deja vacío para conservar actual): ")
            _, msg = sistema.actualizar_usuario(id_u, nuevo_nombre, nuevo_depto)
            print(f"  -> {msg}")

        elif opcion == "4":
            print("\n--- 4. Eliminar usuario ---")
            id_u = leer_entero("ID de usuario a eliminar: ")
            _, msg = sistema.eliminar_usuario(id_u)
            print(f"  -> {msg}")

        elif opcion == "5":
            print("\n--- 5. Asignar permiso ---")
            id_u = leer_entero("ID de usuario: ")
            permiso = leer_texto_no_vacio("Permiso a asignar: ")
            _, msg = sistema.asignar_permiso(id_u, permiso)
            print(f"  -> {msg}")

        elif opcion == "6":
            print("\n--- 6. Retirar permiso ---")
            id_u = leer_entero("ID de usuario: ")
            permiso = leer_texto_no_vacio("Permiso a retirar: ")
            _, msg = sistema.retirar_permiso(id_u, permiso)
            print(f"  -> {msg}")

        elif opcion == "7":
            print("\n--- 7. Verificar permiso ---")
            id_u = leer_entero("ID de usuario: ")
            permiso = leer_texto_no_vacio("Permiso a verificar: ")
            _, _, msg = sistema.verificar_permiso(id_u, permiso)
            print(f"  -> {msg}")

        elif opcion == "8":
            print("\n--- 8. Comparar permisos de usuarios ---")
            id_a = leer_entero("ID del primer usuario (A): ")
            id_b = leer_entero("ID del segundo usuario (B): ")
            ok, res = sistema.comparar_permisos(id_a, id_b)
            if not ok:
                print(f"  -> {res}")
            else:
                assert isinstance(res, dict)
                ua = res["usuario_a"]
                ub = res["usuario_b"]
                print(f"  Usuario A ({ua[0]} - {ua[1]}): {set(ua[2]) or '{}'}")
                print(f"  Usuario B ({ub[0]} - {ub[1]}): {set(ub[2]) or '{}'}")
                print(f"  • Unión (todos):                {res['union']}")
                print(f"  • Intersección (compartidos):   {res['interseccion']}")
                print(f"  • Diferencia (solo A):          {res['diferencia_a_b']}")
                print(f"  • Diferencia (solo B):          {res['diferencia_b_a']}")
                print(f"  • Diferencia simétrica (únicos):{res['diferencia_simetrica']}")

        elif opcion == "9":
            print("\n--- 9. Mostrar usuarios por departamento ---")
            depto = leer_texto_no_vacio("Departamento a consultar: ")
            encontrados = sistema.consultar_por_departamento(depto)
            if not encontrados:
                print(f"  -> No hay usuarios registrados en el departamento '{depto}'.")
            else:
                print(f"  Usuarios en '{depto}' ({len(encontrados)}):")
                for id_u, datos in encontrados:
                    imprimir_usuario(id_u, datos)

        elif opcion == "10":
            print("\n--- 10. Usuarios ordenados por ID (Recorrido Inorden ABB) ---")
            usuarios = sistema.obtener_usuarios_ordenados()
            if not usuarios:
                print("  -> No hay usuarios registrados.")
            else:
                for id_u, datos in usuarios:
                    imprimir_usuario(id_u, datos)

        elif opcion == "11":
            print("\n--- 11. Recorridos del Árbol Binario de Búsqueda ---")
            rec = sistema.obtener_recorridos_arbol()
            print(f"  • Preorden:    {rec['preorden']}")
            print(f"  • Inorden:     {rec['inorden']}")
            print(f"  • Postorden:   {rec['postorden']}")
            print(f"  • Por niveles: {rec['por_niveles']}")

        elif opcion == "12":
            print("\n--- 12. Estadísticas del sistema ---")
            stats = sistema.obtener_estadisticas()
            print(f"  • Total de usuarios (Diccionario): {stats['total_usuarios_diccionario']}")
            print(f"  • Total de nodos (ABB):            {stats['total_nodos_abb']}")
            print(f"  • Altura del ABB:                  {stats['altura_abb']}")
            print(
                f"  • Permisos únicos ({stats['total_permisos_unicos']}): "
                f"{stats['permisos_unicos']}"
            )
            print("  • Usuarios por departamento:")
            for depto, cantidad in stats["usuarios_por_departamento"].items():
                print(f"      - {depto}: {cantidad}")

        elif opcion == "13":
            print("\nSaliendo de TECHACCESS v1.0. ¡Hasta pronto!")
            break

        else:
            print("  [!] Opción no válida. Elige un número del 1 al 13.")


if __name__ == "__main__":
    ejecutar_aplicacion()
