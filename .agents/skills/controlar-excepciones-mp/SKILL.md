---
name: controlar-excepciones-mp
description: >-
  Revisa y corrige cómo se manejan las excepciones en el módulo de Recepción de MP.
  Verifica las validaciones defensivas, las excepciones específicas y su manejo
  correcto, respetando SOLID y Clean Code.
---

# Controlar excepciones en Recepción de MP

1. Leer los archivos de `src/`:
   - `ValidadorRecepcionMp.java` y `ServicioRecepcionMp.java`.
   - Las clases relacionadas: `RecepcionDetalle`, `Producto`, `Balanza` y `NotificadorRecepcion`.
   - Las excepciones personalizadas: `RecepcionMpException`,
     `DatosRecepcionInvalidosException` y `PesoFueraDeRangoException`.
2. Revisar el código, todavía sin modificarlo, y buscar:
   - Bloques `catch` vacíos.
   - Capturas generales de `Exception` o `Throwable` cuando se requieren excepciones específicas.
   - Falta de validaciones para objetos nulos y textos vacíos o nulos.
   - Errores en la validación del peso mínimo y del rango permitido por cada producto.
   - Incumplimientos de SOLID y Clean Code, especialmente en la inyección de dependencias.
3. Comparar el código con los requisitos de la actividad:
   - TODO 1 en `ValidadorRecepcionMp`: cláusulas de guarda y excepciones específicas.
   - TODO 2 en `ServicioRecepcionMp`: captura por separado de ambas excepciones y
     registro del lote solo si es válido.
4. Informar los resultados:
   - Indicar qué requisitos se cumplen y cuáles no.
   - Señalar cada error con su archivo y método, y explicar por qué debe corregirse.
5. Refactorizar solo los errores encontrados:
   - Usar `DatosRecepcionInvalidosException` para datos nulos, vacíos o peso no positivo.
   - Usar `PesoFueraDeRangoException` cuando el peso no esté en el rango del producto.
   - Conservar la inyección por constructor y el uso de `NotificadorRecepcion`.
   - Si el código ya cumple, no modificarlo.
6. Compilar y ejecutar para comprobar el resultado:
   - `javac -encoding UTF-8 -d bin src/*.java`
   - `java -cp bin AppEvaluacionPooU3`
7. Mostrar un resumen de la revisión, los cambios realizados y los aspectos pendientes.