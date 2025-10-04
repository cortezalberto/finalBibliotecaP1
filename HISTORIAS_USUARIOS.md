# Historias de Usuario - Biblioteca Escolar

## Información del Proyecto

**Proyecto:** Sistema de Gestión de Biblioteca Escolar
**Versión:** 1.0.0
**Fecha:** Octubre 2024
**Stakeholder Principal:** Bibliotecarios y personal administrativo de instituciones educativas

---

## Épica 1: Gestión de Catálogo

### HU-001: Agregar Nuevo Título al Catálogo

**Como** bibliotecario
**Quiero** agregar nuevos títulos de libros al catálogo con su cantidad inicial
**Para** mantener un inventario actualizado de los libros disponibles en la biblioteca

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "4) Agregar título"
   **Entonces** el sistema me solicita ingresar el título del libro

2. **Dado** que he ingresado un título válido
   **Cuando** el sistema me solicita la cantidad inicial
   **Y** ingreso un número entero no negativo (>= 0)
   **Entonces** el libro se agrega al catálogo con esa cantidad
   **Y** el sistema muestra el mensaje "Título agregado correctamente."

3. **Dado** que intento agregar un título
   **Cuando** el título está vacío o contiene solo espacios
   **Entonces** el sistema muestra "Título inválido (no puede estar vacío)."
   **Y** no agrega el título al catálogo

4. **Dado** que intento agregar un título
   **Cuando** ingreso una cantidad negativa o no numérica
   **Entonces** el sistema muestra "Cantidad inválida. Debe ser un entero no negativo."
   **Y** no agrega el título al catálogo

5. **Dado** que un título ya existe en el catálogo (ej: "Don Quijote")
   **Cuando** intento agregar el mismo título en diferente formato de mayúsculas/minúsculas (ej: "don quijote", "DON QUIJOTE")
   **Entonces** el sistema muestra "El título ya existe como 'Don Quijote'. No se agregará duplicado."
   **Y** no agrega el título duplicado

6. **Dado** que ingreso un título con espacios múltiples o irregulares (ej: "  Don   Quijote  ")
   **Cuando** confirmo la adición
   **Entonces** el sistema normaliza el título a "Don Quijote" (espacios únicos, sin espacios extremos)
   **Y** lo almacena en ese formato normalizado

#### Reglas de Negocio

- RN-001: Los títulos no pueden estar vacíos
- RN-002: Las cantidades deben ser enteros >= 0
- RN-003: No se permiten títulos duplicados (comparación case-insensitive)
- RN-004: Los espacios múltiples se normalizan a un solo espacio
- RN-005: Se preserva el formato de mayúsculas/minúsculas original del título

#### Notas Técnicas

- Función principal: `agregar_titulo()` en main.py:181-189
- Validación de título: `_leer_titulo()` en main.py:66-72
- Validación de cantidad: `_leer_entero_no_negativo()` en main.py:75-80
- Normalización: `_normalize_title()` en main.py:43-45
- Detección de duplicados: `_find_key_case_insensitive()` en main.py:48-54

#### Definición de Hecho (DoD)

- [ ] El título se agrega correctamente con cantidad válida
- [ ] Todas las validaciones funcionan según especificado
- [ ] Los mensajes de error son claros y específicos
- [ ] La normalización de espacios funciona correctamente
- [ ] La detección de duplicados es case-insensitive
- [ ] El formato original de mayúsculas se preserva

---

### HU-002: Consultar Disponibilidad de un Título

**Como** bibliotecario
**Quiero** consultar cuántos ejemplares disponibles hay de un título específico
**Para** informar a los usuarios sobre la disponibilidad antes de realizar un préstamo

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "2) Consultar disponibilidad"
   **Entonces** el sistema me solicita ingresar el título a consultar

2. **Dado** que ingreso un título que existe en el catálogo
   **Cuando** confirmo la consulta
   **Entonces** el sistema muestra "Disponibles de '[Título Original]': [cantidad]"
   **Y** [cantidad] es el número exacto de ejemplares disponibles

3. **Dado** que ingreso un título que NO existe en el catálogo
   **Cuando** confirmo la consulta
   **Entonces** el sistema muestra "No se encontró el título."

4. **Dado** que ingreso un título en formato diferente de mayúsculas (ej: "don quijote")
   **Cuando** el título existe en el catálogo como "Don Quijote"
   **Entonces** el sistema encuentra el título
   **Y** muestra la cantidad disponible usando el nombre original "Don Quijote"

5. **Dado** que ingreso un título vacío o solo espacios
   **Cuando** intento realizar la consulta
   **Entonces** el sistema muestra "Título inválido (no puede estar vacío)."
   **Y** vuelve al menú principal

#### Reglas de Negocio

- RN-006: La búsqueda es case-insensitive
- RN-007: Se muestra el título en su formato original almacenado
- RN-008: La cantidad mostrada refleja el estado actual del catálogo

#### Notas Técnicas

- Función principal: `consultar()` en main.py:192-196
- Búsqueda case-insensitive: `_find_key_case_insensitive()` en main.py:48-54
- Implementación en menú: main.py:268-276

#### Definición de Hecho (DoD)

- [ ] La consulta encuentra títulos correctamente
- [ ] La búsqueda es case-insensitive
- [ ] Se muestra el título en formato original
- [ ] Los mensajes de error son claros
- [ ] Títulos inexistentes se manejan apropiadamente

---

### HU-003: Visualizar Catálogo Completo

**Como** bibliotecario
**Quiero** visualizar todos los títulos del catálogo ordenados alfabéticamente
**Para** tener una visión general del inventario disponible

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "1) Mostrar catálogo"
   **Entonces** el sistema muestra todos los títulos ordenados alfabéticamente (case-insensitive)

2. **Dado** que el catálogo contiene libros
   **Cuando** se muestra el catálogo
   **Entonces** cada línea tiene el formato: "[Título] — [cantidad] ejemplar(es)"
   **Y** los títulos están ordenados alfabéticamente ignorando mayúsculas/minúsculas

3. **Dado** que el catálogo está vacío
   **Cuando** selecciono mostrar catálogo
   **Entonces** el sistema muestra "(Catálogo vacío)"

4. **Dado** que el catálogo contiene títulos con diferentes mayúsculas
   **Cuando** se ordenan alfabéticamente
   **Entonces** "cien años" aparece antes de "Don Quijote" (orden alfabético sin considerar mayúsculas)

#### Ejemplo de Salida Esperada

```
Catálogo de títulos:
----------------------------------------
Cien Años de Soledad — 3 ejemplar(es)
Don Quijote de la Mancha — 5 ejemplar(es)
El Principito — 0 ejemplar(es)
Rayuela — 10 ejemplar(es)
```

#### Reglas de Negocio

- RN-009: El ordenamiento es alfabético case-insensitive
- RN-010: Se muestran todos los títulos, incluso los agotados (cantidad = 0)
- RN-011: El formato de salida es consistente para todos los títulos

#### Notas Técnicas

- Función principal: `mostrar_catalogo()` en main.py:231-238
- Ordenamiento: `sorted(catalogo.keys(), key=lambda s: s.casefold())`
- Implementación en menú: main.py:265-266

#### Definición de Hecho (DoD)

- [ ] Todos los títulos se muestran correctamente
- [ ] El ordenamiento es alfabético case-insensitive
- [ ] El formato de salida es correcto y consistente
- [ ] El caso de catálogo vacío se maneja apropiadamente
- [ ] Los títulos agotados se muestran junto con los disponibles

---

### HU-004: Identificar Títulos Agotados

**Como** bibliotecario
**Quiero** listar todos los títulos que tienen cantidad cero
**Para** identificar qué libros necesitan ser repuestos o reparados

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "3) Listar agotados"
   **Entonces** el sistema muestra todos los títulos con cantidad = 0

2. **Dado** que existen títulos agotados en el catálogo
   **Cuando** solicito listar agotados
   **Entonces** cada título agotado se muestra con el formato: " - [Título]"
   **Y** se incluyen todos los títulos con cantidad exactamente igual a 0

3. **Dado** que NO existen títulos agotados
   **Cuando** solicito listar agotados
   **Entonces** el sistema muestra "No hay títulos agotados."

4. **Dado** que un título tiene cantidad 1 o superior
   **Cuando** se genera la lista de agotados
   **Entonces** ese título NO aparece en la lista

#### Ejemplo de Salida Esperada

```
Títulos agotados:
 - El Principito
 - Crónica de una Muerte Anunciada
```

#### Reglas de Negocio

- RN-012: Solo se listan títulos con cantidad exactamente igual a 0
- RN-013: Los títulos se muestran en el orden en que se encuentran en el catálogo

#### Notas Técnicas

- Función principal: `listar_agotados()` en main.py:227-228
- Implementación: list comprehension `[t for t, c in catalogo.items() if c == 0]`
- Implementación en menú: main.py:278-285

#### Definición de Hecho (DoD)

- [ ] Todos los títulos con cantidad = 0 se listan
- [ ] Títulos con cantidad > 0 no aparecen
- [ ] El caso sin agotados se maneja correctamente
- [ ] El formato de salida es consistente

---

## Épica 2: Gestión de Préstamos y Devoluciones

### HU-005: Registrar Préstamo de Libros

**Como** bibliotecario
**Quiero** registrar el préstamo de uno o más ejemplares de un título
**Para** mantener actualizado el inventario de libros disponibles

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "5) Prestar"
   **Entonces** el sistema me solicita el título del libro a prestar

2. **Dado** que he ingresado un título válido que existe
   **Cuando** el sistema me solicita la cantidad a prestar
   **Y** ingreso un número válido (> 0 y <= cantidad disponible)
   **Entonces** el sistema decrementa la cantidad disponible
   **Y** muestra "Préstamo registrado."

3. **Dado** que intento prestar un libro
   **Cuando** la cantidad solicitada es mayor a la disponible
   **Entonces** el sistema muestra "No se puede prestar [cantidad]. Disponibles: [cantidad_disponible]."
   **Y** NO modifica el catálogo

4. **Dado** que intento prestar un libro
   **Cuando** el título NO existe en el catálogo
   **Entonces** el sistema muestra "No existe el título en el catálogo."
   **Y** NO modifica el catálogo

5. **Dado** que intento prestar un libro
   **Cuando** ingreso una cantidad <= 0 o no numérica
   **Entonces** el sistema muestra "Cantidad inválida. Debe ser un entero positivo (> 0)."
   **Y** NO procesa el préstamo

6. **Dado** que un libro tiene 5 ejemplares disponibles
   **Cuando** registro un préstamo de 2 ejemplares
   **Entonces** la cantidad disponible se actualiza a 3

#### Ejemplo de Flujo Exitoso

```
Opción: 5
Título a prestar: Cien Años de Soledad
Cantidad a prestar (> 0): 2
Préstamo registrado.
```

#### Ejemplo de Flujo Rechazado

```
Opción: 5
Título a prestar: El Principito
Cantidad a prestar (> 0): 1
No se puede prestar 1. Disponibles: 0.
```

#### Reglas de Negocio

- RN-014: Solo se pueden prestar libros que existen en el catálogo
- RN-015: La cantidad a prestar debe ser > 0
- RN-016: La cantidad a prestar no puede exceder la cantidad disponible
- RN-017: La cantidad disponible se decrementa inmediatamente
- RN-018: No se registra información sobre quién prestó el libro (fuera de alcance)

#### Notas Técnicas

- Función principal: `prestar()` en main.py:199-212
- Validación de cantidad: `_leer_entero_positivo()` en main.py:83-88
- Implementación en menú: main.py:299-309

#### Definición de Hecho (DoD)

- [ ] El préstamo decrementa correctamente la cantidad disponible
- [ ] Todas las validaciones funcionan según especificado
- [ ] Los mensajes de error son claros y específicos
- [ ] No se pueden prestar más ejemplares de los disponibles
- [ ] El catálogo se actualiza inmediatamente

---

### HU-006: Registrar Devolución de Libros

**Como** bibliotecario
**Quiero** registrar la devolución de uno o más ejemplares de un título
**Para** actualizar el inventario cuando los usuarios devuelven libros

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "6) Devolver"
   **Entonces** el sistema me solicita el título del libro a devolver

2. **Dado** que he ingresado un título válido que existe
   **Cuando** el sistema me solicita la cantidad a devolver
   **Y** ingreso un número válido (> 0)
   **Entonces** el sistema incrementa la cantidad disponible
   **Y** muestra "Devolución registrada."

3. **Dado** que intento devolver un libro
   **Cuando** el título NO existe en el catálogo
   **Entonces** el sistema muestra "No existe el título en el catálogo."
   **Y** NO modifica el catálogo

4. **Dado** que intento devolver un libro
   **Cuando** ingreso una cantidad <= 0 o no numérica
   **Entonces** el sistema muestra "Cantidad inválida. Debe ser un entero positivo (> 0)."
   **Y** NO procesa la devolución

5. **Dado** que un libro tiene 0 ejemplares disponibles
   **Cuando** registro una devolución de 2 ejemplares
   **Entonces** la cantidad disponible se actualiza a 2

6. **Dado** que el sistema registra una devolución
   **Cuando** se incrementa la cantidad
   **Entonces** NO se valida si la cantidad devuelta corresponde a préstamos previos (simplificación del diseño)

#### Ejemplo de Flujo Exitoso

```
Opción: 6
Título a devolver: El Principito
Cantidad a devolver (> 0): 2
Devolución registrada.
```

#### Reglas de Negocio

- RN-019: Solo se pueden devolver libros que existen en el catálogo
- RN-020: La cantidad a devolver debe ser > 0
- RN-021: La cantidad disponible se incrementa inmediatamente
- RN-022: No se valida correspondencia con préstamos previos (simplificación)
- RN-023: No existe límite superior para devoluciones

#### Notas Técnicas

- Función principal: `devolver()` en main.py:215-224
- Validación de cantidad: `_leer_entero_positivo()` en main.py:83-88
- Implementación en menú: main.py:311-321

#### Definición de Hecho (DoD)

- [ ] La devolución incrementa correctamente la cantidad disponible
- [ ] Todas las validaciones funcionan según especificado
- [ ] Los mensajes de error son claros y específicos
- [ ] El catálogo se actualiza inmediatamente
- [ ] No hay límite superior artificial para devoluciones

---

## Épica 3: Persistencia de Datos

### HU-007: Cargar Catálogo Automáticamente al Iniciar

**Como** bibliotecario
**Quiero** que el sistema cargue automáticamente el catálogo desde el archivo CSV al iniciar
**Para** continuar trabajando con los datos previamente guardados sin intervención manual

#### Criterios de Aceptación

1. **Dado** que el archivo `catalogo.csv` existe en el directorio actual
   **Cuando** inicio la aplicación
   **Entonces** el sistema carga automáticamente todos los títulos y cantidades
   **Y** no muestra ningún mensaje de error

2. **Dado** que el archivo `catalogo.csv` NO existe
   **Cuando** inicio la aplicación
   **Entonces** el sistema inicia con un catálogo vacío
   **Y** no muestra ningún mensaje de error

3. **Dado** que `catalogo.csv` contiene filas con títulos vacíos
   **Cuando** se carga el archivo
   **Entonces** el sistema muestra "[Aviso] Fila CSV con título vacío. Omitida."
   **Y** continúa cargando el resto de filas válidas

4. **Dado** que `catalogo.csv` contiene filas con cantidades inválidas (no numéricas o negativas)
   **Cuando** se carga el archivo
   **Entonces** el sistema muestra "[Aviso] Cantidad inválida en CSV para '[título]'. Omitida."
   **Y** continúa cargando el resto de filas válidas

5. **Dado** que `catalogo.csv` tiene un error crítico (corrupto, sin permisos de lectura)
   **Cuando** se intenta cargar
   **Entonces** el sistema muestra "[Error] No se pudo leer CSV: [detalle_error]. Se devuelve catálogo vacío."
   **Y** inicia con catálogo vacío sin terminar la aplicación

#### Formato CSV Esperado

```csv
titulo,cantidad
Don Quijote de la Mancha,5
Cien Años de Soledad,3
El Principito,0
```

#### Reglas de Negocio

- RN-024: El archivo por defecto es `catalogo.csv` en el directorio actual
- RN-025: La codificación es UTF-8
- RN-026: Las columnas esperadas son `titulo` y `cantidad`
- RN-027: Filas inválidas se omiten con avisos, no generan errores fatales
- RN-028: Si el archivo no existe, se inicia con catálogo vacío

#### Notas Técnicas

- Función principal: `cargar_catalogo()` en main.py:94-123
- DEFAULT_PATH: main.py:24
- Invocación automática: main.py:248
- Encoding: UTF-8 con newline universal

#### Definición de Hecho (DoD)

- [ ] El catálogo se carga automáticamente si el archivo existe
- [ ] El sistema inicia correctamente si el archivo no existe
- [ ] Las filas inválidas se omiten con avisos apropiados
- [ ] Los errores críticos no terminan la aplicación
- [ ] La codificación UTF-8 funciona correctamente

---

### HU-008: Guardar Catálogo Automáticamente al Salir

**Como** bibliotecario
**Quiero** que el sistema guarde automáticamente el catálogo al salir
**Para** preservar todos los cambios realizados durante la sesión

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "0) Salir (guardando)"
   **Entonces** el sistema guarda el catálogo en el archivo CSV configurado
   **Y** muestra "[OK] Catálogo guardado en [ruta] (CSV)."
   **Y** muestra "¡Hasta luego!"
   **Y** termina la aplicación

2. **Dado** que he realizado cambios en el catálogo durante la sesión
   **Cuando** salgo de la aplicación
   **Entonces** todos los cambios se persisten en el archivo CSV

3. **Dado** que el archivo de destino no existe
   **Cuando** se guarda el catálogo
   **Entonces** el sistema crea el archivo automáticamente

4. **Dado** que el directorio padre no existe
   **Cuando** se guarda el catálogo
   **Entonces** el sistema crea los directorios necesarios automáticamente

5. **Dado** que ocurre un error al guardar (sin permisos, disco lleno)
   **Cuando** se intenta guardar
   **Entonces** el sistema muestra "[Error] No se pudo guardar CSV: [detalle_error]"
   **Y** la aplicación termina sin bloquear

6. **Dado** que el usuario presiona Ctrl+C durante la ejecución
   **Cuando** se captura la interrupción
   **Entonces** el sistema muestra "Interrupción por teclado. Saliendo…"
   **Y** termina la aplicación (sin guardar automáticamente en este caso)

#### Formato CSV Generado

```csv
titulo,cantidad
Cien Años de Soledad,3
Don Quijote de la Mancha,5
El Principito,0
Rayuela,10
```

#### Reglas de Negocio

- RN-029: El guardado es automático al seleccionar opción 0
- RN-030: El archivo se sobrescribe completamente
- RN-031: La codificación es UTF-8
- RN-032: Los directorios padre se crean automáticamente si no existen
- RN-033: Ctrl+C termina sin guardar (salida de emergencia)

#### Notas Técnicas

- Función principal: `guardar_catalogo()` en main.py:126-139
- Invocación automática: main.py:348
- Manejo de Ctrl+C: main.py:355-359
- Creación de directorios: `p.parent.mkdir(parents=True, exist_ok=True)`

#### Definición de Hecho (DoD)

- [ ] El catálogo se guarda correctamente al salir
- [ ] Los directorios se crean automáticamente si es necesario
- [ ] El formato CSV es válido y consistente
- [ ] Los errores de guardado se manejan gracefully
- [ ] Ctrl+C termina la aplicación sin bloqueos

---

### HU-009: Importar Catálogo desde Archivo Externo

**Como** bibliotecario
**Quiero** importar un catálogo desde un archivo CSV externo
**Para** incorporar datos de otras fuentes o restaurar respaldos

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "7) Importar (replace/merge)"
   **Entonces** el sistema me solicita la ruta del archivo CSV a importar

2. **Dado** que he ingresado una ruta válida
   **Cuando** el sistema me solicita el modo de importación
   **Y** ingreso "replace"
   **Entonces** el catálogo actual se reemplaza completamente por el importado
   **Y** el sistema muestra "[OK] Catálogo reemplazado por el importado."

3. **Dado** que he ingresado una ruta válida
   **Cuando** selecciono modo "merge"
   **Y** el archivo importado contiene títulos nuevos
   **Entonces** esos títulos se agregan al catálogo actual

4. **Dado** que selecciono modo "merge"
   **Cuando** el archivo importado contiene títulos que ya existen (case-insensitive)
   **Entonces** el sistema mantiene los valores existentes (no sobrescribe)
   **Y** muestra cada conflicto detectado con el formato:
   " - '[Título]': actual=[cantidad_actual], importado=[cantidad_importada] -> se mantiene [cantidad_actual]"

5. **Dado** que ingreso un modo diferente de "replace" o "merge"
   **Cuando** confirmo
   **Entonces** el sistema muestra "Modo inválido."
   **Y** vuelve al menú principal sin modificar el catálogo

6. **Dado** que ingreso una ruta vacía
   **Cuando** intento importar
   **Entonces** el sistema muestra "Ruta inválida."
   **Y** vuelve al menú principal

#### Ejemplo de MERGE con Conflictos

**Catálogo actual:**
```
Don Quijote de la Mancha: 5
El Principito: 3
```

**Archivo a importar (nuevos_libros.csv):**
```csv
titulo,cantidad
Don Quijote de la Mancha,10
Rayuela,7
```

**Resultado después de MERGE:**
```
Don Quijote de la Mancha: 5  (mantiene valor actual)
El Principito: 3             (sin cambios)
Rayuela: 7                   (nuevo título agregado)
```

**Mensaje mostrado:**
```
Se detectaron conflictos en MERGE (títulos ya existentes).
Política por defecto: mantener el valor existente (ignorar el importado).
Conflictos encontrados:
 - 'Don Quijote de la Mancha': actual=5, importado=10 -> se mantiene 5

[OK] Importación MERGE realizada.
```

#### Reglas de Negocio

- RN-034: Modo "replace" descarta completamente el catálogo actual
- RN-035: Modo "merge" mantiene valores existentes en conflictos
- RN-036: La comparación de títulos es case-insensitive
- RN-037: Se reportan todos los conflictos detectados
- RN-038: Filas inválidas del archivo importado se omiten con avisos

#### Notas Técnicas

- Función principal: `importar_catalogo()` en main.py:142-171
- Detección de conflictos: `_find_key_case_insensitive()` en main.py:48-54
- Implementación en menú: main.py:323-332

#### Definición de Hecho (DoD)

- [ ] Modo "replace" reemplaza completamente el catálogo
- [ ] Modo "merge" combina correctamente ambos catálogos
- [ ] Los conflictos se detectan y reportan apropiadamente
- [ ] Los valores existentes se preservan en merge
- [ ] Todas las validaciones funcionan según especificado

---

### HU-010: Exportar Catálogo a Archivo Externo

**Como** bibliotecario
**Quiero** exportar el catálogo actual a un archivo CSV específico
**Para** crear respaldos o compartir datos con otros sistemas

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "8) Exportar"
   **Entonces** el sistema me solicita la ruta destino de exportación

2. **Dado** que he ingresado una ruta válida (ej: "respaldo_2024_10_04.csv")
   **Cuando** confirmo la exportación
   **Entonces** el sistema crea el archivo CSV en esa ubicación
   **Y** muestra "[OK] Catálogo guardado en respaldo_2024_10_04.csv (CSV)."

3. **Dado** que el archivo de destino ya existe
   **Cuando** exporto el catálogo
   **Entonces** el sistema sobrescribe el archivo existente sin solicitar confirmación

4. **Dado** que el directorio de destino no existe
   **Cuando** exporto el catálogo
   **Entonces** el sistema crea los directorios necesarios automáticamente

5. **Dado** que ingreso una ruta vacía
   **Cuando** intento exportar
   **Entonces** el sistema muestra "Ruta inválida."
   **Y** vuelve al menú principal sin crear archivo

6. **Dado** que el catálogo está vacío
   **Cuando** exporto
   **Entonces** se crea un archivo CSV con solo el encabezado:
   ```csv
   titulo,cantidad
   ```

#### Casos de Uso

- Crear respaldos periódicos (ej: `respaldo_mensual_octubre.csv`)
- Compartir catálogo con otras bibliotecas
- Generar archivos para importación futura
- Migrar datos a otros sistemas

#### Reglas de Negocio

- RN-039: La exportación no modifica el catálogo actual
- RN-040: El archivo se sobrescribe si ya existe
- RN-041: Los directorios se crean automáticamente si es necesario
- RN-042: La codificación del archivo exportado es UTF-8

#### Notas Técnicas

- Función principal: `exportar_catalogo()` en main.py:174-175 (wrapper)
- Implementación real: `guardar_catalogo()` en main.py:126-139
- Implementación en menú: main.py:334-339

#### Definición de Hecho (DoD)

- [ ] El archivo se crea en la ubicación especificada
- [ ] El formato CSV es válido y consistente
- [ ] Los directorios se crean automáticamente
- [ ] La sobrescritura funciona correctamente
- [ ] El catálogo actual no se modifica

---

### HU-011: Configurar Ruta de Archivo por Defecto

**Como** bibliotecario
**Quiero** cambiar la ruta del archivo CSV que se usa por defecto
**Para** trabajar con diferentes archivos de catálogo según la necesidad

#### Criterios de Aceptación

1. **Dado** que estoy en el menú principal
   **Cuando** selecciono la opción "9) Configurar ruta por defecto"
   **Entonces** el sistema muestra el prompt "Nueva ruta por defecto (Enter para mantener actual): "

2. **Dado** que ingreso una nueva ruta válida (ej: "biblioteca_2024.csv")
   **Cuando** confirmo
   **Entonces** el sistema actualiza la ruta por defecto
   **Y** muestra "[OK] Ruta actualizada: biblioteca_2024.csv"

3. **Dado** que presiono Enter sin ingresar ninguna ruta
   **Cuando** confirmo
   **Entonces** el sistema mantiene la ruta actual
   **Y** no muestra ningún mensaje de confirmación

4. **Dado** que he cambiado la ruta por defecto
   **Cuando** selecciono la opción "0) Salir (guardando)"
   **Entonces** el catálogo se guarda en la nueva ruta configurada

5. **Dado** que la configuración de ruta es temporal
   **Cuando** cierro y vuelvo a abrir la aplicación
   **Entonces** la ruta vuelve a ser `catalogo.csv` (configuración por defecto)

#### Ejemplo de Uso

```
Opción: 9
Nueva ruta por defecto (Enter para mantener actual): biblioteca_2024.csv
[OK] Ruta actualizada: biblioteca_2024.csv

[... trabajo con el catálogo ...]

Opción: 0
[OK] Catálogo guardado en biblioteca_2024.csv (CSV).
¡Hasta luego!
```

#### Reglas de Negocio

- RN-043: El cambio de ruta es temporal (solo para la sesión actual)
- RN-044: La ruta por defecto inicial siempre es `catalogo.csv`
- RN-045: Presionar Enter sin texto mantiene la ruta actual
- RN-046: El guardado al salir usa la última ruta configurada

#### Notas Técnicas

- Variable: `path_actual` en main.py:245
- DEFAULT_PATH constante: main.py:24
- Implementación en menú: main.py:341-345

#### Definición de Hecho (DoD)

- [ ] La ruta se actualiza correctamente
- [ ] El mensaje de confirmación es claro
- [ ] Enter sin texto mantiene la ruta actual
- [ ] El guardado usa la nueva ruta
- [ ] El cambio es temporal (solo sesión actual)

---

## Épica 4: Usabilidad y Experiencia de Usuario

### HU-012: Navegar por Menú Interactivo

**Como** bibliotecario
**Quiero** navegar por un menú interactivo claro y bien organizado
**Para** acceder fácilmente a todas las funcionalidades del sistema

#### Criterios de Aceptación

1. **Dado** que inicio la aplicación
   **Cuando** el catálogo se carga
   **Entonces** se muestra el menú principal con todas las opciones disponibles

2. **Dado** que estoy en el menú principal
   **Cuando** ingreso una opción válida (0-9)
   **Entonces** el sistema ejecuta la acción correspondiente
   **Y** vuelve a mostrar el menú después de completar la acción

3. **Dado** que estoy en el menú principal
   **Cuando** ingreso una opción inválida (no entre 0-9)
   **Entonces** el sistema muestra "Opción inválida."
   **Y** vuelve a mostrar el menú inmediatamente

4. **Dado** que estoy usando la aplicación
   **Cuando** presiono Ctrl+C en cualquier momento
   **Entonces** el sistema muestra "Interrupción por teclado. Saliendo…"
   **Y** termina gracefully sin errores

#### Menú Mostrado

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
Opción:
```

#### Reglas de Negocio

- RN-047: El menú se muestra después de cada operación
- RN-048: Las opciones están numeradas del 0 al 9
- RN-049: La opción 0 siempre cierra la aplicación guardando
- RN-050: Ctrl+C es un método alternativo de salida (sin guardar)

#### Notas Técnicas

- Función principal: `menu()` en main.py:244-353
- Uso de `match/case` para dispatch: main.py:264-353
- Manejo de Ctrl+C: main.py:355-359

#### Definición de Hecho (DoD)

- [ ] El menú se muestra correctamente
- [ ] Todas las opciones funcionan según especificado
- [ ] Las opciones inválidas se manejan apropiadamente
- [ ] El bucle continúa hasta seleccionar opción 0
- [ ] Ctrl+C termina gracefully

---

### HU-013: Recibir Mensajes Claros y Específicos

**Como** bibliotecario
**Quiero** recibir mensajes claros y específicos sobre el resultado de cada operación
**Para** entender qué sucedió y tomar decisiones informadas

#### Criterios de Aceptación

1. **Dado** que completo una operación exitosa
   **Cuando** la operación termina
   **Entonces** recibo un mensaje claro de confirmación con formato "[OK] ..." o similar

2. **Dado** que ocurre un error de validación
   **Cuando** la validación falla
   **Entonces** recibo un mensaje específico explicando qué salió mal

3. **Dado** que el sistema detecta datos inválidos en CSV
   **Cuando** se procesan los datos
   **Entonces** recibo un aviso con formato "[Aviso] ..." describiendo el problema
   **Y** el sistema continúa procesando los datos válidos

4. **Dado** que ocurre un error crítico
   **Cuando** el sistema no puede continuar con la operación
   **Entonces** recibo un mensaje con formato "[Error] ..." explicando el problema
   **Y** el sistema continúa funcionando en modo degradado

#### Ejemplos de Mensajes

**Mensajes de Éxito:**
- `[OK] Catálogo guardado en catalogo.csv (CSV).`
- `[OK] Catálogo reemplazado por el importado.`
- `[OK] Ruta actualizada: biblioteca_2024.csv`
- `Título agregado correctamente.`
- `Préstamo registrado.`
- `Devolución registrada.`

**Mensajes de Validación:**
- `Título inválido (no puede estar vacío).`
- `Cantidad inválida. Debe ser un entero no negativo.`
- `Cantidad inválida. Debe ser un entero positivo (> 0).`
- `Opción inválida. Debe ser una de: ...`
- `Ruta inválida.`
- `Modo inválido.`

**Mensajes de Avisos:**
- `[Aviso] Fila CSV con título vacío. Omitida.`
- `[Aviso] Cantidad inválida en CSV para 'El Principito'. Omitida.`

**Mensajes de Error:**
- `[Error] No se pudo leer CSV: [detalle]. Se devuelve catálogo vacío.`
- `[Error] No se pudo guardar CSV: [detalle]`
- `El título ya existe como 'Don Quijote'. No se agregará duplicado.`
- `No existe el título en el catálogo.`
- `No se puede prestar 5. Disponibles: 3.`
- `No se encontró el título.`

#### Reglas de Negocio

- RN-051: Los mensajes de éxito usan prefijo `[OK]` cuando es apropiado
- RN-052: Los mensajes de aviso usan prefijo `[Aviso]`
- RN-053: Los mensajes de error usan prefijo `[Error]`
- RN-054: Los mensajes son específicos y orientados a la acción
- RN-055: Los mensajes incluyen contexto relevante (cantidades, títulos, etc.)

#### Definición de Hecho (DoD)

- [ ] Todos los mensajes son claros y comprensibles
- [ ] Los prefijos se usan consistentemente
- [ ] Los mensajes incluyen información contextual relevante
- [ ] No hay mensajes técnicos confusos para el usuario
- [ ] Los mensajes guían al usuario sobre qué hacer

---

## Épica 5: Validación y Robustez

### HU-014: Búsqueda Case-Insensitive de Títulos

**Como** bibliotecario
**Quiero** que las búsquedas de títulos no distingan entre mayúsculas y minúsculas
**Para** encontrar libros sin preocuparme por el formato exacto

#### Criterios de Aceptación

1. **Dado** que un título está almacenado como "Don Quijote de la Mancha"
   **Cuando** busco con "don quijote de la mancha"
   **Entonces** el sistema encuentra el título correctamente

2. **Dado** que un título está almacenado como "Don Quijote de la Mancha"
   **Cuando** busco con "DON QUIJOTE DE LA MANCHA"
   **Entonces** el sistema encuentra el título correctamente

3. **Dado** que un título está almacenado como "Don Quijote de la Mancha"
   **Cuando** busco con "dOn QuIjOtE dE lA mAnChA"
   **Entonces** el sistema encuentra el título correctamente

4. **Dado** que busco un título
   **Cuando** el sistema lo encuentra
   **Entonces** muestra el título en su formato original almacenado (preserva mayúsculas/minúsculas)

5. **Dado** que intento agregar un título duplicado con diferente formato
   **Cuando** el sistema detecta el duplicado
   **Entonces** rechaza la adición y muestra el título en formato original

#### Operaciones Afectadas

- Consultar disponibilidad (opción 2)
- Agregar título (opción 4) - detección de duplicados
- Prestar (opción 5)
- Devolver (opción 6)
- Importar MERGE (opción 7) - detección de conflictos

#### Reglas de Negocio

- RN-056: Todas las búsquedas son case-insensitive
- RN-057: El formato original del título se preserva siempre
- RN-058: Se usa `casefold()` para comparaciones Unicode-aware

#### Notas Técnicas

- Función principal: `_find_key_case_insensitive()` en main.py:48-54
- Método de comparación: `str.casefold()` (Unicode-aware)
- Ordenamiento: `sorted(..., key=lambda s: s.casefold())`

#### Definición de Hecho (DoD)

- [ ] Todas las búsquedas son case-insensitive
- [ ] El formato original se preserva siempre
- [ ] Funciona con caracteres Unicode especiales
- [ ] La detección de duplicados es case-insensitive
- [ ] El ordenamiento alfabético es case-insensitive

---

### HU-015: Normalización de Espacios en Títulos

**Como** bibliotecario
**Quiero** que el sistema normalice automáticamente los espacios en los títulos
**Para** evitar duplicados por espacios irregulares

#### Criterios de Aceptación

1. **Dado** que ingreso un título con espacios múltiples (ej: "Don   Quijote")
   **Cuando** se procesa el título
   **Entonces** se normaliza a "Don Quijote" (espacios únicos)

2. **Dado** que ingreso un título con espacios al inicio o final (ej: "  Don Quijote  ")
   **Cuando** se procesa el título
   **Entonces** se eliminan los espacios extremos quedando "Don Quijote"

3. **Dado** que ingreso un título con saltos de línea (ej: "Don\nQuijote")
   **Cuando** se procesa el título
   **Entonces** se normaliza a "Don Quijote"

4. **Dado** que ingreso un título con tabulaciones (ej: "Don\t\tQuijote")
   **Cuando** se procesa el título
   **Entonces** se normaliza a "Don Quijote"

5. **Dado** que ingreso solo espacios en blanco
   **Cuando** se normaliza el título
   **Entonces** el resultado es una cadena vacía ""

#### Casos de Prueba

| Entrada | Salida Normalizada |
|---------|-------------------|
| `"  Don   Quijote  "` | `"Don Quijote"` |
| `"Don\nQuijote"` | `"Don Quijote"` |
| `"   "` | `""` |
| `"El  Principito"` | `"El Principito"` |

#### Reglas de Negocio

- RN-059: Todos los espacios blancos se colapsan a un solo espacio
- RN-060: Los espacios al inicio y final se eliminan
- RN-061: La normalización se aplica antes de validar
- RN-062: No se modifica el formato de mayúsculas/minúsculas

#### Notas Técnicas

- Función: `_normalize_title()` en main.py:43-45
- Implementación: `" ".join(titulo.split()).strip()`
- Usado en: lectura de input, carga de CSV, validaciones

#### Definición de Hecho (DoD)

- [ ] Los espacios múltiples se colapsan correctamente
- [ ] Los espacios extremos se eliminan
- [ ] Los saltos de línea y tabulaciones se manejan
- [ ] La normalización no afecta mayúsculas/minúsculas
- [ ] Se aplica consistentemente en todas las operaciones

---

## Anexo: Tabla de Resumen de Historias de Usuario

| ID | Título | Épica | Prioridad | Complejidad |
|----|--------|-------|-----------|-------------|
| HU-001 | Agregar Nuevo Título al Catálogo | Gestión de Catálogo | Alta | Media |
| HU-002 | Consultar Disponibilidad de un Título | Gestión de Catálogo | Alta | Baja |
| HU-003 | Visualizar Catálogo Completo | Gestión de Catálogo | Alta | Baja |
| HU-004 | Identificar Títulos Agotados | Gestión de Catálogo | Media | Baja |
| HU-005 | Registrar Préstamo de Libros | Préstamos y Devoluciones | Alta | Media |
| HU-006 | Registrar Devolución de Libros | Préstamos y Devoluciones | Alta | Media |
| HU-007 | Cargar Catálogo Automáticamente al Iniciar | Persistencia de Datos | Alta | Media |
| HU-008 | Guardar Catálogo Automáticamente al Salir | Persistencia de Datos | Alta | Media |
| HU-009 | Importar Catálogo desde Archivo Externo | Persistencia de Datos | Media | Alta |
| HU-010 | Exportar Catálogo a Archivo Externo | Persistencia de Datos | Media | Baja |
| HU-011 | Configurar Ruta de Archivo por Defecto | Persistencia de Datos | Baja | Baja |
| HU-012 | Navegar por Menú Interactivo | Usabilidad | Alta | Media |
| HU-013 | Recibir Mensajes Claros y Específicos | Usabilidad | Alta | Baja |
| HU-014 | Búsqueda Case-Insensitive de Títulos | Validación y Robustez | Alta | Media |
| HU-015 | Normalización de Espacios en Títulos | Validación y Robustez | Media | Baja |

---

## Anexo: Reglas de Negocio Consolidadas

| ID | Descripción |
|----|-------------|
| RN-001 | Los títulos no pueden estar vacíos |
| RN-002 | Las cantidades deben ser enteros >= 0 |
| RN-003 | No se permiten títulos duplicados (comparación case-insensitive) |
| RN-004 | Los espacios múltiples se normalizan a un solo espacio |
| RN-005 | Se preserva el formato de mayúsculas/minúsculas original del título |
| RN-006 | La búsqueda es case-insensitive |
| RN-007 | Se muestra el título en su formato original almacenado |
| RN-008 | La cantidad mostrada refleja el estado actual del catálogo |
| RN-009 | El ordenamiento es alfabético case-insensitive |
| RN-010 | Se muestran todos los títulos, incluso los agotados (cantidad = 0) |
| RN-011 | El formato de salida es consistente para todos los títulos |
| RN-012 | Solo se listan títulos con cantidad exactamente igual a 0 |
| RN-013 | Los títulos se muestran en el orden en que se encuentran en el catálogo |
| RN-014 | Solo se pueden prestar libros que existen en el catálogo |
| RN-015 | La cantidad a prestar debe ser > 0 |
| RN-016 | La cantidad a prestar no puede exceder la cantidad disponible |
| RN-017 | La cantidad disponible se decrementa inmediatamente |
| RN-018 | No se registra información sobre quién prestó el libro (fuera de alcance) |
| RN-019 | Solo se pueden devolver libros que existen en el catálogo |
| RN-020 | La cantidad a devolver debe ser > 0 |
| RN-021 | La cantidad disponible se incrementa inmediatamente |
| RN-022 | No se valida correspondencia con préstamos previos (simplificación) |
| RN-023 | No existe límite superior para devoluciones |
| RN-024 | El archivo por defecto es `catalogo.csv` en el directorio actual |
| RN-025 | La codificación es UTF-8 |
| RN-026 | Las columnas esperadas son `titulo` y `cantidad` |
| RN-027 | Filas inválidas se omiten con avisos, no generan errores fatales |
| RN-028 | Si el archivo no existe, se inicia con catálogo vacío |
| RN-029 | El guardado es automático al seleccionar opción 0 |
| RN-030 | El archivo se sobrescribe completamente |
| RN-031 | La codificación es UTF-8 |
| RN-032 | Los directorios padre se crean automáticamente si no existen |
| RN-033 | Ctrl+C termina sin guardar (salida de emergencia) |
| RN-034 | Modo "replace" descarta completamente el catálogo actual |
| RN-035 | Modo "merge" mantiene valores existentes en conflictos |
| RN-036 | La comparación de títulos es case-insensitive |
| RN-037 | Se reportan todos los conflictos detectados |
| RN-038 | Filas inválidas del archivo importado se omiten con avisos |
| RN-039 | La exportación no modifica el catálogo actual |
| RN-040 | El archivo se sobrescribe si ya existe |
| RN-041 | Los directorios se crean automáticamente si es necesario |
| RN-042 | La codificación del archivo exportado es UTF-8 |
| RN-043 | El cambio de ruta es temporal (solo para la sesión actual) |
| RN-044 | La ruta por defecto inicial siempre es `catalogo.csv` |
| RN-045 | Presionar Enter sin texto mantiene la ruta actual |
| RN-046 | El guardado al salir usa la última ruta configurada |
| RN-047 | El menú se muestra después de cada operación |
| RN-048 | Las opciones están numeradas del 0 al 9 |
| RN-049 | La opción 0 siempre cierra la aplicación guardando |
| RN-050 | Ctrl+C es un método alternativo de salida (sin guardar) |
| RN-051 | Los mensajes de éxito usan prefijo `[OK]` cuando es apropiado |
| RN-052 | Los mensajes de aviso usan prefijo `[Aviso]` |
| RN-053 | Los mensajes de error usan prefijo `[Error]` |
| RN-054 | Los mensajes son específicos y orientados a la acción |
| RN-055 | Los mensajes incluyen contexto relevante (cantidades, títulos, etc.) |
| RN-056 | Todas las búsquedas son case-insensitive |
| RN-057 | El formato original del título se preserva siempre |
| RN-058 | Se usa `casefold()` para comparaciones Unicode-aware |
| RN-059 | Todos los espacios blancos se colapsan a un solo espacio |
| RN-060 | Los espacios al inicio y final se eliminan |
| RN-061 | La normalización se aplica antes de validar |
| RN-062 | No se modifica el formato de mayúsculas/minúsculas |

---

## Glosario de Términos

| Término | Definición |
|---------|------------|
| **Catálogo** | Diccionario (dict[str, int]) que mapea títulos de libros a cantidades disponibles |
| **Título** | Nombre de un libro (string) usado como clave en el catálogo |
| **Cantidad** | Número de ejemplares disponibles de un título (entero >= 0) |
| **Préstamo** | Acción de decrementar la cantidad disponible de un título |
| **Devolución** | Acción de incrementar la cantidad disponible de un título |
| **Agotado** | Título con cantidad exactamente igual a 0 |
| **Case-insensitive** | Búsqueda/comparación que ignora diferencias entre mayúsculas y minúsculas |
| **Normalización** | Proceso de colapsar espacios múltiples y eliminar espacios extremos |
| **MERGE** | Modo de importación que combina catálogos manteniendo valores existentes |
| **REPLACE** | Modo de importación que reemplaza completamente el catálogo actual |
| **CSV** | Formato de archivo de valores separados por comas (Comma-Separated Values) |
| **UTF-8** | Codificación de caracteres Unicode usada en todos los archivos |

---

**Documento creado:** Octubre 2024
**Última actualización:** Octubre 2024
**Versión:** 1.0.0