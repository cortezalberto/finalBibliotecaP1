#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Biblioteca Escolar — Gestión de Catálogo y Préstamos
----------------------------------------------------
Requisitos:
- Menú con match/case
- Uso de funciones
- Diccionarios (catálogo: dict[str, int])
- Persistencia en archivos CSV: cargar al iniciar si existe y guardar al salir
- Importar/Exportar
- Validaciones robustas y mensajes claros
- Sin librerías externas

Python requerido: 3.10+ (por match/case)
"""

import csv
from pathlib import Path

# --------------------------
# Configuración por defecto
# --------------------------
DEFAULT_PATH = Path("catalogo.csv")


# --------------------------
# Utilidades y validaciones
# --------------------------
def _is_positive_int(texto):
    """True si texto representa un entero >= 0 (sin signo), False en otro caso."""
    if not texto.strip().isdigit():
        return False
    return True


def _is_strict_positive_int(texto):
    if not _is_positive_int(texto):
        return False
    return int(texto) > 0


def _normalize_title(titulo):
    """Normaliza espacios y recorta extremos. No cambia mayúsculas/minúsculas del usuario."""
    return " ".join(titulo.split()).strip()


def _find_key_case_insensitive(catalogo, titulo):
    """Devuelve la clave real del diccionario que coincide con el título (case-insensitive)."""
    buscado = titulo.casefold()
    for k in catalogo.keys():
        if k.casefold() == buscado:
            return k
    return None


def _leer_opcion(mensaje, opciones):
    """Lee una opción válida desde input según una lista de strings permitidos."""
    while True:
        op = input(mensaje).strip()
        if op in opciones:
            return op
        print(f"Opción inválida. Debe ser una de: {', '.join(opciones)}")


def _leer_titulo(prompt="Título: "):
    t = input(prompt).strip()
    t = _normalize_title(t)
    if t == "":
        print("Título inválido (no puede estar vacío).")
        return None
    return t


def _leer_entero_no_negativo(prompt):
    s = input(prompt).strip()
    if not _is_positive_int(s):
        print("Cantidad inválida. Debe ser un entero no negativo.")
        return None
    return int(s)


def _leer_entero_positivo(prompt):
    s = input(prompt).strip()
    if not _is_strict_positive_int(s):
        print("Cantidad inválida. Debe ser un entero positivo (> 0).")
        return None
    return int(s)


# --------------------------
# Persistencia CSV
# --------------------------
def cargar_catalogo(path):
    """
    Carga el catálogo desde path en formato CSV.
    Si el archivo no existe, devuelve {}.
    Regla: los títulos vacíos o con cantidades inválidas se omiten con aviso.
    """
    p = Path(path)
    if not p.exists():
        return {}

    catalogo = {}
    try:
        with p.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            # Se espera columnas: titulo, cantidad
            for row in reader:
                titulo = _normalize_title(str(row.get("titulo", "")))
                cantidad_raw = str(row.get("cantidad", "")).strip()
                if titulo == "":
                    print("[Aviso] Fila CSV con título vacío. Omitida.")
                    continue
                if not _is_positive_int(cantidad_raw):
                    print(f"[Aviso] Cantidad inválida en CSV para '{titulo}'. Omitida.")
                    continue
                catalogo[titulo] = int(cantidad_raw)
    except Exception as e:
        print(f"[Error] No se pudo leer CSV: {e}. Se devuelve catálogo vacío.")
        return {}

    return catalogo


def guardar_catalogo(catalogo, path):
    """Guarda el catálogo en formato CSV. Sobrescribe el archivo."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)

    try:
        with p.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["titulo", "cantidad"])
            writer.writeheader()
            for titulo, cantidad in catalogo.items():
                writer.writerow({"titulo": titulo, "cantidad": cantidad})
        print(f"[OK] Catálogo guardado en {p} (CSV).")
    except Exception as e:
        print(f"[Error] No se pudo guardar CSV: {e}")


def importar_catalogo(path, modo, catalogo):
    """
    Importa un catálogo desde archivo CSV y lo combina con el catálogo actual.
    - modo='replace': reemplaza completamente el catálogo actual.
    - modo='merge': combina; si un título ya existe, mantiene el valor existente.
    """
    nuevo = cargar_catalogo(path)
    if modo == "replace":
        print("[OK] Catálogo reemplazado por el importado.")
        return nuevo

    # merge
    resultado = dict(catalogo)
    conflictos = []
    for t_nuevo, c_nuevo in nuevo.items():
        existente_key = _find_key_case_insensitive(resultado, t_nuevo)
        if existente_key is None:
            resultado[t_nuevo] = c_nuevo
        else:
            conflictos.append((existente_key, resultado[existente_key], c_nuevo))

    if conflictos:
        print("\nSe detectaron conflictos en MERGE (títulos ya existentes).")
        print("Política por defecto: mantener el valor existente (ignorar el importado).")
        print("Conflictos encontrados:")
        for k, c_old, c_new in conflictos:
            print(f" - '{k}': actual={c_old}, importado={c_new} -> se mantiene {c_old}")

    print("[OK] Importación MERGE realizada.")
    return resultado


def exportar_catalogo(catalogo, path):
    guardar_catalogo(catalogo, path)


# --------------------------
# Operaciones de negocio
# --------------------------
def agregar_titulo(catalogo, titulo, cantidad):
    if titulo.strip() == "" or cantidad < 0:
        return False
    existente_key = _find_key_case_insensitive(catalogo, titulo)
    if existente_key is not None:
        print(f"El título ya existe como '{existente_key}'. No se agregará duplicado.")
        return False
    catalogo[_normalize_title(titulo)] = cantidad
    return True


def consultar(catalogo, titulo):
    k = _find_key_case_insensitive(catalogo, titulo)
    if k is None:
        return None
    return catalogo[k]


def prestar(catalogo, titulo, cantidad):
    if cantidad <= 0:
        print("Cantidad de préstamo inválida (debe ser > 0).")
        return False
    k = _find_key_case_insensitive(catalogo, titulo)
    if k is None:
        print("No existe el título en el catálogo.")
        return False
    disponible = catalogo[k]
    if cantidad > disponible:
        print(f"No se puede prestar {cantidad}. Disponibles: {disponible}.")
        return False
    catalogo[k] = disponible - cantidad
    return True


def devolver(catalogo, titulo, cantidad):
    if cantidad <= 0:
        print("Cantidad de devolución inválida (debe ser > 0).")
        return False
    k = _find_key_case_insensitive(catalogo, titulo)
    if k is None:
        print("No existe el título en el catálogo.")
        return False
    catalogo[k] = catalogo[k] + cantidad
    return True


def listar_agotados(catalogo):
    return [t for t, c in catalogo.items() if c == 0]


def mostrar_catalogo(catalogo):
    if not catalogo:
        print("(Catálogo vacío)")
        return
    print("\nCatálogo de títulos:")
    print("-" * 40)
    for titulo in sorted(catalogo.keys(), key=lambda s: s.casefold()):
        print(f"{titulo} — {catalogo[titulo]} ejemplar(es)")


# --------------------------
# Menú interactivo (match/case)
# --------------------------
def menu():
    path_actual = DEFAULT_PATH

    # Si existe el archivo por defecto, cargamos
    catalogo = cargar_catalogo(path_actual)

    while True:
        print("\n=== Biblioteca Escolar — Menú ===")
        print("1) Mostrar catálogo")
        print("2) Consultar disponibilidad")
        print("3) Listar agotados")
        print("4) Agregar título")
        print("5) Prestar")
        print("6) Devolver")
        print("7) Importar (replace/merge)")
        print("8) Exportar")
        print("9) Configurar ruta por defecto")
        print("0) Salir (guardando)")
        opcion = input("Opción: ").strip()

        match opcion:
            case "1":
                mostrar_catalogo(catalogo)

            case "2":
                t = _leer_titulo("Título a consultar: ")
                if t is None:
                    continue
                cant = consultar(catalogo, t)
                if cant is None:
                    print("No se encontró el título.")
                else:
                    print(f"Disponibles de '{_find_key_case_insensitive(catalogo, t)}': {cant}")

            case "3":
                agotados = listar_agotados(catalogo)
                if not agotados:
                    print("No hay títulos agotados.")
                else:
                    print("Títulos agotados:")
                    for t in agotados:
                        print(f" - {t}")

            case "4":
                t = _leer_titulo("Título a agregar: ")
                if t is None:
                    continue
                c = _leer_entero_no_negativo("Cantidad inicial (>= 0): ")
                if c is None:
                    continue
                if agregar_titulo(catalogo, t, c):
                    print("Título agregado correctamente.")
                else:
                    print("No se pudo agregar el título.")

            case "5":
                t = _leer_titulo("Título a prestar: ")
                if t is None:
                    continue
                c = _leer_entero_positivo("Cantidad a prestar (> 0): ")
                if c is None:
                    continue
                if prestar(catalogo, t, c):
                    print("Préstamo registrado.")
                else:
                    print("No se pudo realizar el préstamo.")

            case "6":
                t = _leer_titulo("Título a devolver: ")
                if t is None:
                    continue
                c = _leer_entero_positivo("Cantidad a devolver (> 0): ")
                if c is None:
                    continue
                if devolver(catalogo, t, c):
                    print("Devolución registrada.")
                else:
                    print("No se pudo registrar la devolución.")

            case "7":
                ruta = input("Ruta del archivo CSV a importar: ").strip()
                if ruta == "":
                    print("Ruta inválida.")
                    continue
                modo = input("Modo ('replace' para reemplazar, 'merge' para combinar): ").strip().lower()
                if modo not in {"replace", "merge"}:
                    print("Modo inválido.")
                    continue
                catalogo = importar_catalogo(ruta, modo, catalogo)

            case "8":
                ruta = input("Ruta destino de exportación CSV: ").strip()
                if ruta == "":
                    print("Ruta inválida.")
                    continue
                exportar_catalogo(catalogo, ruta)

            case "9":
                nuevo_path = input("Nueva ruta por defecto (Enter para mantener actual): ").strip()
                if nuevo_path != "":
                    path_actual = Path(nuevo_path)
                    print(f"[OK] Ruta actualizada: {path_actual}")

            case "0":
                guardar_catalogo(catalogo, path_actual)
                print("¡Hasta luego!")
                break

            case _:
                print("Opción inválida.")

def main():
    try:
        menu()
    except KeyboardInterrupt:
        print("\nInterrupción por teclado. Saliendo…")

if __name__ == "__main__":
    main()