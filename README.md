# Porfolio profesional HTV — proyecto completo listo para sustituir

## Qué contiene

Copia **separada por capas** del archivo de referencia `Portfolio_Hector_Torres_Vicente_Con_Chatbot_IA.html`, que se localizó en archivos previos. HTML, CSS y JavaScript mantienen su contenido y lógica originales; no se ha rediseñado la página ni reescrito el chatbot.

**Advertencia de procedencia:** No ha sido posible descargar ni comparar la última versión VIVA de GitHub `hectortorresvicente/Porfolio_HTV`; por tanto, no podemos confirmar que esta copia de referencia incluya todos los cambios que hayas hecho desde el 17/11/2026. **Haz una copia de seguridad del repositorio actual antes de sustituirlo.**

## Estructura (todo va dentro de un único ZIP)

```text
index.html                      # HTML y contenido, sin estilos/scripts incrustados
assets/
  css/
    site.css                   # Estilo de la web
    chatbot.css                # Estilo del asistente
  js/
    navigation.js              # Menú / navegación
    chatbot.js                 # Chatbot local y servicio externo opcional
  img/
    README.md                  # Registro de imágenes (no existen PNG necesarios)
docs/
  previews/
    vista_previa_escritorio.png
    vista_previa_movil.png
  source-reference/
    Portfolio_HTV_codigo_fuente_referencia_2026-11-17.html
tests/
  test_structure.py
  QA_RESULTADOS.md
  resultados_comparacion.json
.nojekyll
README.md
```

Los PNG en `docs/previews` son **capturas**, no dependencias de la web. La imagen de origen no usa etiquetas `<img>` ni fondos CSS externos. No se ha eliminado ningún fichero gráfico utilizado por el sitio de referencia.

## Sustituir el contenido en el MISMO repositorio

Repositorio existente: https://github.com/hectortorresvicente/Porfolio_HTV
Sitio publicado existente: https://hectortorresvicente.github.io/Porfolio_HTV/

1. **Primero haz copia de seguridad del contenido que está en GitHub** (botón `Code` → `Download ZIP`). Guárdala en tu ordenador antes de borrar nada.
2. Descarga y descomprime el ZIP de esta entrega en una carpeta local.
3. En el repositorio **Porfolio_HTV** (NO crees otro), ve a **Code → Add file → Upload files**. Sube el contenido extraído, **no** el ZIP comprimido. Comprueba que las carpetas `assets/css`, `assets/js` y `docs` se mantienen, y que `index.html` queda en la raíz.
4. Confirma los cambios con **Commit changes**. Si GitHub pide sobrescribir archivos con el mismo nombre, acepta reemplazarlos.
5. Después, solo si hay ficheros antiguos que sobren, elimínalos de uno en uno. **No borres el repositorio** ni cambies su nombre. Es preferible subir primero los nuevos para minimizar interrupciones.
6. Si GitHub Pages ya está activado en `Settings → Pages`, **no necesitas configurarlo de nuevo**. Mantén `Deploy from a branch`, `main`, `/(root)` y deja `Custom domain` vacío.
7. Abre https://hectortorresvicente.github.io/Porfolio_HTV/ y fuerza actualización (`Ctrl + F5`). Comprueba secciones, menú, móviles y chatbot.

La URL no cambia mientras mantengas el repositorio `Porfolio_HTV`. El enlace desde tu tarjeta digital tampoco necesita modificarse.

## Pruebas realizadas

- Separación de código en carpetas, validada.
- Comparación con HTML de referencia: mismo texto, CSS y JS; capturas de escritorio y móvil con **0 píxeles diferentes** en las pruebas realizadas sobre la referencia y la versión separada.
- Pruebas de estructura: 4/4 correctas.
- Sintaxis JS: validada.
- Navegación y chatbot local: probados.

**No se ha comprobado el servicio online de IA ni se ha podido contrastar esta versión con el contenido vivo de GitHub.**

## SOLID y mantenimiento

- SRP: organización por responsabilidad (contenido, estilos, navegación, chatbot).
- No se ha forzado una reingeniería innecesaria ni se afirma cumplimiento total de todos los principios SOLID.
- Se conserva el comportamiento existente para minimizar riesgos.

## Validación local opcional

Dentro de la carpeta extraída, ejecutar:

```bash
python -m http.server 8000
# abrir http://localhost:8000
python -m unittest discover -s tests -v
node --check assets/js/navigation.js
node --check assets/js/chatbot.js
```

## Reversión

Si algo no coincide con la web que tenías: vuelve a subir la copia de seguridad descargada de GitHub o revierte el commit correspondiente. La copia de origen en `docs/source-reference` está incluida para comparar cómo era el HTML recuperado, no como copia garantizada de la última versión de GitHub.
