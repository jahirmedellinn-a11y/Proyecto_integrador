"""Datos iniciales precargados para el sistema TechAccess v1.0.

El orden de los identificadores (50, 30, 70, 20, 40, 60, 80, 10, 25, 90)
se conserva exactamente como en la especificación para construir un ABB balanceado.

Nota: En la tabla de la diapositiva 4, Ana (50), Carlos (30) y María (70)
tenían campos en blanco. Para Ana (50) se tomaron los valores indicados en la
diapositiva 5 ("Desarrollo" y {"Consultar", "Editar", "Desplegar"}). Para
Carlos (30) y María (70) se asignaron departamentos y permisos consistentes con
el resto de la empresa.
"""

USUARIOS_INICIALES: list[tuple[int, str, str, set[str]]] = [
    (50, "Ana", "Desarrollo", {"Consultar", "Editar", "Desplegar"}),
    (30, "Carlos", "Administración", {"Consultar", "Administrar"}),
    (70, "María", "Soporte", {"Consultar", "Resolver"}),
    (20, "Luis", "Calidad", {"Consultar", "Probar"}),
    (40, "Sofía", "Desarrollo", {"Consultar", "Editar"}),
    (60, "Pedro", "Soporte", {"Consultar", "Resolver", "Reportar"}),
    (80, "Laura", "Calidad", {"Consultar", "Probar", "Reportar"}),
    (10, "Diego", "Desarrollo", {"Consultar", "Desplegar"}),
    (25, "Elena", "Administración", {"Consultar", "Administrar"}),
    (90, "Pablo", "Soporte", {"Consultar", "Resolver"}),
]
