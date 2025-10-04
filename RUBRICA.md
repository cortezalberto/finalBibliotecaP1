/# Rúbrica de Evaluación — Parcial I: Biblioteca Escolar

**Proyecto:** Sistema de Gestión de Biblioteca Escolar
**Versión:** 2.0 — Diccionarios y Funciones
**Puntaje Total:** 100 puntos
**Materia:** Tecnicatura Universitaria en Programación – FRSN
**Docente:** Alberto Cortez
**Período Académico:** 2025

---

## 📋 Instrucciones de Entrega

### Formato de Entrega
- **Archivo único:** Subir únicamente el archivo `.py` a la plataforma institucional
- **NO subir:** Repositorios, enlaces externos, archivos CSV
- **Versión de Python:** 3.10 o superior (requerido para `match/case`)

### Requisitos Obligatorios del Programa

1. ✅ Menú persistente implementado con `match/case`
2. ✅ Diccionario `catalogo = dict[str, int]` (títulos → cantidades)
3. ✅ Funciones modulares para cada operación
4. ✅ Persistencia: cargar desde `catalogo.csv` al iniciar y guardar al salir
5. ✅ Excepciones **SOLO** para operaciones de archivos CSV
6. ❌ **PROHIBIDO:** Funciones lambda
7. ❌ **PROHIBIDO:** Programación orientada a objetos (clases)

---

## 📊 Criterios de Evaluación

### **C1. Correctitud Funcional (40%)**

Evalúa que todas las funcionalidades estén implementadas y funcionen según las historias de usuario.

| Subcriterio | Peso | Descripción |
|-------------|------|-------------|
| **C1.1** Agregar título | 5% | Agrega títulos con cantidad inicial, previene duplicados case-insensitive, normaliza espacios |
| **C1.2** Consultar disponibilidad | 5% | Consulta cantidad disponible, búsqueda case-insensitive, muestra título original |
| **C1.3** Mostrar catálogo | 5% | Lista todos los títulos ordenados alfabéticamente (case-insensitive) con cantidades |
| **C1.4** Listar agotados | 5% | Identifica y lista títulos con cantidad = 0 |
| **C1.5** Registrar préstamo | 5% | Decrementa cantidad, valida disponibilidad suficiente, cantidad > 0 |
| **C1.6** Registrar devolución | 5% | Incrementa cantidad, valida cantidad > 0, no valida préstamos previos |
| **C1.7** Cargar al iniciar | 3% | Carga automática desde CSV, maneja archivo inexistente, omite filas inválidas con avisos |
| **C1.8** Guardar al salir | 3% | Guarda automáticamente al salir, formato CSV válido, maneja Ctrl+C gracefully |
| **C1.9** Importar catálogo | 2% | Importa CSV con modos 'replace' y 'merge', en merge mantiene valores existentes |
| **C1.10** Exportar catálogo | 2% | Exporta a CSV especificado, crea directorios si es necesario |

---

### **C2. Cumplimiento de Restricciones Técnicas (20%)**

Evalúa el cumplimiento estricto de las restricciones técnicas del proyecto.

| Subcriterio | Peso | Descripción |
|-------------|------|-------------|
| **C2.1** Uso de diccionarios | 5% | Estructura `catalogo = dict[str, int]` correctamente implementada |
| **C2.2** Modularización | 5% | Funciones modulares para validación, persistencia, lógica de negocio. Funciones privadas con `_` |
| **C2.3** Prohibición de lambdas | 2.5% | ❌ NO debe usar funciones lambda (penalización 100% si se detecta) |
| **C2.4** Prohibición de POO | 2.5% | ❌ NO debe usar clases (penalización 100% si se detecta) |
| **C2.5** Match/case en menú | 3% | Menú implementado con `match/case`, NO con `if/elif/else` |
| **C2.6** Excepciones solo I/O | 4% | Excepciones ÚNICAMENTE para archivos CSV, NO para control de flujo |
| **C2.7** Solo CSV | 2% | Persistencia exclusivamente en CSV, no JSON, pickle, etc. |

---

### **C3. Validaciones y Robustez (15%)**

Evalúa la implementación de validaciones según las reglas de negocio.

| Subcriterio | Peso | Descripción |
|-------------|------|-------------|
| **C3.1** Validación de títulos | 3% | Títulos no vacíos, normalización de espacios |
| **C3.2** Validación de cantidades | 3% | Cantidades ≥ 0 para agregar, > 0 para prestar/devolver |
| **C3.3** Prevención de duplicados | 2% | No permite títulos duplicados con búsqueda case-insensitive |
| **C3.4** Validación de disponibilidad | 3% | No permite prestar más ejemplares de los disponibles |
| **C3.5** Verificación de existencia | 2% | Verifica que el título exista antes de operar |
| **C3.6** Búsqueda case-insensitive | 2% | Todas las búsquedas usan `casefold()` para comparaciones Unicode-aware |

---

### **C4. Interacción y Usabilidad (10%)**

Evalúa la calidad de la interfaz de usuario y mensajes.

| Subcriterio | Peso | Descripción |
|-------------|------|-------------|
| **C4.1** Menú persistente | 2% | Menú se muestra continuamente hasta seleccionar opción 0 |
| **C4.2** Opciones inválidas | 2% | Opciones inválidas muestran mensaje claro y vuelven al menú |
| **C4.3** Mensajes claros | 3% | Mensajes con prefijos `[OK]`, `[Aviso]`, `[Error]` |
| **C4.4** Mensajes contextuales | 2% | Mensajes incluyen información relevante (cantidades, títulos) |
| **C4.5** Manejo de Ctrl+C | 1% | Captura `KeyboardInterrupt` gracefully |

---

### **C5. Estructura y Legibilidad del Código (10%)**

Evalúa la calidad del código en términos de organización y claridad.

| Subcriterio | Peso | Descripción |
|-------------|------|-------------|
| **C5.1** Nombres descriptivos | 3% | Variables y funciones con nombres claros en español |
| **C5.2** Organización funcional | 3% | Código organizado en secciones: utilidades, persistencia, negocio, menú |
| **C5.3** Indentación y formato | 2% | Indentación consistente, espaciado apropiado, PEP 8 básico |
| **C5.4** Documentación | 2% | Docstrings en funciones clave, comentarios en secciones principales |

---

### **C6. Casos de Prueba y Casos Borde (5%)**

Evalúa el manejo de escenarios normales y extremos.

| Subcriterio | Peso | Descripción |
|-------------|------|-------------|
| **C6.1** Catálogo vacío | 1% | Maneja correctamente operaciones con catálogo vacío |
| **C6.2** Títulos agotados | 1% | Conserva títulos con cantidad 0, NO los elimina del catálogo |
| **C6.3** Préstamo sin disponibilidad | 1% | Rechaza préstamos cuando no hay ejemplares disponibles |
| **C6.4** CSV inválido | 1% | Omite filas inválidas, continúa con filas válidas |
| **C6.5** Conflictos en merge | 1% | Maneja conflictos correctamente en importación merge |

---

## ⚠️ Penalizaciones

### Penalizaciones Automáticas (Límites de Nota)

| Código | Condición | Nota Máxima |
|--------|-----------|-------------|
| **P1** | Se detecta uso de **lambda** | **50%** |
| **P2** | Se detecta uso de **class** (POO) | **50%** |
| **P3** | Se detectan **AMBAS** (lambda Y class) | **30%** |

### Penalizaciones Porcentuales

| Código | Condición | Descuento |
|--------|-----------|-----------|
| **P4** | No conserva títulos con cantidad 0 (los elimina) | −15% |
| **P5** | No implementa persistencia (carga/guardado CSV) | −20% |
| **P6** | No usa `match/case` (usa `if/elif/else`) | −15% |
| **P7** | Usa excepciones para control de flujo | −10% |
| **P8** | No implementa búsqueda case-insensitive | −10% |
| **P9** | Menú no persistente (termina después de cada operación) | −5% |

### Condiciones de Fallo Obligatorio

| Código | Condición | Nota Máxima |
|--------|-----------|-------------|
| **MFC4** | No usa diccionarios como estructura principal | **40%** |
| **MFC5** | No usa funciones para modularizar | **40%** |

---

## 🎯 Escala de Calificación

| Rango | Calificación | Descripción |
|-------|--------------|-------------|
| **90–100** | **Excelente** | Cumple todos los criterios sin fallas; todas las HU implementadas; validaciones exhaustivas; código modular y claro; maneja todos los casos borde; NO usa estructuras prohibidas |
| **80–89** | **Muy Bueno** | Cumple la mayoría de criterios; HU principales funcionan; validaciones adecuadas; pequeños desajustes no críticos; estilo mayormente claro |
| **60–79** | **Aprobado** | Cumple funcionalidades básicas; algunas HU incompletas o con fallos menores; validación parcial; legibilidad aceptable |
| **< 60** | **Insuficiente** | Incumple criterios fundamentales; errores que impiden uso normal; omite restricciones técnicas; validaciones ausentes |

---

## 📝 Evidencia Requerida

Para validar la funcionalidad del programa, se debe presentar la siguiente evidencia:

### Evidencia Obligatoria

1. ✅ **Video en YouTube (OBLIGATORIO)**
   - Trabajo de a pares explicando la ejecución del programa
   - Duración máxima: **15 minutos**
   - **Requisitos de formato:**
     - ✅ **Cámara encendida (OBLIGATORIO)**: Ambos estudiantes deben aparecer en cámara
     - ✅ **Presentación inicial**: Los estudiantes deben presentarse al inicio del video
     - ❌ **Prohibido leer**: La explicación debe ser espontánea, NO se permite leer de guiones o apuntes
   - **Contenido a demostrar:**
     - Ejecución completa del menú
     - Prueba de agregar título y consultar disponibilidad
     - Prueba de préstamo con validación de disponibilidad insuficiente
     - Prueba de listar agotados
     - Prueba de persistencia: cerrar y reabrir verificando que los datos persisten
     - Prueba de importación con modo merge mostrando resolución de conflictos
   - Explicación oral de las funcionalidades implementadas
   - Enlace al video debe incluirse en la entrega

2. ✅ **Planilla de Evidencia del Uso de IA y Metacognición (OBLIGATORIO)**
   - Documento que se adjuntará con la entrega
   - Debe incluir reflexión sobre el uso de herramientas de IA durante el desarrollo
   - Debe documentar el proceso metacognitivo de aprendizaje

3. ✅ **Archivo fuente**
   - Archivo `main.py` con el código completo
   - Debe ser funcional y ejecutable

### Evidencia Complementaria

4. ✅ Archivo `catalogo.csv` generado por el programa (opcional pero recomendado)
5. ✅ Capturas de pantalla adicionales mostrando casos borde (opcional)

---

## 📚 Referencias

- **Historias de Usuario:** `HISTORIAS_USUARIOS.md` (15 historias, 5 épicas, 62 reglas de negocio)
- **Guía de Usuario:** `README.md`
- **Código de Referencia:** `main.py`

### Historias de Usuario por Épica

- **Épica 1:** Gestión de Catálogo (HU-001 a HU-004)
- **Épica 2:** Gestión de Préstamos y Devoluciones (HU-005 a HU-006)
- **Épica 3:** Persistencia de Datos (HU-007 a HU-011)
- **Épica 4:** Usabilidad y Experiencia de Usuario (HU-012 a HU-013)
- **Épica 5:** Validación y Robustez (HU-014 a HU-015)

### Reglas de Negocio Clave

- **RN-003:** No duplicados (case-insensitive)
- **RN-016:** No prestar más de lo disponible
- **RN-022:** Devoluciones no validan préstamos previos
- **RN-035:** MERGE mantiene valores existentes
- **RN-056-058:** Búsquedas case-insensitive con `casefold()`

---

## ✅ Estructuras Permitidas

- ✅ Diccionarios (`dict[str, int]`)
- ✅ Funciones modulares
- ✅ Excepciones (solo para I/O de archivos)
- ✅ CSV (módulo `csv` de stdlib)
- ✅ Listas (para operaciones auxiliares)
- ✅ `match/case` (Python 3.10+)

## ❌ Estructuras Prohibidas

- ❌ Lambdas
- ❌ Clases (POO)
- ❌ Excepciones para control de flujo
- ❌ Otros formatos de persistencia (JSON, pickle, etc.)

---

## 📊 Instrucciones de Calificación

1. Evaluar cada subcriterio asignando puntaje según su peso específico
2. Sumar puntajes de subcriterios para obtener puntaje de cada criterio
3. Calcular nota final ponderada (0-100) según pesos de criterios principales
4. Aplicar penalizaciones porcentuales (P4-P9) de forma multiplicativa
5. Verificar condiciones de fallo obligatorio (MFC1-MFC5) y aplicar el límite más restrictivo
6. Redondear a entero más cercano
7. Documentar claramente en el feedback qué criterios no se cumplieron y por qué

---

**Última actualización:** 4 de enero de 2025
**Basado en:** rubrica1.json v1.6 (actualizada para permitir diccionarios y funciones)