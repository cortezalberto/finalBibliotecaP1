# Biblioteca Escolar - Sistema de Gestión de Catálogo y Préstamos

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

## 📚 Contexto de Dominio

### Problema de Negocio

Las bibliotecas escolares enfrentan desafíos significativos en la gestión manual de sus inventarios de libros y el control de préstamos. Los métodos tradicionales basados en papel presentan múltiples inconvenientes:

- **Pérdida de información**: Registros físicos susceptibles a deterioro o extravío
- **Consultas lentas**: Búsqueda manual de disponibilidad de títulos
- **Control de inventario deficiente**: Dificultad para identificar libros agotados o faltantes
- **Errores humanos**: Cálculos manuales de préstamos y devoluciones propensos a equivocaciones
- **Falta de trazabilidad**: Imposibilidad de generar reportes o estadísticas

### Solución Propuesta

**Biblioteca Escolar** es un sistema de gestión diseñado específicamente para bibliotecas de instituciones educativas que permite:

1. **Centralización del catálogo**: Base de datos única y persistente de todos los títulos disponibles
2. **Gestión automatizada de préstamos**: Control preciso de cantidades prestadas y disponibles
3. **Consultas instantáneas**: Verificación inmediata de disponibilidad de títulos
4. **Reportes útiles**: Identificación rápida de títulos agotados que requieren reposición
5. **Importación/Exportación**: Integración con otros sistemas y respaldo de información
6. **Interfaz intuitiva**: Menú interactivo fácil de usar para personal no técnico

### Usuarios Objetivo

- Bibliotecarios escolares
- Personal administrativo de instituciones educativas
- Coordinadores de recursos académicos
- Auxiliares de biblioteca

---

## 🎯 Características Principales

### ✅ Funcionalidades Implementadas

- **Gestión de Catálogo**
  - Agregar nuevos títulos con cantidad inicial
  - Consultar disponibilidad de títulos específicos
  - Visualizar catálogo completo ordenado alfabéticamente
  - Identificar títulos agotados (cantidad = 0)

- **Control de Préstamos**
  - Registrar préstamos con validación de disponibilidad
  - Procesar devoluciones
  - Actualización automática de cantidades

- **Persistencia de Datos**
  - Carga automática al iniciar (si existe `catalogo.csv`)
  - Guardado automático al salir
  - Formato CSV estándar para interoperabilidad

- **Importación/Exportación**
  - Importar catálogos desde archivos CSV externos
  - Modo `replace`: Reemplazar catálogo completo
  - Modo `merge`: Combinar manteniendo datos existentes en conflictos
  - Exportar catálogo a cualquier ubicación

- **Validaciones Robustas**
  - Búsqueda case-insensitive (ignora mayúsculas/minúsculas)
  - Normalización de espacios en títulos
  - Validación de cantidades (enteros no negativos)
  - Prevención de duplicados
  - Mensajes de error claros y específicos

---

## 🚀 Inicio Rápido

### Requisitos del Sistema

- **Python 3.10 o superior** (requerido para sintaxis `match/case`)
- Sistema operativo: Windows, Linux o macOS
- No requiere librerías externas

### Instalación

1. **Clonar o descargar el repositorio**
   ```bash
   git clone <repository-url>
   cd Biblioteca
   ```

2. **Activar el entorno virtual (opcional pero recomendado)**
   ```bash
   # Windows
   .venv\Scripts\activate

   # Linux/macOS
   source .venv/bin/activate
   ```

3. **Ejecutar la aplicación**
   ```bash
   python main.py
   ```

### Ejecución Directa

```bash
python main.py
```

Al iniciar, el sistema:
- Busca el archivo `catalogo.csv` en el directorio actual
- Si existe, carga los datos automáticamente
- Si no existe, inicia con un catálogo vacío
- Muestra el menú principal

---

## 📖 Guía de Uso

### Menú Principal

```
=== Biblioteca Escolar — Menú ===
1) Mostrar catálogo
2) Consultar disponibilidad
3) Listar agotados
4) Agregar título
5) Prestar
6) Devolver
7) Importar (replace/merge)
8) Exportar
9) Configurar ruta por defecto
0) Salir (guardando)
```

### Casos de Uso Detallados

#### 1. Mostrar Catálogo Completo

**Opción:** `1`

Muestra todos los títulos ordenados alfabéticamente con sus cantidades disponibles.

**Ejemplo de salida:**
```
Catálogo de títulos:
----------------------------------------
Cien Años de Soledad — 3 ejemplar(es)
Don Quijote de la Mancha — 5 ejemplar(es)
El Principito — 0 ejemplar(es)
```

---

#### 2. Consultar Disponibilidad de un Título

**Opción:** `2`

Verifica cuántos ejemplares están disponibles de un título específico.

**Flujo:**
```
Opción: 2
Título a consultar: don quijote
Disponibles de 'Don Quijote de la Mancha': 5
```

**Nota:** La búsqueda es **case-insensitive** (ignora mayúsculas/minúsculas).

---

#### 3. Listar Títulos Agotados

**Opción:** `3`

Identifica todos los títulos con cantidad = 0, útil para planificar reposiciones.

**Ejemplo:**
```
Títulos agotados:
 - El Principito
 - Crónica de una Muerte Anunciada
```

---

#### 4. Agregar Nuevo Título

**Opción:** `4`

Incorpora un nuevo libro al catálogo con su cantidad inicial.

**Flujo:**
```
Opción: 4
Título a agregar: Rayuela
Cantidad inicial (>= 0): 10
Título agregado correctamente.
```

**Validaciones:**
- No permite títulos vacíos
- No permite cantidades negativas
- Previene duplicados (case-insensitive)

**Ejemplo de duplicado:**
```
Título a agregar: don quijote
Cantidad inicial (>= 0): 2
El título ya existe como 'Don Quijote de la Mancha'. No se agregará duplicado.
```

---

#### 5. Registrar Préstamo

**Opción:** `5`

Registra el préstamo de ejemplares, decrementando la cantidad disponible.

**Flujo exitoso:**
```
Opción: 5
Título a prestar: Cien Años de Soledad
Cantidad a prestar (> 0): 2
Préstamo registrado.
```

**Validaciones:**
- Verifica que el título exista
- Valida que haya suficientes ejemplares disponibles
- Cantidad debe ser > 0

**Ejemplo de préstamo rechazado:**
```
Título a prestar: El Principito
Cantidad a prestar (> 0): 1
No se puede prestar 1. Disponibles: 0.
```

---

#### 6. Registrar Devolución

**Opción:** `6`

Procesa la devolución de ejemplares, incrementando la cantidad disponible.

**Flujo:**
```
Opción: 6
Título a devolver: El Principito
Cantidad a devolver (> 0): 2
Devolución registrada.
```

**Validaciones:**
- Verifica que el título exista en el catálogo
- Cantidad debe ser > 0
- No valida si la devolución excede préstamos previos (diseño simplificado)

---

#### 7. Importar Catálogo desde CSV

**Opción:** `7`

Carga datos desde un archivo CSV externo con dos modos de operación.

**Modo REPLACE (Reemplazar):**
```
Opción: 7
Ruta del archivo CSV a importar: backup_2024.csv
Modo ('replace' para reemplazar, 'merge' para combinar): replace
[OK] Catálogo reemplazado por el importado.
[OK] Catálogo guardado en catalogo.csv (CSV).
```
- Descarta completamente el catálogo actual
- Lo reemplaza con los datos del archivo importado

**Modo MERGE (Combinar):**
```
Opción: 7
Ruta del archivo CSV a importar: nuevos_libros.csv
Modo ('replace' para reemplazar, 'merge' para combinar): merge

Se detectaron conflictos en MERGE (títulos ya existentes).
Política por defecto: mantener el valor existente (ignorar el importado).
Conflictos encontrados:
 - 'Don Quijote de la Mancha': actual=5, importado=3 -> se mantiene 5

[OK] Importación MERGE realizada.
```
- Agrega títulos nuevos del archivo importado
- Para títulos existentes: **mantiene el valor actual** (no sobrescribe)
- Reporta todos los conflictos detectados

---

#### 8. Exportar Catálogo a CSV

**Opción:** `8`

Guarda el catálogo actual en un archivo CSV específico.

**Flujo:**
```
Opción: 8
Ruta destino de exportación CSV: respaldo_2024_10_04.csv
[OK] Catálogo guardado en respaldo_2024_10_04.csv (CSV).
```

**Usos:**
- Crear respaldos periódicos
- Compartir catálogo con otras bibliotecas
- Generar archivos para importación futura

---

#### 9. Configurar Ruta por Defecto

**Opción:** `9`

Cambia la ubicación del archivo CSV que se usa al guardar/cargar automáticamente.

**Flujo:**
```
Opción: 9
Nueva ruta por defecto (Enter para mantener actual): biblioteca_2024.csv
[OK] Ruta actualizada: biblioteca_2024.csv
```

**Comportamiento:**
- Al salir (opción 0), guardará en esta nueva ruta
- Útil para trabajar con múltiples bibliotecas o períodos

---

#### 0. Salir del Sistema

**Opción:** `0`

Guarda automáticamente el catálogo y cierra la aplicación.

**Flujo:**
```
Opción: 0
[OK] Catálogo guardado en catalogo.csv (CSV).
¡Hasta luego!
```

**Nota:** También se puede salir con `Ctrl+C`, mostrando:
```
Interrupción por teclado. Saliendo…
```

---

## 🗂️ Formato de Datos (CSV)

### Estructura del Archivo

El archivo `catalogo.csv` utiliza formato CSV estándar:

```csv
titulo,cantidad
Don Quijote de la Mancha,5
Cien Años de Soledad,3
El Principito,0
Rayuela,10
```

### Especificaciones

| Campo      | Tipo    | Descripción                          | Restricciones           |
|------------|---------|--------------------------------------|-------------------------|
| `titulo`   | String  | Nombre del libro                     | No vacío                |
| `cantidad` | Integer | Ejemplares disponibles               | >= 0 (no negativo)      |

### Codificación

- **Encoding:** UTF-8
- **Newline:** Universal (`\n` o `\r\n`)
- **Delimitador:** Coma (`,`)

### Manejo de Errores en CSV

Cuando se carga un archivo CSV con datos inválidos:

```csv
titulo,cantidad
Don Quijote,5
,3                    ← Título vacío
El Principito,abc     ← Cantidad inválida
Rayuela,10
```

**Salida:**
```
[Aviso] Fila CSV con título vacío. Omitida.
[Aviso] Cantidad inválida en CSV para 'El Principito'. Omitida.
```

El sistema **continúa ejecutándose** cargando solo las filas válidas.

---

## 🏗️ Arquitectura Técnica

### Estructura del Código

El archivo `main.py` está organizado en **4 secciones funcionales**:

```
main.py (362 líneas)
│
├── Configuración (líneas 20-24)
│   └── DEFAULT_PATH: Path("catalogo.csv")
│
├── Utilidades y Validaciones (líneas 27-89)
│   ├── _is_positive_int(texto) → bool
│   ├── _is_strict_positive_int(texto) → bool
│   ├── _normalize_title(titulo) → str
│   ├── _find_key_case_insensitive(catalogo, titulo) → str|None
│   ├── _leer_opcion(mensaje, opciones) → str
│   ├── _leer_titulo(prompt) → str|None
│   ├── _leer_entero_no_negativo(prompt) → int|None
│   └── _leer_entero_positivo(prompt) → int|None
│
├── Persistencia CSV (líneas 91-176)
│   ├── cargar_catalogo(path) → dict[str, int]
│   ├── guardar_catalogo(catalogo, path) → None
│   ├── importar_catalogo(path, modo, catalogo) → dict[str, int]
│   └── exportar_catalogo(catalogo, path) → None
│
├── Operaciones de Negocio (líneas 178-239)
│   ├── agregar_titulo(catalogo, titulo, cantidad) → bool
│   ├── consultar(catalogo, titulo) → int|None
│   ├── prestar(catalogo, titulo, cantidad) → bool
│   ├── devolver(catalogo, titulo, cantidad) → bool
│   ├── listar_agotados(catalogo) → list[str]
│   └── mostrar_catalogo(catalogo) → None
│
└── Menú Interactivo (líneas 241-362)
    ├── menu() → None
    └── main() → None
```

### Modelo de Datos

**Estructura principal:**
```python
catalogo: dict[str, int]
```

**Ejemplo:**
```python
{
    "Don Quijote de la Mancha": 5,
    "Cien Años de Soledad": 3,
    "El Principito": 0,
    "Rayuela": 10
}
```

**Invariantes:**
- Las claves (títulos) nunca están vacías
- Los valores (cantidades) siempre son >= 0
- No existen duplicados case-insensitive

---

## 🔧 Documentación de Funciones

### Módulo: Utilidades y Validaciones

#### `_is_positive_int(texto: str) -> bool`

Verifica si un string representa un entero no negativo (>= 0).

**Parámetros:**
- `texto`: String a validar

**Retorna:**
- `True` si el texto es un entero >= 0
- `False` en caso contrario

**Ejemplos:**
```python
_is_positive_int("42")    # True
_is_positive_int("0")     # True
_is_positive_int("-5")    # False
_is_positive_int("abc")   # False
_is_positive_int("3.14")  # False
```

---

#### `_is_strict_positive_int(texto: str) -> bool`

Verifica si un string representa un entero estrictamente positivo (> 0).

**Parámetros:**
- `texto`: String a validar

**Retorna:**
- `True` si el texto es un entero > 0
- `False` en caso contrario

**Ejemplos:**
```python
_is_strict_positive_int("42")  # True
_is_strict_positive_int("0")   # False
_is_strict_positive_int("-5")  # False
```

---

#### `_normalize_title(titulo: str) -> str`

Normaliza un título colapsando espacios múltiples y eliminando espacios en extremos.

**Parámetros:**
- `titulo`: Título a normalizar

**Retorna:**
- Título normalizado

**Comportamiento:**
- Colapsa múltiples espacios en uno solo
- Elimina espacios al inicio y final
- **No modifica mayúsculas/minúsculas**

**Ejemplos:**
```python
_normalize_title("  Don   Quijote  ")     # "Don Quijote"
_normalize_title("El\nPrincipito")        # "El Principito"
_normalize_title("   ")                   # ""
```

---

#### `_find_key_case_insensitive(catalogo: dict, titulo: str) -> str | None`

Busca una clave en el diccionario ignorando mayúsculas/minúsculas.

**Parámetros:**
- `catalogo`: Diccionario donde buscar
- `titulo`: Título a buscar

**Retorna:**
- La clave real del diccionario si se encuentra
- `None` si no existe

**Ejemplos:**
```python
catalogo = {"Don Quijote": 5, "El Principito": 3}

_find_key_case_insensitive(catalogo, "don quijote")    # "Don Quijote"
_find_key_case_insensitive(catalogo, "DON QUIJOTE")    # "Don Quijote"
_find_key_case_insensitive(catalogo, "Rayuela")        # None
```

---

#### `_leer_titulo(prompt: str = "Título: ") -> str | None`

Lee y valida un título desde input del usuario.

**Parámetros:**
- `prompt`: Mensaje a mostrar (opcional)

**Retorna:**
- Título normalizado si es válido
- `None` si el título está vacío

**Comportamiento:**
- Normaliza automáticamente el título
- Muestra error si está vacío

**Ejemplo de uso:**
```python
titulo = _leer_titulo("Ingrese el libro: ")
if titulo is None:
    continue  # Título inválido
```

---

#### `_leer_entero_no_negativo(prompt: str) -> int | None`

Lee y valida un entero >= 0 desde input del usuario.

**Parámetros:**
- `prompt`: Mensaje a mostrar

**Retorna:**
- Entero validado (>= 0)
- `None` si la entrada es inválida

**Ejemplo de uso:**
```python
cantidad = _leer_entero_no_negativo("Cantidad: ")
if cantidad is None:
    continue  # Entrada inválida
```

---

#### `_leer_entero_positivo(prompt: str) -> int | None`

Lee y valida un entero > 0 desde input del usuario.

**Parámetros:**
- `prompt`: Mensaje a mostrar

**Retorna:**
- Entero validado (> 0)
- `None` si la entrada es inválida

---

### Módulo: Persistencia CSV

#### `cargar_catalogo(path: str | Path) -> dict[str, int]`

Carga el catálogo desde un archivo CSV.

**Parámetros:**
- `path`: Ruta del archivo CSV

**Retorna:**
- Diccionario con el catálogo cargado
- `{}` (diccionario vacío) si el archivo no existe

**Comportamiento:**
- Espera columnas: `titulo`, `cantidad`
- Omite filas con títulos vacíos (con aviso)
- Omite filas con cantidades inválidas (con aviso)
- En caso de error crítico, retorna `{}` y muestra mensaje

**Manejo de errores:**
```python
# Si el archivo no existe:
return {}

# Si hay filas inválidas:
print("[Aviso] Fila CSV con título vacío. Omitida.")
print("[Aviso] Cantidad inválida en CSV para 'X'. Omitida.")

# Si hay error de lectura:
print("[Error] No se pudo leer CSV: {error}. Se devuelve catálogo vacío.")
return {}
```

---

#### `guardar_catalogo(catalogo: dict[str, int], path: str | Path) -> None`

Guarda el catálogo en un archivo CSV.

**Parámetros:**
- `catalogo`: Diccionario a guardar
- `path`: Ruta destino del archivo

**Comportamiento:**
- Sobrescribe el archivo si existe
- Crea directorios padres si no existen
- Codificación UTF-8
- Muestra mensaje de confirmación o error

**Ejemplo:**
```python
guardar_catalogo(catalogo, "respaldo.csv")
# Output: [OK] Catálogo guardado en respaldo.csv (CSV).
```

---

#### `importar_catalogo(path: str | Path, modo: str, catalogo: dict[str, int]) -> dict[str, int]`

Importa un catálogo desde CSV con estrategias de merge.

**Parámetros:**
- `path`: Ruta del archivo a importar
- `modo`: `"replace"` o `"merge"`
- `catalogo`: Catálogo actual

**Retorna:**
- Nuevo diccionario resultante

**Modos de operación:**

**REPLACE:**
- Descarta completamente el catálogo actual
- Retorna el catálogo importado

**MERGE:**
- Agrega títulos nuevos del archivo importado
- Para conflictos: **mantiene el valor existente**
- Reporta todos los conflictos detectados

**Ejemplo de conflicto:**
```python
# Catálogo actual:
{"Don Quijote": 5}

# Archivo importado:
titulo,cantidad
Don Quijote,3
Rayuela,10

# Resultado MERGE:
{"Don Quijote": 5, "Rayuela": 10}
# Output: Se mantiene Don Quijote=5 (ignora importado=3)
```

---

#### `exportar_catalogo(catalogo: dict[str, int], path: str | Path) -> None`

Exporta el catálogo a un archivo CSV (wrapper de `guardar_catalogo`).

**Parámetros:**
- `catalogo`: Diccionario a exportar
- `path`: Ruta destino

---

### Módulo: Operaciones de Negocio

#### `agregar_titulo(catalogo: dict[str, int], titulo: str, cantidad: int) -> bool`

Agrega un nuevo título al catálogo.

**Parámetros:**
- `catalogo`: Diccionario del catálogo (se modifica in-place)
- `titulo`: Nombre del libro
- `cantidad`: Cantidad inicial (>= 0)

**Retorna:**
- `True` si se agregó exitosamente
- `False` si falló (título vacío, cantidad negativa, o duplicado)

**Validaciones:**
- Título no puede estar vacío
- Cantidad debe ser >= 0
- No permite duplicados (case-insensitive)

**Efectos secundarios:**
- Modifica el diccionario `catalogo`
- Imprime mensajes de error si aplica

**Ejemplo:**
```python
catalogo = {}
agregar_titulo(catalogo, "Don Quijote", 5)  # True
agregar_titulo(catalogo, "don quijote", 3)  # False (duplicado)
# Output: El título ya existe como 'Don Quijote'. No se agregará duplicado.
```

---

#### `consultar(catalogo: dict[str, int], titulo: str) -> int | None`

Consulta la cantidad disponible de un título.

**Parámetros:**
- `catalogo`: Diccionario del catálogo
- `titulo`: Título a buscar (case-insensitive)

**Retorna:**
- Cantidad disponible (int >= 0)
- `None` si el título no existe

**Ejemplo:**
```python
catalogo = {"Don Quijote": 5}
consultar(catalogo, "don quijote")  # 5
consultar(catalogo, "Rayuela")      # None
```

---

#### `prestar(catalogo: dict[str, int], titulo: str, cantidad: int) -> bool`

Registra un préstamo decrementando la cantidad disponible.

**Parámetros:**
- `catalogo`: Diccionario del catálogo (se modifica in-place)
- `titulo`: Título a prestar
- `cantidad`: Cantidad a prestar (> 0)

**Retorna:**
- `True` si el préstamo se registró exitosamente
- `False` si falló

**Validaciones:**
- Cantidad debe ser > 0
- El título debe existir en el catálogo
- Debe haber suficientes ejemplares disponibles

**Efectos secundarios:**
- Decrementa `catalogo[titulo]` en `cantidad`
- Imprime mensajes de error si aplica

**Ejemplo:**
```python
catalogo = {"Don Quijote": 5}

prestar(catalogo, "Don Quijote", 2)  # True → catalogo = {"Don Quijote": 3}
prestar(catalogo, "Don Quijote", 5)  # False
# Output: No se puede prestar 5. Disponibles: 3.
```

---

#### `devolver(catalogo: dict[str, int], titulo: str, cantidad: int) -> bool`

Registra una devolución incrementando la cantidad disponible.

**Parámetros:**
- `catalogo`: Diccionario del catálogo (se modifica in-place)
- `titulo`: Título a devolver
- `cantidad`: Cantidad a devolver (> 0)

**Retorna:**
- `True` si la devolución se registró exitosamente
- `False` si falló

**Validaciones:**
- Cantidad debe ser > 0
- El título debe existir en el catálogo

**Efectos secundarios:**
- Incrementa `catalogo[titulo]` en `cantidad`
- Imprime mensajes de error si aplica

**Ejemplo:**
```python
catalogo = {"El Principito": 0}

devolver(catalogo, "El Principito", 2)  # True → catalogo = {"El Principito": 2}
```

**Nota:** No valida que la cantidad devuelta corresponda a préstamos previos (diseño simplificado).

---

#### `listar_agotados(catalogo: dict[str, int]) -> list[str]`

Retorna lista de títulos con cantidad = 0.

**Parámetros:**
- `catalogo`: Diccionario del catálogo

**Retorna:**
- Lista de títulos agotados
- `[]` si no hay agotados

**Ejemplo:**
```python
catalogo = {"Don Quijote": 5, "El Principito": 0, "Rayuela": 0}
listar_agotados(catalogo)  # ["El Principito", "Rayuela"]
```

---

#### `mostrar_catalogo(catalogo: dict[str, int]) -> None`

Imprime el catálogo completo ordenado alfabéticamente.

**Parámetros:**
- `catalogo`: Diccionario del catálogo

**Comportamiento:**
- Ordena títulos case-insensitive
- Muestra mensaje especial si está vacío

**Ejemplo de salida:**
```
Catálogo de títulos:
----------------------------------------
Cien Años de Soledad — 3 ejemplar(es)
Don Quijote — 5 ejemplar(es)
El Principito — 0 ejemplar(es)
```

---

### Módulo: Menú Interactivo

#### `menu() -> None`

Función principal que ejecuta el bucle interactivo del menú.

**Comportamiento:**
1. Carga `catalogo.csv` al iniciar (si existe)
2. Muestra menú con 10 opciones
3. Ejecuta la opción seleccionada usando `match/case`
4. Repite hasta seleccionar opción 0 (Salir)
5. Guarda automáticamente al salir

**Flujo del menú:**
```python
while True:
    # Mostrar opciones
    match opcion:
        case "1": mostrar_catalogo()
        case "2": consultar()
        # ...
        case "0": guardar_catalogo() → break
        case _: print("Opción inválida.")
```

---

#### `main() -> None`

Punto de entrada del programa.

**Comportamiento:**
- Ejecuta `menu()` dentro de un try-except
- Captura `KeyboardInterrupt` (Ctrl+C) gracefully

**Código:**
```python
def main():
    try:
        menu()
    except KeyboardInterrupt:
        print("\nInterrupción por teclado. Saliendo…")
```

---

## 🎓 Decisiones de Diseño

### 1. Case-Insensitive Matching

**Decisión:** Todas las búsquedas y comparaciones de títulos ignoran mayúsculas/minúsculas.

**Razón:** Mejorar experiencia de usuario y evitar duplicados accidentales.

**Implementación:**
```python
def _find_key_case_insensitive(catalogo, titulo):
    buscado = titulo.casefold()  # Normalización Unicode
    for k in catalogo.keys():
        if k.casefold() == buscado:
            return k
    return None
```

---

### 2. Preservación de Casing Original

**Decisión:** Aunque la búsqueda es case-insensitive, se preserva el formato original del título.

**Razón:** Respetar la ortografía correcta de los títulos (nombres propios, mayúsculas).

**Ejemplo:**
```python
agregar_titulo(catalogo, "Don Quijote", 5)
# Almacenado como: "Don Quijote"

consultar(catalogo, "don quijote")
# Encuentra: "Don Quijote" (preserva original)
```

---

### 3. Merge Conservador

**Decisión:** En importaciones `merge`, los valores existentes siempre ganan.

**Razón:** Evitar pérdida accidental de datos actualizados.

**Alternativa considerada:** Preguntar al usuario en cada conflicto (descartada por complejidad).

---

### 4. Sin Control de Préstamos Individual

**Decisión:** No se rastrea quién prestó qué libro ni fechas límite.

**Razón:** Simplicidad del sistema (alcance educativo).

**Implicación:** Solo se controla cantidad total disponible.

---

### 5. Validación No Intrusiva

**Decisión:** Errores en CSV se reportan pero no abortan la carga.

**Razón:** Maximizar recuperación de datos válidos.

**Ejemplo:**
```csv
titulo,cantidad
Don Quijote,5
,3              ← Omitido con aviso
El Principito,abc  ← Omitido con aviso
Rayuela,10      ← Se carga correctamente
```

---

### 6. Uso de `match/case` (Python 3.10+)

**Decisión:** Menú implementado con `match/case` en lugar de `if/elif`.

**Razón:** Requisito explícito del proyecto + sintaxis más limpia.

**Ventajas:**
- Código más legible
- Patrón explícito para caso por defecto (`case _`)
- Preparado para futuros match con patterns complejos

---

## 📊 Diagrama de Flujo Principal

```
┌─────────────────────────────────────────────────┐
│           INICIO DEL PROGRAMA                   │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│  ¿Existe catalogo.csv?                          │
├─────────────────┬─────────────────────┬─────────┤
│       SÍ        │                     │   NO    │
│                 │                     │         │
│  Cargar datos   │                     │  {}     │
└────────┬────────┘                     └────┬────┘
         │                                   │
         └───────────────┬───────────────────┘
                         │
                         ▼
         ┌───────────────────────────┐
         │   MOSTRAR MENÚ PRINCIPAL   │
         └───────────┬───────────────┘
                     │
                     ▼
         ┌───────────────────────────┐
         │   LEER OPCIÓN USUARIO      │
         └───────────┬───────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
         ▼                       ▼
    ┌────────┐            ┌──────────┐
    │ 1-9    │            │    0     │
    │Ejecutar│            │  Salir   │
    │ Acción │            └────┬─────┘
    └───┬────┘                 │
        │                      ▼
        │            ┌──────────────────┐
        │            │Guardar catalogo  │
        │            │    (CSV)         │
        │            └────┬─────────────┘
        │                 │
        │                 ▼
        │            ┌──────────┐
        │            │   FIN    │
        │            └──────────┘
        │
        └────────────┐
                     │ (loop)
                     └──────────┐
                                │
                                ▼
                    (volver a MOSTRAR MENÚ)
```

---

## 🔐 Seguridad y Limitaciones

### Seguridad

✅ **Validaciones implementadas:**
- Prevención de inyección CSV (datos validados antes de escribir)
- Encoding UTF-8 para caracteres especiales
- Validación de tipos de datos
- Manejo de excepciones en I/O

⚠️ **Consideraciones:**
- No hay autenticación/autorización (sistema monousuario)
- No cifra datos sensibles (no aplica en este dominio)
- Archivos CSV legibles en texto plano

### Limitaciones Conocidas

1. **Concurrencia:** No soporta múltiples usuarios simultáneos
2. **Escalabilidad:** No optimizado para catálogos > 10,000 títulos
3. **Trazabilidad:** No registra historial de préstamos/devoluciones
4. **Búsqueda:** Solo por título exacto (no búsqueda parcial o por autor)
5. **Respaldos:** No genera backups automáticos
6. **Validación de devoluciones:** No verifica que las devoluciones correspondan a préstamos reales

---

## 🧪 Testing Manual

### Casos de Prueba Sugeridos

#### Test 1: Flujo Básico Completo
```
1. Iniciar aplicación (catálogo vacío)
2. Agregar "Don Quijote", cantidad 5
3. Agregar "El Principito", cantidad 3
4. Mostrar catálogo (verificar orden alfabético)
5. Prestar "Don Quijote", cantidad 2
6. Consultar "Don Quijote" (debe mostrar 3)
7. Devolver "Don Quijote", cantidad 1
8. Consultar "Don Quijote" (debe mostrar 4)
9. Salir (verificar guardado en catalogo.csv)
10. Reiniciar aplicación (verificar que cargó los datos)
```

#### Test 2: Validación de Case-Insensitive
```
1. Agregar "Don Quijote", cantidad 5
2. Intentar agregar "don quijote", cantidad 2
   → Debe rechazar (duplicado)
3. Consultar "DON QUIJOTE"
   → Debe encontrar y mostrar 5
```

#### Test 3: Manejo de Errores
```
1. Agregar título vacío (solo espacios)
   → Debe rechazar
2. Agregar cantidad negativa
   → Debe rechazar
3. Prestar cantidad mayor a disponible
   → Debe rechazar y mostrar mensaje
4. Consultar título inexistente
   → Debe indicar "No se encontró el título"
```

#### Test 4: Importación MERGE
```
1. Crear catalogo.csv con:
   - Don Quijote,5
2. Crear importar.csv con:
   - Don Quijote,10
   - Rayuela,3
3. Importar con modo "merge"
   → Don Quijote debe mantener 5 (no 10)
   → Rayuela debe agregarse con 3
```

#### Test 5: Títulos Agotados
```
1. Agregar "Libro A", cantidad 2
2. Agregar "Libro B", cantidad 0
3. Prestar "Libro A", cantidad 2 (queda en 0)
4. Listar agotados
   → Debe mostrar: Libro A, Libro B
```

---

## 🚀 Roadmap de Mejoras Futuras

### Versión 2.0 (Propuesta)
- [ ] Búsqueda parcial por título
- [ ] Soporte para autores y editorial
- [ ] Categorización por género/materia
- [ ] Reportes de préstamos más frecuentes

### Versión 3.0 (Propuesta)
- [ ] Interfaz gráfica (GUI con Tkinter)
- [ ] Base de datos SQLite
- [ ] Control de préstamos por usuario
- [ ] Fechas límite y notificaciones de atraso
- [ ] Códigos de barras/ISBN

---

## 📄 Licencia

Este proyecto es de código abierto para fines educativos.

---

## 👥 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el repositorio
2. Crea un branch para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agregar nueva funcionalidad'`)
4. Push al branch (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

---

## 📞 Soporte

Para reportar bugs o sugerir mejoras, por favor abre un issue en el repositorio.

---

## 📚 Referencias

- [Python CSV Module Documentation](https://docs.python.org/3/library/csv.html)
- [Python Pathlib Documentation](https://docs.python.org/3/library/pathlib.html)
- [PEP 634 - Structural Pattern Matching](https://peps.python.org/pep-0634/)

---

**Última actualización:** Octubre 2024
**Versión:** 1.0.0
**Python requerido:** 3.10+