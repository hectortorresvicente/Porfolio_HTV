# Control de calidad — refactorización de Porfolio HTV

Fecha de preparación: 2026-12-02

## Resultado de pruebas

- Extracción exacta de CSS (un bloque original dividido en 2 archivos, manteniendo el orden): **OK**.
- Extracción exacta de las dos funciones JavaScript ejecutadas en el HTML original: **OK**.
- HTML reconstruible byte a byte a partir del origen y las referencias nuevas: **OK**.
- Sintaxis JavaScript (Node `--check`): **OK**.
- Tests unitarios de presencia de archivos, referencias y orden de carga: **4/4 OK**.
- Comparación automatizada con Chromium de la copia fuente original y de la copia refactorizada:
  - **desktop**: 0 píxeles diferentes de 1,296,000; texto igual: True; CSS computado igual: True; navegación igual: True; chat local igual: True; excepciones JavaScript: [].
  - **mobile**: 0 píxeles diferentes de 329,160; texto igual: True; CSS computado igual: True; navegación igual: True; chat local igual: True; excepciones JavaScript: [].

**Limitaciones importantes:**

- La comparación visual en Chromium se realizó con el mismo HTML y el CSS/JS **inyectados en el entorno de prueba**, debido a restricciones del navegador de pruebas sobre navegación a archivos/servidores locales. La carga de los ficheros separados por URL debe verificarse también tras publicar en GitHub Pages.
- No se ha comparado contra la versión actualmente desplegada en `https://hectortorresvicente.github.io/Porfolio_HTV/`, ya que no pudimos recuperar ese repositorio mediante las herramientas de acceso público de este entorno.
- No se ejecutó el proveedor opcional de IA online ni se aceptaron permisos/consentimiento.
- Los principios SOLID se han aplicado en el alcance estructural, especialmente responsabilidad única. No se han reescrito los módulos de JavaScript existentes para garantizar cumplimiento completo de todos los principios.

## Condición de aceptación para publicar en repositorio principal

1. Publicar antes en **repositorio NUEVO** `Porfolio_HTV_refactor`.
2. Verificar que todas las secciones, menú y scroll funcionan en escritorio y móvil.
3. Verificar chatbot en modo local con preguntas reales.
4. Comparar página nueva y página original en dos pestañas; contrastar texto/contenido actualizado.
5. Solo si coinciden, decidir migración al repositorio `Porfolio_HTV` original.
